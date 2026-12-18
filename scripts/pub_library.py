#!/usr/bin/env python3
"""الطريقة الوحيدة للكتابة في library/manifest.json و library/idx/*.

- قفل على الريبو (library/idx/.lock) بيتعمل بـPUT (إنشاء ذرّي)؛ لو موجود بيستنى ويعيد المحاولة.
- كل كتابة PUT بـsha + إعادة محاولة عند الرفض (409).
- قراءة تحقق بعد الكتابة: العنصر في المانيفست وفي شانك واحد بس، وhead.count = مجموع الشانكات.

الاستخدام:
  # نشر عنصر جديد
  python3 scripts/pub_library.py add --id religious/x --title "..." --url https://... --mb 1.2 \
      [--section "شورتس السلسلة الدينية"] [--kind ديني] [--at 2026-12-18] [--tag religious]
  # مصالحة كاملة
  python3 scripts/pub_library.py reconcile [--dry]
  # فحص فقط
  python3 scripts/pub_library.py check
"""
import json, base64, os, subprocess, sys, time, argparse, datetime

REPO = os.environ.get('LIB_REPO', 'mo444444444444444-coder/video-library')
BRANCH = os.environ.get('LIB_BRANCH', 'main')
TOKEN = os.environ.get('GITHUB_TOKEN') or open(
    os.environ.get('GITHUB_TOKEN_FILE', '/home/sandbox/.vault/github-token-hoksh-preview-071834/password')
).read().strip()
API = 'https://api.github.com/repos/%s/contents/' % REPO
LOCK = 'library/idx/.lock'
LOCK_TTL = int(os.environ.get('LIB_LOCK_TTL', '300'))
CHUNK_MAX = 200


def _curl(args):
    r = subprocess.run(['curl', '-sS'] + args, capture_output=True, text=True)
    return r.stdout


def raw(path):
    out = _curl(['-sSL', '-H', 'Authorization: token ' + TOKEN, '-H', 'Accept: application/vnd.github.raw', API + path])
    return json.loads(out)


def meta(path):
    out = _curl(['-H', 'Authorization: token ' + TOKEN, API + path])
    try:
        return json.loads(out)
    except Exception:
        return {}


def put(path, obj, msg, tries=6):
    body_txt = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    for k in range(tries):
        m = meta(path)
        data = {'message': msg,
                'content': base64.b64encode(body_txt.encode()).decode(),
                'branch': BRANCH}
        if 'sha' in m:
            data['sha'] = m['sha']
        open('/tmp/_pub_body.json', 'w').write(json.dumps(data, ensure_ascii=False))
        out = _curl(['-X', 'PUT', '-H', 'Authorization: token ' + TOKEN, '-H', 'Content-Type: application/json',
                     '--data-binary', '@/tmp/_pub_body.json', API + path])
        try:
            o = json.loads(out)
        except Exception:
            o = {}
        if 'commit' in o:
            return o['commit']['sha'][:10]
        time.sleep(2 + 2 * k)
    raise RuntimeError('PUT failed: %s' % path)


def delete(path, msg, tries=4):
    for k in range(tries):
        m = meta(path)
        if 'sha' not in m:
            return True
        out = _curl(['-X', 'DELETE', '-H', 'Authorization: token ' + TOKEN, '-H', 'Content-Type: application/json',
                     '-d', json.dumps({'message': msg, 'sha': m['sha'], 'branch': BRANCH}), API + path])
        try:
            if 'commit' in json.loads(out):
                return True
        except Exception:
            pass
        time.sleep(2 + 2 * k)
    return False


def acquire_lock(owner, timeout=180):
    start = time.time()
    while time.time() - start < timeout:
        m = meta(LOCK)
        if 'sha' not in m:
            data = {'message': 'lock: ' + owner,
                    'content': base64.b64encode(json.dumps({'owner': owner, 'at': datetime.datetime.utcnow().isoformat() + 'Z'}).encode()).decode(),
                    'branch': BRANCH}
            open('/tmp/_lock_body.json', 'w').write(json.dumps(data))
            out = _curl(['-X', 'PUT', '-H', 'Authorization: token ' + TOKEN, '-H', 'Content-Type: application/json',
                         '--data-binary', '@/tmp/_lock_body.json', API + LOCK])
            try:
                if 'commit' in json.loads(out):
                    return True
            except Exception:
                pass
            time.sleep(1)
            continue
        # قفل موجود: نشوف عمره
        try:
            cur = raw(LOCK)
            at = datetime.datetime.fromisoformat(cur.get('at', '').replace('Z', ''))
            age = (datetime.datetime.utcnow() - at).total_seconds()
        except Exception:
            age = LOCK_TTL + 1
        if age > LOCK_TTL:
            print('  [lock] كسر قفل قديم (%ds)' % age)
            delete(LOCK, 'lock: كسر قفل قديم')
            continue
        print('  [lock] مشغول، انتظار… (%ds)' % age)
        time.sleep(3)
    raise RuntimeError('تعذّر أخذ القفل')


def release_lock():
    delete(LOCK, 'lock: تحرير')


# ---------- قراءة الحالة ----------
def load_state():
    man = raw('library/manifest.json')
    idx = raw('library/idx/index.json')
    chunks = []
    for name in idx['chunks']:
        d = raw('library/idx/' + name)
        chunks.append({'name': name, 'items': d['items'], 'sha': meta('library/idx/' + name).get('sha')})
    head = raw('library/idx/head.json')
    return man, idx, chunks, head


def chunk_ids(chunks):
    out = []
    for c in chunks:
        for i in c['items']:
            out.append(i['id'])
    return out


def report(man, chunks, head):
    mids = [i['id'] for i in man['items']]
    cids = chunk_ids(chunks)
    seen = {}
    dups = []
    for c in chunks:
        for i in c['items']:
            if i['id'] in seen:
                dups.append((i['id'], seen[i['id']], c['name']))
            else:
                seen[i['id']] = c['name']
    missing = [x for x in mids if x not in seen]
    orphan = [x for x in seen if x not in set(mids)]
    print('manifest=%d (count=%s) | chunks=%d items (%d unique) | head.count=%s'
          % (len(mids), man.get('count'), len(cids), len(seen), head.get('count')))
    print('missing-from-chunks=%d | duplicates=%d | orphans-in-chunks=%d'
          % (len(missing), len(dups), len(orphan)))
    return missing, dups, orphan


# ---------- أوامر ----------
def cmd_add(a):
    acquire_lock('pub_library/add:%s' % a.id)
    try:
        man, idx, chunks, head = load_state()
        item = {'id': a.id, 'section': a.section, 'kind': a.kind, 'title': a.title,
                'url': a.url, 'poster': a.poster, 'mb': a.mb, 'at': a.at, 'tag': a.tag}
        changed = False
        if not any(i['id'] == a.id for i in man['items']):
            man['items'].append(item)
            man['count'] = len(man['items'])
            print('manifest ->', man['count'], put('library/manifest.json', man, 'feat(library): %s' % a.id))
            changed = True
        else:
            print('manifest: موجود بالفعل')
        present = a.id in set(chunk_ids(chunks))
        if not present:
            tail = chunks[-1]
            if len(tail['items']) >= CHUNK_MAX:
                newname = 'p%03d.json' % (len(chunks) + 1)
                idx['chunks'].append(newname)
                print('index ->', put('library/idx/index.json', idx, 'feat(library): شانك جديد %s' % newname))
                tail = {'name': newname, 'items': []}
                chunks.append(tail)
            tail['items'].append(item)
            print(tail['name'], '->', len(tail['items']), put('library/idx/' + tail['name'], {'items': tail['items']},
                                                             'feat(library): %s' % a.id))
        else:
            print('chunk: موجود بالفعل')
        head['count'] = man['count']
        head['items'] = man['items'][-20:]
        print('head ->', put('library/idx/head.json', head, 'feat(library): تحديث head'))
        # تحقق
        man2, idx2, chunks2, head2 = load_state()
        cids = chunk_ids(chunks2)
        ok = (any(i['id'] == a.id for i in man2['items'])
              and cids.count(a.id) == 1
              and head2['count'] == len(cids) == man2['count'])
        print('VERIFY', 'PASS' if ok else 'FAIL', '| id_in_manifest=%s id_in_one_chunk=%s head=%s chunks=%s manifest=%s'
              % (any(i['id'] == a.id for i in man2['items']), cids.count(a.id) == 1,
                 head2['count'], len(cids), man2['count']))
        return 0 if ok else 1
    finally:
        release_lock()


def cmd_check(a):
    man, idx, chunks, head = load_state()
    missing, dups, orphan = report(man, chunks, head)
    return 0 if not missing and not dups else 1


def cmd_reconcile(a):
    acquire_lock('pub_library/reconcile')
    try:
        man, idx, chunks, head = load_state()
        missing, dups, orphan = report(man, chunks, head)
        byid = {i['id']: i for i in man['items']}
        # ١) إزالة التكرار: نحتفظ بأول ظهور
        seen = set()
        for c in chunks:
            keep = []
            for i in c['items']:
                if i['id'] in seen:
                    continue
                seen.add(i['id'])
                keep.append(i)
            if len(keep) != len(c['items']):
                print('  dedupe', c['name'], len(c['items']), '->', len(keep))
                c['items'] = keep
                c['dirty'] = True
        # ٢) إضافة الناقص من المانيفست
        add = [byid[x] for x in missing if x in byid]
        for item in add:
            tail = chunks[-1]
            if len(tail['items']) >= CHUNK_MAX:
                newname = 'p%03d.json' % (len(chunks) + 1)
                idx['chunks'].append(newname)
                chunks.append({'name': newname, 'items': []})
                tail = chunks[-1]
                print('  new chunk', newname)
            tail['items'].append(item)
            tail['dirty'] = True
        print('  added %d missing items' % len(add))
        if a.dry:
            print('DRY RUN — لا كتابة'); return 0
        # ٣) الكتابة
        for c in chunks:
            if c.get('dirty'):
                print('  write', c['name'], len(c['items']),
                      put('library/idx/' + c['name'], {'items': c['items']}, 'fix(library): مصالحة %s' % c['name']))
        if idx['chunks'] != [c['name'] for c in chunks]:
            print('  write index', put('library/idx/index.json', idx, 'fix(library): فهرس الشانكات'))
        elif any(c.get('dirty') for c in chunks) and idx['chunks'][-1] != chunks[-1]['name']:
            print('  write index', put('library/idx/index.json', idx, 'fix(library): فهرس الشانكات'))
        man['count'] = len(man['items'])
        print('  write manifest count', put('library/manifest.json', man, 'fix(library): ضبط عدد المانيفست'))
        total = sum(len(c['items']) for c in chunks)
        head['count'] = total
        head['items'] = [byid[i['id']] for i in chunks[-1]['items'][-20:]][-20:]
        print('  write head', head['count'], put('library/idx/head.json', head, 'fix(library): head.count = مجموع الشانكات'))
        # ٤) تحقق
        man2, idx2, chunks2, head2 = load_state()
        missing2, dups2, orphan2 = report(man2, chunks2, head2)
        ok = not missing2 and not dups2 and head2['count'] == sum(len(c['items']) for c in chunks2) == len(chunk_ids(chunks2))
        print('RECONCILE', 'PASS' if ok else 'FAIL')
        return 0 if ok else 1
    finally:
        release_lock()


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='cmd', required=True)
    pa = sub.add_parser('add')
    pa.add_argument('--id', required=True); pa.add_argument('--title', required=True); pa.add_argument('--url', required=True)
    pa.add_argument('--mb', type=float, default=0.0); pa.add_argument('--section', default='شورتس السلسلة الدينية')
    pa.add_argument('--kind', default='ديني'); pa.add_argument('--at', default=datetime.date.today().isoformat())
    pa.add_argument('--tag', default='religious'); pa.add_argument('--poster', default=None)
    pa.set_defaults(func=cmd_add)
    pc = sub.add_parser('check'); pc.set_defaults(func=cmd_check)
    pr = sub.add_parser('reconcile'); pr.add_argument('--dry', action='store_true'); pr.set_defaults(func=cmd_reconcile)
    args = ap.parse_args()
    sys.exit(args.func(args))
