#!/usr/bin/env python3
"""يصلّح أغلفة كروت الكرتون من أصول كل ريل.

الكارت كان بيطلب `ep141_cover.png` والريل فيه
`kz-ep141-..._cover_1920x1080.png`. السكربت بيقرأ أصول كل ريل من GitHub API
وبيدوّر على الغلاف الصح: اسم الفيديو + `_cover`، وبعده أي أصل لنفس رقم الحلقة
فيه `cover`. بيعيد كتابة src و data-poster، وبيطبع كل غلاف مالوش بديل.
"""
import json, os, re, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'cartoon/index.html'
MEDIA = 'https://github.com/mo444444444444444-coder/video-media/releases/download/'
TOKEN = os.environ.get('GITHUB_TOKEN', '')
CACHE = Path('/tmp/assets.json')

html = PAGE.read_text(encoding='utf-8')
cards = list(re.finditer(r'<article class="card" id="([^"]+)"(.*?)</article>', html, re.S))
print('cards:', len(cards))

cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}


def assets(tag):
    if tag in cache:
        return cache[tag]
    u = 'https://api.github.com/repos/mo444444444444444-coder/video-media/releases/tags/' + tag
    r = urllib.request.Request(u, headers={'Accept': 'application/vnd.github+json',
                                           'User-Agent': 'fix-covers', 'Authorization': 'Bearer ' + TOKEN})
    try:
        d = json.load(urllib.request.urlopen(r, timeout=30))
        names = [a['name'] for a in d['assets'] if a.get('state') == 'uploaded']
    except Exception as e:
        print('  ERR', tag, e)
        return None
    cache[tag] = names
    return names


edits = []          # (old_url, new_url)
no_cover = []       # (card_id, release)
seen_tags = set()

for m in cards:
    cid, body = m.group(1), m.group(2)
    v = re.search(r'data-src="([^"]+)"', body)
    c = re.search(r'data-poster="([^"]+)"', body) or re.search(r'<img[^>]+src="([^"]+)"', body)
    if not (v and c):
        continue
    vm = re.search(r'/download/([^/]+)/([^/]+)$', v.group(1))
    cm = re.search(r'/download/([^/]+)/([^/]+)$', c.group(1))
    if not (vm and cm):
        continue
    tag, vfile = vm.group(1), vm.group(2)
    ctag, cfile = cm.group(1), cm.group(2)
    names = assets(ctag)
    if names is None:
        continue
    seen_tags.add(ctag)
    if cfile in set(names):
        continue
    vbase = re.sub(r'\.(mp4|mov|webm)$', '', vfile, flags=re.I)
    pick = None
    for cand in (vbase + '_cover_1920x1080.png', vbase + '_cover.png'):
        if cand in names:
            pick = cand
            break
    if not pick:
        em = re.search(r'ep0*(\d+)', vfile, re.I) or re.search(r'ep0*(\d+)', cfile, re.I)
        if em:
            n = int(em.group(1))
            cands = [x for x in names if re.search(r'ep0*%d\b' % n, x, re.I) and 'cover' in x.lower()]
            if cands:
                cands.sort(key=len)
                pick = cands[0]
    if not pick:
        no_cover.append((cid, ctag))
        continue
    new = MEDIA + ctag + '/' + pick
    if new != c.group(1):
        edits.append((c.group(1), new))

print('releases checked:', len(seen_tags), '| covers rewritten:', len(edits), '| no cover on release:', len(no_cover))
for old, new in edits:
    html = html.replace(old, new)
PAGE.write_text(html, encoding='utf-8')
CACHE.write_text(json.dumps(cache))
print('cards without any cover asset:', len(no_cover))
for cid, tag in no_cover[:15]:
    print('   ', cid, tag)
