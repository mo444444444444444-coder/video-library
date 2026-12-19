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
import json, base64, os, re, subprocess, sys, time, argparse, datetime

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


def raw_text(path):
    return _curl(['-sSL', '-H', 'Authorization: token ' + TOKEN, '-H', 'Accept: application/vnd.github.raw', API + path])


def _blob_sha(data):
    import hashlib
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()


def push_file(path, data, msg, tries=5):
    """ارفع الملف لو محتواه اتغير فعلاً (مقارنة بـsha بتاع git)."""
    if isinstance(data, str):
        data = data.encode()
    if meta(path).get('sha') == _blob_sha(data):
        return False
    for _ in range(tries):
        m = meta(path)
        body = {'message': msg, 'content': base64.b64encode(data).decode(), 'branch': BRANCH}
        if 'sha' in m:
            body['sha'] = m['sha']
        open('/tmp/_pub_body.json', 'w').write(json.dumps(body))
        out = _curl(['-X', 'PUT', '-H', 'Authorization: token ' + TOKEN,
                     '-H', 'Content-Type: application/json',
                     '--data-binary', '@/tmp/_pub_body.json', API + path])
        if 'commit' in out:
            return True
        time.sleep(1)
    raise RuntimeError('push failed: ' + path)


def run_rebuild(push=True):
    """الفهرس بيتكتب بسكربت البناء — مسار كتابة واحد، والقفل في إيدينا.

    بنجمع الحالة الحيّة في مجلد مؤقت، نشغّل scripts/rebuild-library-index.py
    عليه بـLIB_NO_LOCK=1 (إحنا ماسكين القفل أصلاً)، وبعدين نرفع اللي اتغير.
    """
    import tempfile
    here = os.path.dirname(os.path.abspath(__file__))
    work = tempfile.mkdtemp(prefix='libbuild-')
    os.makedirs(os.path.join(work, 'library', 'idx'))
    os.makedirs(os.path.join(work, 'religious'))
    os.makedirs(os.path.join(work, 'scripts'))
    man = raw('library/manifest.json')
    idx = raw('library/idx/index.json')
    head = raw('library/idx/head.json')
    w = lambda rel, txt: open(os.path.join(work, rel), 'w').write(txt)
    w('library/manifest.json', json.dumps(man, ensure_ascii=False))
    w('library/idx/index.json', json.dumps(idx, ensure_ascii=False))
    w('library/idx/head.json', json.dumps(head, ensure_ascii=False))
    for c in idx['chunks']:
        w('library/idx/' + c, json.dumps(raw('library/idx/' + c), ensure_ascii=False))
    w('religious/index.html', raw_text('religious/index.html'))
    for _f in ('rebuild-library-index.py', 'pub_library.py'):
        open(os.path.join(work, 'scripts', _f), 'w').write(
            open(os.path.join(here, _f)).read())
    env = dict(os.environ, LIB_NO_LOCK='1')
    r = subprocess.run([sys.executable, 'scripts/rebuild-library-index.py'],
                       cwd=work, env=env, capture_output=True, text=True)
    print(r.stdout[-1200:])
    if r.returncode != 0:
        raise RuntimeError('rebuild failed: ' + (r.stdout + r.stderr)[-800:])
    if not push:
        return work
    msg = 'feat(library): rebuild idx under lock'
    new_idx = json.load(open(os.path.join(work, 'library/idx/index.json')))
    pushed = []
    if push_file('library/idx/index.json', open(os.path.join(work, 'library/idx/index.json'), 'rb').read(), msg):
        pushed.append('index.json')
    if push_file('library/idx/head.json', open(os.path.join(work, 'library/idx/head.json'), 'rb').read(), msg):
        pushed.append('head.json')
    for c in new_idx['chunks']:
        if push_file('library/idx/' + c, open(os.path.join(work, 'library/idx', c), 'rb').read(), msg):
            pushed.append(c)
    page = open(os.path.join(work, 'religious/index.html'), 'rb').read()
    if push_file('religious/index.html', page, 'fix(page): استرجاع نهاية الصفحة'):
        pushed.append('religious/index.html')
    print('rebuild pushed:', pushed or 'لا تغيير')
    return work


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


REV_ROW = re.compile(r'-(r|v)\d+$')


def head_ids(head):
    return [i['id'] for i in head.get('items', [])]


def url_carded(man, cards):
    """url -> id للصفوف اللي لها كارت فعلاً (في الشانكات أو في head.items)."""
    out = {}
    for i in man['items']:
        if i['id'] in cards and i.get('url'):
            out.setdefault(i['url'], i['id'])
    return out


def skip_row(item, cards, urled):
    """صف مش المفروض يكون له كارت:
    - مراجعة قديمة (-r2 / -r3 / -v2 ...) مطوية على كارت الحلقة،
    - أو رابط له كارت موجود تحت id تاني."""
    if REV_ROW.search(item['id']):
        return 'revision'
    other = urled.get(item.get('url') or '')
    if other and other != item['id']:
        return 'url-has-card:' + other
    return None


def report(man, chunks, head):
    mids = [i['id'] for i in man['items']]
    cids = chunk_ids(chunks)
    hids = head_ids(head)
    seen = {}
    dups = []
    for c in chunks:
        for i in c['items']:
            if i['id'] in seen:
                dups.append((i['id'], seen[i['id']], c['name']))
            else:
                seen[i['id']] = c['name']
    cards = set(seen) | set(hids)
    missing = [x for x in mids if x not in cards]
    orphan = [x for x in seen if x not in set(mids)]
    print('manifest=%d (count=%s) | chunks=%d items (%d unique) | head.items=%d | head.count=%s'
          % (len(mids), man.get('count'), len(cids), len(seen), len(hids), head.get('count')))
    print('cards=%d | missing-from-cards=%d | duplicates=%d | orphans-in-chunks=%d'
          % (len(cards), len(missing), len(dups), len(orphan)))
    return missing, dups, orphan


# ---------- أوامر ----------
def cmd_add(a):
    acquire_lock('pub_library/add:%s' % a.id)
    try:
        man = raw('library/manifest.json')
        item = {'id': a.id, 'section': a.section, 'kind': a.kind, 'title': a.title,
                'url': a.url, 'poster': a.poster, 'mb': a.mb, 'at': a.at, 'tag': a.tag}
        if getattr(a, 'duration', None) is not None:
            item['duration_s'] = a.duration
        if not any(i['id'] == a.id for i in man['items']):
            man['items'].append(item)
            man['count'] = len(man['items'])
            print('manifest ->', man['count'], put('library/manifest.json', man, 'feat(library): %s' % a.id))
        else:
            print('manifest: موجود بالفعل')
        # الفهرس مبيتكتبش هنا خالص: البناء هو اللي بيكتبه، والقفل في إيدينا
        run_rebuild(push=True)
        man2 = raw('library/manifest.json')
        head2 = raw('library/idx/head.json')
        cids = chunk_ids(load_state()[2])
        in_head = sum(1 for i in head2['items'] if i['id'] == a.id)
        ok = (any(i['id'] == a.id for i in man2['items'])
              and cids.count(a.id) + in_head == 1
              and head2['count'] == len(head2['items']) + len(cids))
        print('VERIFY', 'PASS' if ok else 'FAIL',
              '| in_manifest=%s in_head=%d in_chunks=%d head.count=%s cards=%d'
              % (any(i['id'] == a.id for i in man2['items']), in_head, cids.count(a.id),
                 head2['count'], len(head2['items']) + len(cids)))
        return 0 if ok else 1
    finally:
        release_lock()


def cmd_update(a):
    """إعادة رفع: يحدّث صف موجود (url/poster/mb/duration_s/sha256) ويسجّل النسخة
    القديمة كصف revision يُطوى على كارت الحلقة. الكاتب الوحيد للمانيفست يفضل هو."""
    acquire_lock('pub_library/update:%s' % a.id)
    try:
        man = raw('library/manifest.json')
        rows = [i for i in man['items'] if i['id'] == a.id]
        if not rows:
            print('update: الصف غير موجود', a.id)
            return 1
        base = rows[0]
        k, ids = 1, {i['id'] for i in man['items']}
        while '%s-r%d' % (a.id, k) in ids:
            k += 1
        snap = dict(base)
        snap['id'] = '%s-r%d' % (a.id, k)
        man['items'].append(snap)
        changed = []
        if a.url and base.get('url') != a.url:
            base['url'] = a.url
            changed.append('url')
        if a.poster and base.get('poster') != a.poster:
            base['poster'] = a.poster
            changed.append('poster')
        if a.mb is not None:
            base['mb'] = a.mb
            changed.append('mb')
        if a.duration is not None:
            base['duration_s'] = a.duration
            changed.append('duration_s')
        if a.hash:
            base['sha256'] = a.hash
            changed.append('sha256')
        man['count'] = len(man['items'])
        print('update', a.id, 'changed', changed, 'revision', snap['id'])
        print('manifest ->', put('library/manifest.json', man,
                                 'fix(library): update %s (%s)' % (a.id, ','.join(changed))))
        run_rebuild(push=True)
        man2 = raw('library/manifest.json')
        base2 = [i for i in man2['items'] if i['id'] == a.id][0]
        head2 = raw('library/idx/head.json')
        cids = chunk_ids(load_state()[2])
        ok = base2.get('url') == a.url and cids.count(a.id) + sum(1 for i in head2['items'] if i['id'] == a.id) == 1
        print('VERIFY', 'PASS' if ok else 'FAIL', '| url=%s head.count=%s' % ((base2.get('url') or '')[-40:], head2['count']))
        return 0 if ok else 1
    finally:
        release_lock()


def cmd_fill_duration(a):
    """ملء duration_s للصفوف الناقصة من خريطة id -> ثواني، تحت القفل."""
    mp = json.load(open(a.map))
    acquire_lock('pub_library/fill-duration')
    try:
        man = raw('library/manifest.json')
        filled = []
        for it in man['items']:
            if it['id'] in mp and 'duration_s' not in it:
                it['duration_s'] = float(mp[it['id']])
                filled.append(it['id'])
        print('fill', len(filled), filled[:5], '...' if len(filled) > 5 else '')
        if filled:
            man['count'] = len(man['items'])
            print('manifest ->', put('library/manifest.json', man, 'fix(library): duration_s for %d rows' % len(filled)))
            run_rebuild(push=True)
        man2 = raw('library/manifest.json')
        left = [i['id'] for i in man2['items'] if i['id'] in mp and 'duration_s' not in i]
        print('VERIFY', 'PASS' if not left else 'FAIL', '| filled=%d still_missing=%d' % (len(filled), len(left)))
        return 0 if not left else 1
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
        # ٢) إضافة الناقص من المانيفست — مع تخطي صفوف المراجعة والروابط اللي لها كارت
        cards = set(chunk_ids(chunks)) | set(head_ids(head))
        urled = url_carded(man, cards)
        add = []
        skipped = []
        for x in missing:
            it = byid.get(x)
            if it is None:
                continue
            why = skip_row(it, cards, urled)
            if why:
                skipped.append((x, why))
                continue
            add.append(it)
        if skipped:
            print('  skipped %d rows: %s' % (len(skipped), ', '.join('%s (%s)' % s for s in skipped[:6]) + (' …' if len(skipped) > 6 else '')))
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
        # head.items بطاقات زيها زي الشانكات: منمسحهاش، بنشيل بس المكرر مع الشانكات
        chunk_set = set(chunk_ids(chunks))
        keep_head = [i for i in head.get('items', []) if i['id'] not in chunk_set]
        for i in keep_head:
            if i['id'] not in byid:
                byid[i['id']] = i
        head['items'] = keep_head
        head['count'] = len(keep_head) + sum(len(c['items']) for c in chunks)
        print('  write head', head['count'], put('library/idx/head.json', head, 'fix(library): head.count = head.items + الشانكات'))
        # ٤) تحقق
        man2, idx2, chunks2, head2 = load_state()
        missing2, dups2, orphan2 = report(man2, chunks2, head2)
        ok = (not missing2 and not dups2
              and head2['count'] == len(head_ids(head2)) + sum(len(c['items']) for c in chunks2))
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
    pa.add_argument('--duration', type=float, default=None, help='مدة الفيديو بالثواني (تُكتب في المانيفست كـ duration_s)')
    pa.set_defaults(func=cmd_add)
    pc = sub.add_parser('check'); pc.set_defaults(func=cmd_check)
    pf = sub.add_parser('fill-duration'); pf.add_argument('--map', required=True); pf.set_defaults(func=cmd_fill_duration)
    pr = sub.add_parser('reconcile'); pr.add_argument('--dry', action='store_true'); pr.set_defaults(func=cmd_reconcile)
    pu = sub.add_parser('update')
    pu.add_argument('--id', required=True); pu.add_argument('--url', default=None)
    pu.add_argument('--poster', default=None); pu.add_argument('--mb', type=float, default=None)
    pu.add_argument('--duration', type=float, default=None)
    pu.add_argument('--hash', default=None, help='sha256 للفيديو الجديد')
    pu.set_defaults(func=cmd_update)
    args = ap.parse_args()
    sys.exit(args.func(args))
