#!/usr/bin/env python3
"""تنظيف صفحة الكرتون: كارت واحد لكل ملف، وعناوين عربية لكروت الشورتس المسماة بالسلاج.

1) أي data-src متكرر: بنسيب أول كارت وبنشيل الباقي.
2) أي كارت عنوانه سلاج: العنوان من المانيفست لو عربي، وإلا من الحلقة الأم + «شورت».
3) العدّاد بيتحسب من الكروت: حلقات + مجمعات + شورتس.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'cartoon/index.html'
MAN = ROOT / 'library/manifest.json'
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
PARTS = {'a': 'أ', 'b': 'ب', 'c': 'ج'}
ARABIC = re.compile(r'[\u0600-\u06FF]')
SLUG = re.compile(r'^[a-z0-9][a-z0-9-]*$')


def ar(n):
    return str(n).translate(AR)


def base(u):
    return u.rsplit('/', 1)[-1]


html = PAGE.read_text(encoding='utf-8')
man = {i['id']: i for i in json.loads(MAN.read_text(encoding='utf-8'))['items']}
cards = re.findall(r'<article class="card".*?</article>', html, re.S)


# عناوين اتقررت بإيد: صفوفها في المانيفست سلاج ومالهاش حلقة أم بعنوان عربي
FIXED_TITLES = {'short-kz-ep23': 'الجِسرُ الخَشَبي — شورت'}


def title_for(slug):
    """عنوان عربي لسلاج كارت شورت، أو None لو مش قادر أستنتجه."""
    if slug in FIXED_TITLES:
        return FIXED_TITLES[slug]
    row = man.get('cartoon/' + slug)
    if row and ARABIC.search(row.get('title') or ''):
        return row['title']
    m = re.match(r'^short-hikayat-ep(\d+)(?:-([abc]))?(?:-r\d+)?$', slug)
    if m:
        n = int(m.group(1))
        parent = man.get('cartoon/hikayat-ep%d' % n, {}).get('title')
        if parent and ARABIC.search(parent):
            return parent + (' — شورت ' + PARTS[m.group(2)] if m.group(2) else ' — شورت')
    m = re.match(r'^short-kz-ep(\d+)', slug)
    if m:
        n = int(m.group(1))
        for k, row in man.items():
            if re.match(r'^cartoon/kz-ep0*%d-' % n, k) and ARABIC.search(row.get('title') or ''):
                return row['title'] + ' — شورت'
    m = re.match(r'^kz-ep(\d+)-', slug)
    if m:
        n = int(m.group(1))
        for k, row in man.items():
            if re.match(r'^cartoon/hikayat-ep%d$' % n, k) and ARABIC.search(row.get('title') or ''):
                return row['title']
    return None


def fix_card(c):
    t = re.search(r'<h2[^>]*>(.*?)</h2>', c, re.S)
    if not t:
        return c, None
    cur = t.group(1).strip()
    if not SLUG.match(cur):
        return c, None
    new = title_for(cur)
    if not new:
        return c, None
    c2 = c.replace('>%s<' % cur, '>%s<' % new)
    c2 = re.sub(r'data-q="[^"]*"', lambda m: 'data-q="%s"' % new, c2, count=1)
    c2 = re.sub(r'alt="[^"]*"', 'alt="%s"' % new, c2, count=1)
    return c2, (cur, new)


pieces = re.split(r'(<article class="card".*?</article>)', html, flags=re.S)
out, seen, dropped, fixed, left = [], set(), [], [], []
for p in pieces:
    if not p.startswith('<article class="card"'):
        out.append(p)
        continue
    u = re.search(r'data-src="([^"]+)"', p)
    key = u.group(1) if u else p
    if key in seen:
        dropped.append(base(key))
        continue
    seen.add(key)
    p2, ch = fix_card(p)
    if ch:
        fixed.append(ch)
    else:
        t = re.search(r'<h2[^>]*>(.*?)</h2>', p2, re.S)
        if t and SLUG.match(t.group(1).strip()):
            left.append(t.group(1).strip())
    out.append(p2)

html2 = ''.join(out)
cards2 = re.findall(r'<article class="card".*?</article>', html2, re.S)
n_comp = sum(1 for c in cards2 if 'comp-' in c)
n_short = sum(1 for c in cards2 if re.search(r'data-src="[^"]*/short-', c))
n_eps = len(cards2) - n_comp - n_short
html2 = re.sub(r'<p class="count">[^<]*</p>',
               '<p class="count">%s حلقة + %s مجمعات + %s شورتس</p>' % (ar(n_eps), ar(n_comp), ar(n_short)),
               html2, count=1)
PAGE.write_text(html2, encoding='utf-8')
print('cards', len(cards), '->', len(cards2), '| dropped', len(dropped), dropped)
print('titles fixed', len(fixed))
for a, b in fixed:
    print('   ', a, '->', b)
print('still slug-titled', left)
print('counter', n_eps, '+', n_comp, '+', n_short)
