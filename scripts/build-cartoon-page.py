#!/usr/bin/env python3
"""يضيف كروت الحلقات الناقصة لصفحة الكرتون، بنفس الماركب والترتيب الموجود.

- بيقرأ library/manifest.json (مصدر الحقيقة) وصفحة cartoon/index.html.
- بيضيف كارت لكل حلقة hikayat أو kz في المانيفست ومالهاش كارت.
- المجموعات وترتيبها مايتغيروش: حكايات القرية — جديد، مجمعات طويلة، الحلقات.
- كروت kz الجديدة بتتحط أول المجموعة الأولى (الأحدث الأول)، وكروت hikayat بعدها
  بنفس ترتيب الصفحة (رقم تنازلي).
- بيصلّح data-q البايظ في كروت hikayat 41–45، وبيظبط العدّاد.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / 'cartoon/index.html'
MAN = ROOT / 'library/manifest.json'
AR = str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩')
G1 = 'حكايات القرية — جديد'
G2 = 'مجمعات طويلة'
G3 = 'الحلقات'


def ar(n):
    return str(n).translate(AR)


def esc(s):
    return (s or '').replace('&', '&amp;').replace('"', '&quot;').replace('<', '&lt;')


def base(u):
    return u.rsplit('/', 1)[-1]


def card_hikayat(title, n, url, poster):
    thumb = (f'<img loading="lazy" src="{esc(poster)}" alt="{esc(title)}">' if poster
             else '<div class="noimg">بدون غلاف</div>')
    return (f'<article class="card" data-q="{esc(title)} {ar(n)} {n} cartoon {n}">\n'
            f'<div class="thumb">{thumb}<span class="num">{ar(n)}</span>'
            f'<button class="play" type="button" data-src="{esc(url)}" data-poster="{esc(poster or "")}" aria-label="تشغيل">▶</button></div>\n'
            f'<div class="body"><h2>{esc(title)}</h2><div class="acts">'
            f'<a class="dl" href="{esc(url)}" download>تحميل</a></div></div>\n</article>')


def card_kz(title, n, url, cover):
    return (f'<article class="card" id="kz-ep{n}" data-q="{esc(title)} {ar(n)} {n} حكايات القرية">\n'
            f'<div class="thumb"><img loading="lazy" width="1920" height="1080" src="{esc(cover)}" alt="{esc(title)}">'
            f'<span class="num">{ar(n)}</span><button class="play" type="button" data-src="{esc(url)}" '
            f'data-poster="{esc(cover)}" aria-label="تشغيل {esc(title)}">▶</button></div>\n'
            f'<div class="body"><h2>{esc(title)}</h2><div class="acts">'
            f'<a class="dl" href="{esc(url)}" download>تحميل</a></div></div></article>')


def split_groups(html):
    parts = re.split(r'(<div class="gtitle"[^>]*>[^<]*</div>)', html)
    return parts



def retrofit(html):
    """أي كارت noimg بقى له غلاف على الديسك: نحط الصورة مكان البلاسهولدر."""
    def fix(m):
        card = m.group(0)
        if 'class="noimg"' not in card:
            return card
        src = re.search(r'data-src="([^"]+)"', card)
        if not src:
            return card
        jpg = base(src.group(1))[:-4] + '.jpg'
        if not (ROOT / 'cartoon' / jpg).exists():
            return card
        url = 'https://mo444444444444444-coder.github.io/video-library/cartoon/' + jpg
        t = re.search(r'<h2[^>]*>(.*?)</h2>', card, re.S)
        title = t.group(1) if t else ''
        card = card.replace('<div class="noimg">بدون غلاف</div>',
                            '<img loading="lazy" src="%s" alt="%s">' % (url, title))
        card = re.sub(r'data-poster="[^"]*"', 'data-poster="%s"' % url, card)
        return card
    return re.sub(r'<article class="card".*?</article>', fix, html, flags=re.S)


html = retrofit(PAGE.read_text(encoding='utf-8'))
man = json.loads(MAN.read_text(encoding='utf-8'))
items = man['items']

cards = re.findall(r'<article class="card".*?</article>', html, re.S)
have = {base(re.search(r'data-src="([^"]+)"', c).group(1)) for c in cards if 'data-src=' in c}
have_h = {int(m.group(1)) for c in cards for m in [re.search(r'hikayat-ep(\d+)', c)] if m}
have_k = {int(m.group(1)) for c in cards for m in [re.search(r'id="kz-ep(\d+)"', c)] if m}

# كروت ناقصة: hikayat وkz بس (باقي السلاسل كروتها منسوخة بإيد وليها روابط يوتيوب)
hik, kz = [], []
for it in items:
    t = it['id'].split('/')[-1]
    u = it.get('url') or ''
    if not u or base(u) in have:
        continue
    m = re.match(r'hikayat-ep(\d+)', t)
    if m and it.get('section') == 'حكايات زمان' and int(m.group(1)) not in have_h:
        hik.append((int(m.group(1)), it))
        continue
    m = re.match(r'kz-ep(\d+)-', t)
    if m and int(m.group(1)) not in have_k:
        kz.append((int(m.group(1)), it))

REV = re.compile(r'-(r|v)(\d+)$')
def newest(rows):
    """كارت واحد لكل رقم: الأحدث مراجعة، وغير المراجعة قبل المراجعة."""
    best = {}
    for n, it in rows:
        t = it['id'].split('/')[-1]
        m = REV.search(t)
        score = (int(m.group(2)) if m else 999, 1 if not m else 0)
        if n not in best or score > best[n][0]:
            best[n] = (score, it)
    return sorted(((n, v[1]) for n, v in best.items()), key=lambda x: -x[0])

hik = newest(hik)
kz = newest(kz)
try:
    with open('/tmp/vl-new-links.txt', 'w') as _f:
        for n, it in kz:
            _f.write(it['url'] + '\n')
        for n, it in hik:
            _f.write(it['url'] + '\n')

except Exception as _e:
    print('warn: could not write /tmp/vl-new-links.txt', _e)

new_h = []
for n, it in hik:
    jpg = ROOT / 'cartoon' / f'hikayat-ep{n}.jpg'
    poster = f'https://mo444444444444444-coder.github.io/video-library/cartoon/hikayat-ep{n}.jpg' if jpg.exists() else (it.get('poster') or '')
    new_h.append(card_hikayat(it['title'], n, it['url'], poster))

# الشورتس: كل صف short-* مالوش كارت
shorts = []
for it in items:
    t = it['id'].split('/')[-1]
    u = it.get('url') or ''
    if not u or base(u) in have:
        continue
    if re.match(r'short-(hikayat|kz)-ep', t):
        shorts.append(it)


def _short_num(it):
    m = re.search(r'ep(\d+)', it['id'].split('/')[-1])
    return int(m.group(1)) if m else 0


shorts.sort(key=lambda it: (-_short_num(it), it['id']))

new_s = []
for it in shorts:
    t = it['id'].split('/')[-1]
    n = _short_num(it)
    own = ROOT / 'cartoon' / (t + '.jpg')
    ep = ROOT / 'cartoon' / f'hikayat-ep{n}.jpg'
    if ep.exists():
        poster = f'https://mo444444444444444-coder.github.io/video-library/cartoon/hikayat-ep{n}.jpg'
    elif own.exists():
        poster = f'https://mo444444444444444-coder.github.io/video-library/cartoon/{t}.jpg'
    else:
        poster = it.get('poster') or ''
    new_s.append(card_hikayat(it['title'], n, it['url'], poster))
try:
    with open('/tmp/vl-new-links.txt', 'a') as _f:
        for _it in shorts:
            _f.write(_it['url'] + '\n')
except Exception as _e:
    print('warn: shorts links', _e)

new_k = []
for n, it in kz:
    cover = it.get('poster') or re.sub(r'[^/]+$', f'ep{n}_cover.png', it['url'])
    new_k.append(card_kz(it['title'], n, it['url'], cover))

# تقسيم الصفحة على المجموعات وإدخال الكروت الجديدة
parts = split_groups(html)
out = []
gi = 0
for p in parts:
    m = re.match(r'<div class="gtitle"[^>]*>([^<]*)</div>', p)
    if m:
        out.append(p)
        continue
    if not out or '<article class="card"' not in p:
        out.append(p)
        continue
    gi += 1
    if gi == 1:
        # المجموعة الأولى: كروت kz الجديدة الأول، وبعدها كروت hikayat الجديدة، وبعدها الموجود
        p = (''.join(new_k) + '\n' + ''.join(new_h) + '\n' + p.lstrip('\n'))
    out.append(p)
html2 = ''.join(out)

# مجموعة «شورتس» تحت الحلقات الكاملة (آخر مجموعة)
if new_s:
    _m = re.search(r'<p class="more" id="more">', html2)
    _ins = ''.join(new_s) + '\n'
    if _m:
        html2 = html2[:_m.start()] + '<div class="gtitle">شورتس</div>\n' + _ins + html2[_m.start():]
    else:
        html2 = html2.replace('</main>', '<div class="gtitle">شورتس</div>\n' + _ins + '</main>')

# إصلاح data-q لكروت hikayat 41–45 (كلها مكتوب فيها 40)
for n in (41, 42, 43, 44, 45):
    pat = re.compile(r'(<article class="card" data-q="[^"]*?) 40 cartoon 40(">\s*<div class="thumb">.*?data-src="[^"]*/hikayat-ep%d[^"]*")' % n, re.S)
    html2 = pat.sub(lambda m: m.group(1) + f' {ar(n)} {n} cartoon {n}' + m.group(2), html2, count=1)

cards2 = re.findall(r'<article class="card".*?</article>', html2, re.S)
n_cards = len(cards2)
n_comp = sum(1 for c in cards2 if 'comp-' in c)
n_short = sum(1 for c in cards2 if re.search(r'/short-(hikayat|kz)-ep', c))
n_eps = n_cards - n_comp - n_short
new_count = f'<p class="count">{ar(n_eps)} حلقة + {ar(n_comp)} مجمعات + {ar(n_short)} شورتس</p>'
html2, k = re.subn(r'<p class="count">[^<]*</p>', new_count, html2, count=1)
if k != 1:
    sys.exit('FAIL no page counter found')
PAGE.write_text(html2, encoding='utf-8')
print('cards', len(cards), '->', n_cards, '| added hikayat', len(new_h), '| added kz', len(new_k), '| added shorts', len(new_s), '| counter', n_eps, '+', n_comp, '+', n_short)
