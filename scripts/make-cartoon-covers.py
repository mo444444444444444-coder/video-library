#!/usr/bin/env python3
"""أغلفة كروت حكايات زمان: فريم عند 3 ثواني من الفيديو نفسه.

- لكل حلقة hikayat في المانيفست وملهاش cartoon/hikayat-epNN.jpg، بيسحب فريم واحد
  من رابط الريل (-ss قبل -i عشان ينزّل الجزء المطلوب بس)، scale 480، jpg q5.
- لو ffmpeg مش موجود أو فشل سحب، بيخرج بفشل ومفيش بناء صفحة بعده.
"""
import json, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CART = ROOT / 'cartoon'
man = json.loads((ROOT / 'library/manifest.json').read_text(encoding='utf-8'))

if not subprocess.run(['which', 'ffmpeg'], capture_output=True).returncode == 0:
    sys.exit('FAIL: ffmpeg not found on this box')

targets = {}
for it in man['items']:
    t = it['id'].split('/')[-1]
    if not t.startswith('hikayat-ep') or it.get('section') != 'حكايات زمان':
        continue
    n = int(t.split('ep')[1].split('-')[0])
    if (CART / f'hikayat-ep{n}.jpg').exists():
        continue
    targets.setdefault(n, it['url'])

# أي كارت في الصفحة لسه بدون غلاف: نعمله من الفيديو بتاعه
PAGE = ROOT / 'cartoon/index.html'
if PAGE.exists():
    import re as _re
    _h = PAGE.read_text(encoding='utf-8')
    for _c in _re.findall(r'<article class="card".*?</article>', _h, _re.S):
        if 'class="noimg"' not in _c:
            continue
        _s = _re.search(r'data-src="([^"]+)"', _c)
        if not _s:
            continue
        _base = _s.group(1).rsplit('/', 1)[-1]
        _n = int(_base.split('ep')[1].split('-')[0].split('.')[0]) if 'ep' in _base else 0
        if _n and not (CART / ('hikayat-ep%d.jpg' % _n)).exists():
            targets.setdefault(_n, _s.group(1))

done, failed = [], []
for n, url in sorted(targets.items()):
    out = CART / f'hikayat-ep{n}.jpg'
    for attempt in range(3):
        r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '3', '-i', url,
                            '-frames:v', '1', '-vf', 'scale=480:-2', '-q:v', '5', str(out)],
                           capture_output=True, text=True)
        if r.returncode == 0 and out.exists() and out.stat().st_size > 2000:
            done.append(n)
            break
        time.sleep(1.5 * (attempt + 1))
    else:
        failed.append(n)

print('covers made', len(done), '| already there', 86 - len(targets) - 0, '| failed', failed)
if failed:
    sys.exit('FAIL: %d covers missing: %s' % (len(failed), failed))
