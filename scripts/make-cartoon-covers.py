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

done, failed = [], []
for n, url in sorted(targets.items()):
    out = CART / f'hikayat-ep{n}.jpg'
    for attempt, ss in enumerate(('3', '6', '10')):
        r = subprocess.run(['timeout', '45', 'ffmpeg', '-v', 'error', '-y', '-ss', ss, '-i', url,
                            '-frames:v', '1', '-vf', 'scale=480:-2', '-q:v', '5', str(out)],
                           capture_output=True, text=True)
        if r.returncode == 0 and out.exists() and out.stat().st_size > 2000:
            done.append(n)
            break
        if out.exists():
            try:
                out.unlink()
            except OSError:
                pass
        time.sleep(1.5 * (attempt + 1))
    else:
        failed.append(n)

print('covers made', len(done), '| failed', len(failed), failed)
if failed:
    print('FAILED_COVERS: ' + ' '.join(str(x) for x in failed))
    sys.exit('FAIL: %d covers missing: %s' % (len(failed), failed))

