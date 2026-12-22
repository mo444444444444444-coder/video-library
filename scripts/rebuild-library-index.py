"""Rebuild library/idx from library/manifest.json.

Rules (each one was a real failure):
  * the URL is the key: one card per link, ever. A second entry with a link that
    already has a card is merged into it, never appended.
  * an old revision (-r1, -r2, -v2) never gets its own card while the episode's
    base card exists: the episode keeps one card, the newest.
  * a title that was merged/enriched in the index (the manifest title is inside
    the indexed one, e.g. "الحلقة ٢٤ — الصدق نجاة") is kept, not overwritten.
  * the build is fail-closed: duplicate links or duplicate ids in the result mean
    nothing is written at all.
"""
import atexit
import json
import os
import re
import subprocess
import sys
from pathlib import Path

D = Path('library/idx')
M = json.loads(Path('library/manifest.json').read_text())
items = M['items']
if M['count'] != len(items):
    sys.exit(f'FAIL manifest count {M["count"]} != items {len(items)}')

# One writer at a time. Every process that writes the library (adds, fixes,
# rebuilds) takes the same repository lock, library/idx/.lock, through the
# shared helpers in scripts/pub_library.py. This script refuses to run while
# another writer holds the lock: a rebuild from a manifest that is one add
# behind would delete the card that add just wrote.
sys.path.insert(0, str(Path(__file__).resolve().parent))
try:
    from pub_library import acquire_lock, release_lock, commit_batch
except Exception as _e:
    sys.exit(f'FAIL cannot load the shared lock helpers from scripts/pub_library.py: {_e}')
_HOLD = os.environ.get('LIB_NO_LOCK') != '1'
if _HOLD:
    try:
        acquire_lock('rebuild-library-index',
                     timeout=int(os.environ.get('LIB_LOCK_WAIT', '180')))
    except Exception as _e:
        sys.exit(f'FAIL another writer holds library/idx/.lock: {_e} - refusing this build')
    atexit.register(release_lock)

ARABIC = re.compile(r'[\u0600-\u06FF]')
REVISION = re.compile(r'(?:-r\d+|-v\d+)$')


def tail(card):
    return card['id'].rsplit('/', 1)[-1]


def score(card):
    """Which of two cards for the same thing is the one to keep."""
    s = 0
    if not REVISION.search(tail(card)):
        s += 4
    title = card.get('title') or ''
    if ARABIC.search(title):
        s += 2
    if title and title != tail(card):
        s += 1
    return s


# titles already published, so a rebuild never flattens a merged title back
prev_titles = {}
for f in sorted(D.glob('*.json')):
    for r in json.loads(f.read_text()).get('items', []):
        t = r.get('t') or r.get('title')
        if t:
            prev_titles[r['id']] = t

# one card per URL, then one card per episode
#
# NOTE (22 Dec 2026): manifest rows > index cards is EXPECTED, not lost rows.
# The gap is duplicate video URLs (same file listed under two ids) and old
# revisions (-r1/-r2/-v2/-v3) folded into their episode's card. Every folded
# row is recorded and printed, and the build fails loudly if any row would
# vanish without being recorded. See library/idx/README.md before treating a
# manifest/index difference as a bug.
by_url, order, folded_url = {}, [], []
for r in items:
    u = r['url']
    if u not in by_url:
        by_url[u] = r
        order.append(u)
    elif score(r) > score(by_url[u]):
        folded_url.append(by_url[u])
        by_url[u] = r
    else:
        folded_url.append(r)

# a revision only folds into its episode when that episode's own card exists;
# a standalone "v3" with no base card is its own deliverable and stays.
present = {by_url[u]['id'] for u in order}


def episode_key(card):
    key = REVISION.sub('', card['id'])
    return key if key != card['id'] and key in present else card['id']


winner, folded = {}, []
for u in order:
    r = by_url[u]
    key = episode_key(r)
    cur = winner.get(key)
    if cur is None:
        winner[key] = r
    elif score(r) > score(cur):
        folded.append(cur)
        winner[key] = r
    else:
        folded.append(r)

uniq = []
for u in order:
    r = by_url[u]
    if winner[episode_key(r)] is r:
        title = r.get('title')
        was = prev_titles.get(r['id'])
        if was and title and title != was and title in was:
            title = was
        elif was and not (title or '').strip():
            title = was
        uniq.append({**r, 't': title})

# ADD-ONLY (Main, 15 Dec): this script never removes a row from the manifest.
# A revision that loses to its own episode is FOLDED out of the index cards, not
# deleted: the row stays in the manifest, and the winning card must be present.
# Anything that would make a manifest row vanish is a build failure, loudly.
_kept = {r['id'] for r in uniq}
_folded = {r['id'] for r in folded} | {r['id'] for r in folded_url}
_winner_ids = {winner[episode_key(r)]['id'] for r in folded}
_lost_winner = sorted(_winner_ids - _kept)
if _lost_winner:
    sys.exit(f'FAIL folded revisions with no surviving card: {_lost_winner}')
_vanished = [r['id'] for r in items if r['id'] not in _kept and r['id'] not in _folded]
if _vanished:
    sys.exit(f'FAIL rows would vanish from the index without a recorded fold: {_vanished}')

# fail closed before touching a single file
ids = [r['id'] for r in uniq]
urls = [r['url'] for r in uniq]
dup_ids = sorted({i for i in ids if ids.count(i) > 1})
dup_urls = sorted({u for u in urls if urls.count(u) > 1})
missing = [r['id'] for r in uniq if not (r.get('t') or '').strip()]
if dup_ids or dup_urls or missing:
    sys.exit(f'FAIL build not written: dup ids {dup_ids[:5]} dup urls {dup_urls[:5]} no title {missing[:5]}')

head_items, rest = uniq[:20], uniq[20:]
old = json.loads((D / 'index.json').read_text())['chunks']
chunks, payload = [], {}
for i in range(0, len(rest), 200):
    name = f'p{i // 200 + 1:03d}.json'
    payload[name] = {'items': rest[i:i + 200]}
    chunks.append(name)

H = json.loads((D / 'head.json').read_text())
sections = H['sections']
for s in dict.fromkeys(r['section'] for r in items):
    if s not in sections:
        sections.append(s)
head = {'count': len(uniq), 'sections': sections, 'items': head_items}

for name, body in payload.items():
    (D / name).write_text(json.dumps(body, ensure_ascii=False, separators=(',', ':')))
(D / 'index.json').write_text(json.dumps({'chunks': chunks}, ensure_ascii=False, separators=(',', ':')))
(D / 'head.json').write_text(json.dumps(head, ensure_ascii=False, separators=(',', ':')))
removed = [c for c in old if c not in chunks]
for c in removed:
    (D / c).unlink()

# verify what was just written, not what was in memory
written = list(json.loads((D / 'head.json').read_text())['items'])
for c in json.loads((D / 'index.json').read_text())['chunks']:
    written += json.loads((D / c).read_text())['items']
w_urls = [r['url'] for r in written]
w_ids = [r['id'] for r in written]
bad = [u for u in set(w_urls) if w_urls.count(u) > 1]
if bad or len(set(w_ids)) != len(w_ids) or len(written) != len(uniq):
    sys.exit(f'FAIL written index is wrong: dup urls {bad[:5]} items {len(written)} expected {len(uniq)}')

# every page counter must equal the number of cards on that page; a hand-written
# number that drifts from the cards is a build failure, not a warning.
import re as _re
_ROOT = Path(__file__).resolve().parents[1]

# A page written as head + sections with the tail forgotten loads with a dead
# play button: the card renders, the download works, and ▶ does nothing. The
# writer therefore writes the ending itself on every build, then refuses to
# finish unless the file really ends as a closed document with the player.
_TAIL = ('</main></body></html>\n'
         '<script src="/video-library/assets/lib.js" defer></script>\n')
_pg = _ROOT / 'religious/index.html'
_t = _pg.read_text()
_i = _t.find('<main class="list" id="grid">')
if _i < 0:
    sys.exit('FAIL religious/index.html has no grid marker: refusing this build')
_head, _body = _t[:_i], _t[_i:]
for _frag in ('</main>', '</body>', '</html>',
              '<script src="/video-library/assets/lib.js" defer></script>'):
    _body = _body.replace(_frag, '')
_fixed = _head + _body.rstrip() + '\n' + _TAIL
if _fixed != _t:
    _pg.write_text(_fixed)
    print('page tail restored on religious/index.html', flush=True)

for _page in ('religious/index.html',):
    _t = (_ROOT / _page).read_text()
    _cards = len(_re.findall(r'<section class="ep"', _t))
    _m = _re.search(r'id="epcount">(\d+) حلقة', _t)
    if _m and int(_m.group(1)) != _cards:
        sys.exit(f'FAIL {_page}: counter {_m.group(1)} != cards {_cards}')
    print('page counter check', _page, _cards, 'cards OK')
    if _page == 'religious/index.html':
        _rel = _cards

# Structure gate: a card whose cover is not wrapped in .shot leaves the play button
# anchored to the whole figure, so it lands on the download link. Every card must
# carry exactly one figure, one .shot, one cover image and one play button, and the
# counter must equal the card count. Any difference fails the build.
for _page in ('religious/index.html',):
    _t = (_ROOT / _page).read_text()
    _cards = len(_re.findall(r'<section class="ep"', _t))
    _n = {'shot': _t.count('<div class="shot">'),
          'figure': _t.count('<figure class="epfig">'),
          'cover': len(_re.findall(r'class="epimg"', _t)),
          'play': len(_re.findall(r'<button class="play"', _t))}
    _bad = {k: v for k, v in _n.items() if v != _cards}
    if _bad:
        sys.exit('FAIL %s: %d cards but %r - refusing this build' % (_page, _cards, _bad))
    print('structure check:', _cards, 'cards =', _n['shot'], 'shot =', _n['figure'],
          'figure =', _n['cover'], 'cover =', _n['play'], 'play', flush=True)

# Gate: read what was just written, byte by byte, and refuse the build if the
# document is not closed or the player script is not at its end.
_last = _pg.read_text()[-100:]
if '</html>' not in _last:
    sys.exit('FAIL religious/index.html does not end with </html>; last 100 bytes: %r'
             ' - refusing this build' % _last)
if '<script' not in _pg.read_text()[-400:]:
    sys.exit('FAIL religious/index.html does not load the player script near its end'
             ' - refusing this build')
print('page ending check: </html> at the end, player script present', flush=True)
# keep the manifest counters honest on every build
_before = {r['id'] for r in M['items']}
M['count'] = len(items)
M['episodes_total'] = sum(1 for r in items if not r.get('legacy'))
M['episodes_religious'] = _rel
Path('library/manifest.json').write_text(json.dumps(M, ensure_ascii=False))
print('counters', M['count'], M['episodes_total'], M['episodes_religious'])

print('manifest rows', len(items), '(unchanged, add-only) | index cards', len(uniq),
      '| folded revisions', len(folded) + len(folded_url))
if folded or folded_url:
    print('folded into their episode card (rows kept in the manifest):',
          [r['id'] for r in folded + folded_url])
print('chunks', len(chunks), chunks[0], chunks[-1], 'removed stale', removed)
print('dup urls 0 dup ids 0 | head.count', head['count'], 'index total', len(written))

# --push commits and pushes the build while the lock is still held, so no add
# can land between the rebuild and the push.
if '--push' in sys.argv:
    # دفعة واحدة = commit واحد (Git Data API)، والقفل المحلي في إيدينا
    _files = {}
    for _rel in ['library/idx/index.json', 'library/idx/head.json',
                 'religious/index.html'] + ['library/idx/' + c for c in chunks]:
        _files[_rel] = open(_rel, 'rb').read()
    _files['library/manifest.json'] = Path('library/manifest.json').read_bytes()
    _sha = commit_batch(_files, 'library: rebuild idx (%d cards, دفعة واحدة)' % len(uniq))
    print('push:', _sha or 'لا تغيير')
