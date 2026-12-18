#!/usr/bin/env python3
"""بوابة صفحة الكرتون: عدد الكروت = العدّاد، وكل data-src بيرجع 206 بالتسلسل."""
import os, re, subprocess, sys, time
from pathlib import Path

PAGE = Path(__file__).resolve().parents[1] / 'cartoon/index.html'
AR = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
html = PAGE.read_text(encoding='utf-8')
cards = re.findall(r'<article class="card".*?</article>', html, re.S)
comp = sum(1 for c in cards if 'comp-' in c)
m = re.search(r'<p class="count">([^<]*)</p>', html)
if not m:
    sys.exit('FAIL: no page counter')
nums = [int(x) for x in re.findall(r'\d+', m.group(1).translate(AR))]
want = (len(cards) - comp, comp)
got = (nums[0], nums[1] if len(nums) > 1 else None)
print('cards', len(cards), '| counter says', got, '| expected', want)
if got != want:
    sys.exit('FAIL: counter %r != cards %r' % (got, want))
if 'class="noimg"' in html:
    sys.exit('FAIL: %d cards have no cover' % html.count('class="noimg"'))
if len({c for c in re.findall(r'<article class="card" id="([^"]+)"', html)}) != len(re.findall(r'<article class="card" id="([^"]+)"', html)):
    sys.exit('FAIL: duplicate card ids')
srcs = re.findall(r'data-src="([^"]+)"', html)
_lim = os.environ.get('GATE_LIMIT')
if _lim:
    srcs = srcs[:int(_lim)]
print('checking', len(srcs), 'links (sequential)')
bad = []
for i, u in enumerate(srcs, 1):
    code = ''
    for attempt in range(6):
        code = subprocess.run(['curl', '-s', '-o', '/dev/null', '-m', '40', '-r', '0-1023', '-L',
                               '-w', '%{http_code}', u], capture_output=True, text=True).stdout.strip()
        if code == '206':
            break
        time.sleep(1.5 * (2 ** attempt))
    if code != '206':
        bad.append((u, code))
    time.sleep(0.4)
    if i % 50 == 0:
        print('  ', i, 'done, bad so far', len(bad))
if bad:
    for u, c in bad[:20]:
        print('BAD', c, u)
    sys.exit('FAIL: %d links did not return 206' % len(bad))
print('GATE PASS:', len(cards), 'cards,', len(srcs), 'links 206')

