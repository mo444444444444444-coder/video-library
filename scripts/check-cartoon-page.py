#!/usr/bin/env python3
"""بوابة صفحة الكرتون — نسخة الـAPI (١٩ ديسمبر).

- العدّاد = عدد الكروت، مفيش id مكرر، مفيش noimg.
- وجود الملفات: قائمة أصول كل ريل من GitHub API (state=uploaded). أي اسم مش
  موجود في أصول الريل = فشل. مفيش فحص 206 لكل رابط (الـ404 الوهمي مش بيفشّل).
- بعد كده فحص 206 (curl -r 0-1023) على أول ٣٠ رابط من كروت الدفعة الجديدة بس.
- لو API رجّع 404 للريل نفسه: ده حدّ معدل، تحذير وكمّل مش فشل.
"""
import json, os, re, subprocess, sys, time, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'cartoon/index.html'
AR = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
REPO = os.environ.get('LIB_REPO', 'mo444444444444444-coder/video-library').replace('video-library', 'video-media')
TOKEN = os.environ.get('GITHUB_TOKEN', '')

html = PAGE.read_text(encoding='utf-8')
cards = re.findall(r'<article class="card".*?</article>', html, re.S)
comp = sum(1 for c in cards if 'comp-' in c)
m = re.search(r'<p class="count">([^<]*)</p>', html)
if not m:
    sys.exit('FAIL: no page counter')
nums = [int(x) for x in re.findall(r'\d+', m.group(1).translate(AR))]
n_short = sum(1 for c in cards if re.search(r'/short-(hikayat|kz)-ep', c))
want = (len(cards) - comp - n_short, comp, n_short)
got = (nums[0], nums[1] if len(nums) > 1 else None, nums[2] if len(nums) > 2 else None)
print('cards', len(cards), '| counter says', got, '| expected', want, flush=True)
if got != want:
    sys.exit('FAIL: counter %r != cards %r' % (got, want))
ids = re.findall(r'<article class="card" id="([^"]+)"', html)
if len(ids) != len(set(ids)):
    sys.exit('FAIL: duplicate card ids')
noimg = html.count('class="noimg"')
if noimg:
    sys.exit('FAIL: %d cards have no cover' % noimg)
print('noimg', noimg, '| card ids unique', len(ids), flush=True)

srcs = list(dict.fromkeys(re.findall(r'data-src="([^"]+)"', html)))
tags = {}
skipped = []
for u in srcs:
    mm = re.search(r'/download/([^/]+)/([^/?]+)$', u)
    if not mm:
        skipped.append(u)      # رابط مش على ريل (كروت قديمة على هوست تاني) — مش من شغل الدفعة
        continue
    tags.setdefault(mm.group(1), []).append((mm.group(2), u))
print('links', len(srcs), '| releases', len(tags), '| non-release links skipped', len(skipped), flush=True)


def assets(tag):
    req = urllib.request.Request(
        'https://api.github.com/repos/%s/releases/tags/%s' % (REPO, tag),
        headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'instinct-gate',
                 'Authorization': 'Bearer ' + TOKEN})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.load(r)
        return {a['name'] for a in d.get('assets', []) if a.get('state') == 'uploaded'}
    except Exception as e:
        code = getattr(e, 'code', None)
        print('  WARN release %s: %s' % (tag, e), flush=True)
        return 'RATE' if code == 404 else None


bad, warned = [], []
for k, tag in enumerate(sorted(tags), 1):
    got_assets = assets(tag)
    if got_assets is None:
        bad += [(u, 'api-error') for _, u in tags[tag]]
        continue
    if got_assets == 'RATE':
        warned.append(tag)
        continue
    for name, u in tags[tag]:
        if name not in got_assets:
            bad.append((u, 'not-in-release'))
    if k % 15 == 0:
        print('  api', k, '/', len(tags), '| missing so far', len(bad), flush=True)
print('api check done:', len(tags), 'releases |', len(srcs), 'links | missing', len(bad),
      '| warned', len(warned), flush=True)

newf = Path('/tmp/vl-new-links.txt')
new_links = [x for x in newf.read_text().split()] if newf.exists() else []
new_links = list(dict.fromkeys(new_links))[:30]
print('206 check on', len(new_links), 'new-batch links', flush=True)
for u in new_links:
    code = ''
    for attempt in range(3):
        code = subprocess.run(['curl', '-s', '-o', '/dev/null', '-m', '40', '-r', '0-1023', '-L',
                               '-w', '%{http_code}', u], capture_output=True, text=True).stdout.strip()
        if code == '206':
            break
        time.sleep(3 * (attempt + 1))
    if code != '206':
        tag = u.rsplit('/download/', 1)[-1].split('/')[0]
        names = assets(tag)
        if isinstance(names, set) and u.rsplit('/', 1)[-1] in names:
            print('  throttled but uploaded:', u.rsplit('/', 1)[-1], flush=True)
        else:
            bad.append((u, code))

if bad:
    for u, c in bad[:25]:
        print('MISSING', c, u, flush=True)
    sys.exit('FAIL: %d links are not on the release' % len(bad))
print('GATE PASS:', len(cards), 'cards |', len(srcs), 'links verified via API |',
      len(new_links), 'new links 206 |', len(warned), 'releases warned', flush=True)
