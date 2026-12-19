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


BATCH_GAP = int(os.environ.get('LIB_BATCH_GAP', '300'))


def _git(path, method='GET', body=None):
    args = ['-sS', '-X', method, '-H', 'Authorization: token ' + TOKEN,
            '-H', 'Accept: application/vnd.github+json',
            'https://api.github.com/repos/%s%s' % (REPO, path)]
    if body is not None:
        open('/tmp/_git_body.json', 'w').write(json.dumps(body, ensure_ascii=False))
        args += ['-H', 'Content-Type: application/json', '--data-binary', '@/tmp/_git_body.json']
    out = _curl(args)
    try:
        return json.loads(out)
    except Exception:
        return {'raw': out}


def _wait_gap():
    """5 دقايق على الأقل بين أي دفعتين على main."""
    f = '/tmp/video-library-last-batch'
    try:
        last = float(open(f).read().strip())
    except Exception:
        last = 0.0
    wait = BATCH_GAP - (time.time() - last)
    if wait > 0:
        print('  [batch] استنى %.0f ثانية بين الدفعات' % wait, flush=True)
        time.sleep(wait)


def commit_batch(files, message):
    """دفعة واحدة = commit واحد على main عن طريق Git Data API.

    files: {path: bytes|str}. الملفات اللي محتواها زي ما هو في main بتتخطى.
    """
    files = {k: (v.encode() if isinstance(v, str) else v) for k, v in files.items()}
    ref = _git('/git/ref/heads/%s' % BRANCH)
    parent = ref.get('object', {}).get('sha')
    if not parent:
        raise RuntimeError('مش لاقي head/%s: %r' % (BRANCH, ref))
    base_tree = _git('/git/commits/%s' % parent).get('tree', {}).get('sha')
    tree = _git('/git/trees/%s?recursive=1' % base_tree)
    have = {e['path']: e['sha'] for e in tree.get('tree', []) if e.get('type') == 'blob'}
    changed = {p: d for p, d in files.items() if have.get(p) != _blob_sha(d)}
    if not changed:
        print('  [batch] مفيش تغيير — مفيش commit')
        return None
    _wait_gap()
    entries = []
    for path, data in changed.items():
        blob = _git('/git/blobs', 'POST', {'content': base64.b64encode(data).decode(), 'encoding': 'base64'})
        entries.append({'path': path, 'mode': '100644', 'type': 'blob', 'sha': blob['sha']})
    new_tree = _git('/git/trees', 'POST', {'base_tree': base_tree, 'tree': entries})
    commit = _git('/git/commits', 'POST', {'message': message, 'tree': new_tree['sha'], 'parents': [parent]})
    upd = _git('/git/refs/heads/%s' % BRANCH, 'PATCH', {'sha': commit['sha'], 'force': False})
    if 'object' not in upd:
        raise RuntimeError('فشل تحديث الفرع: %r' % upd)
    open('/tmp/video-library-last-batch', 'w').write(str(time.time()))
    print('  [batch] commit %s — %d ملف' % (commit['sha'][:10], len(changed)))
    return commit['sha']


def run_rebuild(push=True, extra=None):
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
    files = {}
    new_idx = json.load(open(os.path.join(work, 'library/idx/index.json')))
    files['library/idx/index.json'] = open(os.path.join(work, 'library/idx/index.json'), 'rb').read()
    files['library/idx/head.json'] = open(os.path.join(work, 'library/idx/head.json'), 'rb').read()
    for c in new_idx['chunks']:
        files['library/idx/' + c] = open(os.path.join(work, 'library/idx', c), 'rb').read()
    files['religious/index.html'] = open(os.path.join(work, 'religious/index.html'), 'rb').read()
    for k, v in (extra or {}).items():
        files[k] = json.dumps(v, ensure_ascii=False) if not isinstance(v, (bytes, str)) else v
    sha = commit_batch(files, 'library: rebuild idx (دفعة واحدة)')
    print('rebuild pushed:', sha or 'لا تغيير')
    return work


_LOCK_FH = None


def acquire_lock(owner, timeout=180):
    """قفل محلي (flock) في /tmp — مش ملف في الريبو.

    القفل القديم كان ملف في الريبو، وكل acquire/release كان بيعمل commit على main
    والكوميتات دي كانت بتوقف صفحة المكتبة. القفل هنا محلي على الجهاز وبيتحرر
    تلقائيًا لو العملية ماتت.
    """
    global _LOCK_FH
    import fcntl
    path = os.environ.get('LIB_LOCK_FILE', '/tmp/video-library-idx.lock')
    fh = open(path, 'a+')
    start_t = time.time()
    while True:
        try:
            fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
            _LOCK_FH = fh
            fh.seek(0); fh.truncate()
            fh.write('%s %s\n' % (owner, datetime.datetime.utcnow().isoformat()))
            fh.flush()
            return True
        except OSError:
            if time.time() - start_t > timeout:
                fh.close()
                raise RuntimeError('القفل المحلي مشغول (%s)' % path)
            time.sleep(1)


def release_lock():
    global _LOCK_FH
    if _LOCK_FH is None:
        return
    import fcntl
    try:
        fcntl.flock(_LOCK_FH, fcntl.LOCK_UN)
    finally:
        _LOCK_FH.close()
        _LOCK_FH = None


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
        extra = {}
        if not any(i['id'] == a.id for i in man['items']):
            man['items'].append(item)
            man['count'] = len(man['items'])
            extra['library/manifest.json'] = man
            print('manifest ->', man['count'], '(هيتكتب في نفس الدفعة)')
        else:
            print('manifest: موجود بالفعل')
        # الفهرس مبيتكتبش هنا خالص: البناء هو اللي بيكتبه، والقفل في إيدينا،
        # والمانيفست والفهرس بيتكتبوا في commit واحد
        run_rebuild(push=True, extra=extra)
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
    """فحص: 0 لو مفيش عطل حقيقي، 1 لو فيه كارت ناقص أو id متكرر أو head.count غلط.

    صفوف الـfold (مراجعة مطوية على حلقة موجودة، أو نسخة تانية لنفس الـURL)
    بتتعدّ folded ومش بتتحسب ناقصة — الباني بيسيبها في المانيفست بالتصميم.
    """
    man, idx, chunks, head = load_state()
    mids = [i['id'] for i in man['items']]
    cids = chunk_ids(chunks)
    hids = head_ids(head)
    cards = set(cids) | set(hids)
    urled = url_carded(man, cards)
    folded, missing = [], []
    for i in man['items']:
        if i['id'] in cards:
            continue
        why = skip_row(i, cards, urled)
        if why == 'revision' and REV_ROW.sub('', i['id']) not in cards:
            why = None   # مراجعة من غير كارت للحلقة الأصلية = محتاجة كارت
        (folded if why else missing).append(i['id'])
    dup_ids = sorted({x for x in cids if cids.count(x) > 1})
    dup_cross = sorted(set(cids) & set(hids))
    orphans = sorted(x for x in set(cids) if x not in set(mids))
    head_ok = head.get('count') == len(hids) + len(cids)
    print('manifest=%d | cards=%d (chunks=%d + head=%d) | folded=%d | missing=%d | dup_ids=%d | orphans=%d | head.count=%s %s'
          % (len(mids), len(cards), len(cids), len(hids), len(folded), len(missing),
             len(dup_ids) + len(dup_cross), len(orphans), head.get('count'), 'OK' if head_ok else 'MISMATCH'))
    if missing:
        print('  كروت ناقصة:', missing[:10])
    if dup_ids or dup_cross:
        print('  ids متكررة:', (dup_ids + dup_cross)[:10])
    if orphans:
        print('  يتيمة في الشانكات:', orphans[:10])
    ok = not missing and not dup_ids and not dup_cross and head_ok
    print('CHECK', 'PASS' if ok else 'FAIL')
    return 0 if ok else 1


def cmd_reconcile(a):
    """مصالحة = البناء من المانيفست، دفعة واحدة. مفيش كتابة تانية."""
    acquire_lock('pub_library/reconcile')
    try:
        run_rebuild(push=not a.dry)
        man, idx, chunks, head = load_state()
        cids = chunk_ids(chunks)
        total = len(head.get('items', [])) + len(cids)
        ok = head.get('count') == total
        print('VERIFY', 'PASS' if ok else 'FAIL', '| manifest=%d cards=%d head.count=%s'
              % (len(man['items']), total, head.get('count')))
        return 0 if ok else 1
    finally:
        release_lock()
