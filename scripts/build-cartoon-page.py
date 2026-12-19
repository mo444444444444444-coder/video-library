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
    _m = re.search(r'</main>', html2)
    _ins = ''.join(new_s) + '\n'
    if _m:
        html2 = html2[:_m.start()] + '<div class="gtitle">شورتس</div>\n' + _ins + html2[_m.start():]
    else:
        html2 = html2 + '<div class="gtitle">شورتس</div>\n' + _ins

# إصلاح data-q لكروت hikayat 41–45 (كلها مكتوب فيها 40)
for n in (41, 42, 43, 44, 45):
    pat = re.compile(r'(<article class="card" data-q="[^"]*?) 40 cartoon 40(">\s*<div class="thumb">.*?data-src="[^"]*/hikayat-ep%d[^"]*")' % n, re.S)
    html2 = pat.sub(lambda m: m.group(1) + f' {ar(n)} {n} cartoon {n}' + m.group(2), html2, count=1)



# ---------- واجهة الاستخدام: بحث + فلاتر + تحميل تدريجي ----------
TOOLS_HTML = """<div class="ctools" id="ctools">
  <input id="q" type="search" inputmode="search" placeholder="اكتب اسم الحلقة أو رقمها…" autocomplete="off" aria-label="بحث">
  <div class="cchips" id="ch-ch">
    <button type="button" class="cchip on" data-ch="all">الكل</button>
    <button type="button" class="cchip" data-ch="kz">الكرتون زمان</button>
    <button type="button" class="cchip" data-ch="hik">حكايات القراية</button>
    <button type="button" class="cchip" data-ch="short">شورتس</button>
    <button type="button" class="cchip" data-ch="comp">مجمعات</button>
  </div>
  <div class="cchips" id="ch-type">
    <button type="button" class="cchip on" data-type="all">الكل</button>
    <button type="button" class="cchip" data-type="ep">حلقات</button>
    <button type="button" class="cchip" data-type="short">شورتس</button>
  </div>
  <div class="cres" id="res"></div>
</div>"""

TOOLS_CSS = """<style>
.ctools{position:sticky;top:52px;z-index:15;background:rgba(11,26,51,.97);border-bottom:1px solid var(--line);padding:8px 12px 10px}
.ctools input{width:100%;min-height:42px;border-radius:12px;border:1px solid var(--line);background:#0f2242;color:var(--ink);padding:8px 12px;font-size:15px}
.cchips{display:flex;flex-wrap:wrap;gap:8px;padding:8px 0 0}
.cchips::-webkit-scrollbar{display:none}
.cchip{flex:0 0 auto;border:1px solid var(--line);background:#12294d;color:var(--dim);border-radius:999px;padding:7px 14px;font-size:13.5px;min-height:36px}
.cchip.on{background:var(--gold);color:#22180a;border-color:var(--gold);font-weight:700}
.cres{color:var(--dim);font-size:12.5px;padding-top:6px}
.tools:not(#ctools){display:none!important}
</style>"""

TOOLS_JS = """<script>
(function(){
  var grid=document.getElementById('grid'); if(!grid) return;
  var cards=[].slice.call(grid.querySelectorAll('article.card'));
  function norm(s){return (s||'').replace(/[\u064B-\u0652\u0670\u0640]/g,'')
    .replace(/[\u0623\u0625\u0622\u0627]/g,'\u0627').replace(/\u0649/g,'\u064A').replace(/\u0629/g,'\u0647')
    .replace(/[\u0660-\u0669]/g,function(d){return String('\u0660\u0661\u0662\u0663\u0664\u0665\u0666\u0667\u0668\u0669'.indexOf(d))})
    .toLowerCase();}
  cards.forEach(function(c){
    var srcEl=c.querySelector('[data-src]');
    var src=srcEl?srcEl.getAttribute('data-src'):'';
    var isShort=/\/short-/.test(src);
    var isComp=/comp-/.test(src);
    var ch=(c.id&&c.id.indexOf('kz-ep')===0)?'kz':(isShort?'short':(isComp?'comp':'hik'));
    c.setAttribute('data-ch',ch);
    c.setAttribute('data-type',isShort?'short':(isComp?'comp':'ep'));
    var h=c.querySelector('h2');
    c._q=norm(c.getAttribute('data-q')+' '+(h?h.textContent:''));
    var im=c.querySelector('img'); if(im){im.setAttribute('decoding','async');}
  });
  var ch='all',ty='all',q='';
  function apply(){
    var n=0, m=document.getElementById('more');
    cards.forEach(function(c){
      var ok=(ch==='all'||c.getAttribute('data-ch')===ch)&&(ty==='all'||c.getAttribute('data-type')===ty)&&(!q||c._q.indexOf(q)>=0);
      c.style.display=ok?'':'none'; if(ok)n++;
    });
    document.querySelectorAll('.gtitle').forEach(function(g){
      var vis=false, el=g.nextElementSibling;
      while(el && !el.classList.contains('gtitle')){ if(el.classList.contains('card')&&el.style.display!=='none'){vis=true;break;} el=el.nextElementSibling; }
      g.style.display=vis?'':'none';
    });
    var r=document.getElementById('res'); if(r) r.textContent=n+' نتيجة';
    if(m) m.style.display=(q||ch!=='all'||ty!=='all')?'none':'';
  }
  function chips(id,attr,set){
    var box=document.getElementById(id); if(!box) return;
    box.addEventListener('click',function(e){
      var b=e.target.closest('.cchip'); if(!b) return;
      box.querySelectorAll('.cchip').forEach(function(x){x.classList.remove('on')});
      b.classList.add('on'); set(b.getAttribute(attr)); apply();
    });
  }
  var qi=document.getElementById('q');
  if(qi) qi.addEventListener('input',function(){ q=norm(this.value.trim()); apply(); });
  chips('ch-ch','data-ch',function(v){ch=v});
  chips('ch-type','data-type',function(v){ty=v});
  apply();
})();
</script>"""


def enhance(html):
    """يحط البحث والفلاتر والتحميل التدريجي — مرة واحدة، idempotent."""
    html = re.sub(r'<div class="ctools" id="ctools">.*?</div>\s*</div>\s*</div>', '', html, flags=re.S)
    html = re.sub(r'<style>\s*\.(?:c)?tools\{.*?</style>', '', html, flags=re.S)
    html = re.sub(r'<script>\s*\(function\(\)\{\s*var grid=document\.getElementById\(.grid.\);.*?</script>', '', html, flags=re.S)
    if '<style>' in html:
        html = html.replace('</head>', TOOLS_CSS + '</head>', 1)
    if '<main' in html:
        html = html.replace('<main', TOOLS_HTML + '\n<main', 1)
    if '</body>' in html:
        html = html.replace('</body>', TOOLS_JS + '\n</body>', 1)
    # تحميل تدريجي: أي صورة من غير loading=lazy تتظبط
    html = re.sub(r'<img (?![^>]*loading=)', '<img loading="lazy" decoding="async" ', html)
    return html


cards2 = re.findall(r'<article class="card".*?</article>', html2, re.S)
n_cards = len(cards2)
n_comp = sum(1 for c in cards2 if 'comp-' in c)
n_short = sum(1 for c in cards2 if re.search(r'/short-(hikayat|kz)-ep', c))
n_eps = n_cards - n_comp - n_short
new_count = f'<p class="count">{ar(n_eps)} حلقة + {ar(n_comp)} مجمعات + {ar(n_short)} شورتس</p>'
html2, k = re.subn(r'<p class="count">[^<]*</p>', new_count, html2, count=1)
if k != 1:
    sys.exit('FAIL no page counter found')
html2 = enhance(html2)
PAGE.write_text(html2, encoding='utf-8')
print('cards', len(cards), '->', n_cards, '| added hikayat', len(new_h), '| added kz', len(new_k), '| added shorts', len(new_s), '| counter', n_eps, '+', n_comp, '+', n_short)
