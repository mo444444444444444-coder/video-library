#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate surah preview pages from library manifest rows (tag: noor-shorts).

Usage (from the repo root or anywhere):
    python3 tools/mksurah_page.py                # every surah that has noor-shorts rows
    python3 tools/mksurah_page.py 45 46          # only these surah numbers
    python3 tools/mksurah_page.py --index        # also rebuild religious/surahs.html

Writes religious/<slug>.html for each surah and leaves every other file alone.
Rows are read from library/manifest.json (tag == noor-shorts) and ordered by the
episode label inside the title, i.e. ayah order.
"""
import json, os, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REL = ROOT / 'religious'
MAN = ROOT / 'library' / 'manifest.json'
TPL = REL / '_page_tpl.html'
QURAN = Path(os.environ.get('QURAN_JSON', '/downloads/engine/bank/quran.json'))

AR = '٠١٢٣٤٥٦٧٨٩'
SLUG = {1:'fatiha',2:'baqara',3:'imran',4:'nisa',5:'maida',6:'anam',7:'araf',8:'anfal',9:'tawba',
        10:'yunus',11:'hud',12:'yusuf',13:'raad',14:'ibrahim',15:'hijr',16:'nahl',17:'isra',18:'kahf',
        19:'maryam',20:'taha',21:'anbiya',22:'hajj',23:'muminun',24:'nur',25:'furqan',26:'shuara',
        27:'naml',28:'qasas',29:'ankabut',30:'rum',31:'luqman',32:'sajdah',33:'ahzab',34:'saba',
        35:'fatir',36:'yasin',37:'saffat',38:'sad',39:'zumar',40:'ghafir',41:'fussilat',42:'shura',
        43:'zukhruf',44:'dukhan',45:'jathiya',46:'ahqaf',47:'muhammad',48:'fath',49:'hujurat',50:'qaf',
        51:'dhariat',52:'tur',53:'najm',54:'qamar',55:'rahman',56:'waqia',57:'hadid',58:'mujadila',
        59:'hashr',60:'mumtahana',61:'saff',62:'jumua',63:'munafiqun',64:'taghabun',65:'talaq',
        66:'tahrim',67:'mulk',68:'qalam',69:'haqqa',70:'maarij',71:'nuh',72:'jinn',73:'muzzammil',
        74:'muddaththir',75:'qiyama',76:'insan',77:'mursalat',78:'naba',79:'naziat',80:'abasa',
        81:'takwir',82:'infitar',83:'mutaffifin',84:'inshiqaq',85:'buruj',86:'tariq',87:'ala',
        88:'ghashiya',89:'fajr',90:'balad',91:'shams',92:'layl',93:'duha',94:'sharh',95:'tin',
        96:'alaq',97:'qadr',98:'bayyina',99:'zalzala',100:'adiyat',101:'qaria',102:'takathur',
        103:'asr',104:'humaza',105:'fil',106:'quraysh',107:'maun',108:'kawthar',109:'kafirun',
        110:'nasr',111:'masad',112:'ikhlas',113:'falaq',114:'nas'}


NAMES = Path(__file__).resolve().parent / 'surah_names.json'


def surah_names():
    """name -> number, from the bundled surah_names.json (quran.json is only a fallback)."""
    if NAMES.exists():
        return {k: int(v) for k, v in json.load(open(NAMES, encoding='utf-8')).items()}
    names = {}
    if QURAN.exists():
        for s in json.load(open(QURAN))['surahs']:
            nm = re.sub('^سُورَةُ\\s*', '', s['name'])
            nm = re.sub('[\\u064B-\\u0655\\u0670\\u06D6-\\u06ED]', '', nm).replace('ٱ', 'ا').strip()
            names[nm] = int(s['n'])
        return names
    raise SystemExit('quran.json not found: set QURAN_JSON=/path/to/quran.json')


def label_num(t):
    s = ''.join(str(AR.index(c)) if c in AR else c for c in t)
    d = re.sub(r'\D', '', s)
    return int(d) if d else 0


def build_page(n, name, rows):
    cards = []
    for r in rows:
        cards.append("""
<section class="row">
  <h2>%s</h2>
  <div class="pair">
    <figure><figcaption>الجديد — تلاوة + كارت</figcaption>
      <video controls preload="none" poster="%s" src="%s"></video></figure>
  </div>
</section>""" % (r['title'], r['poster'], r['url']))
    html = (TPL.read_text(encoding='utf-8').replace('NAME', name).replace('COUNT', str(len(rows)))
            .replace('NOTE', '').replace('CARDS', ''.join(cards)))
    sub = ('%d حلقة منشورة في المكتبة — تلاوة حقيقية وكارت فيه الآيات والمعنى من التفسير الميسر '
           'وسطر فايدة.' % len(rows))
    html = re.sub(r'<p>.*?</p>', '<p>' + sub + '</p>', html, count=1, flags=re.S)
    out = REL / ('%s.html' % SLUG[n])
    out.write_text(html, encoding='utf-8')
    return out


def rebuild_index():
    names = surah_names()
    pages = {}
    for fn in sorted(os.listdir(REL)):
        if not fn.endswith('.html') or fn.startswith('_'):
            continue
        t = (REL / fn).read_text(encoding='utf-8')[:4000]
        m = re.search(r'<title>[^<]*سورة\s+([^<—\-]+)', t)
        if m:
            nm = m.group(1).strip()
            for n, cand in names.items():
                if nm == cand and n not in pages:
                    pages[n] = fn
                    break
    for n, sl in SLUG.items():
        if n not in pages and (REL / ('%s.html' % sl)).exists():
            pages[n] = sl + '.html'
    rows = []
    for n in range(1, 115):
        nm = names.get(n) or ''
        if n in pages:
            rows.append('<a class="s on" href="%s"><span class="num">%s</span><span class="nm">%s</span></a>'
                        % (pages[n], ''.join(AR[int(c)] for c in str(n)), nm))
        else:
            rows.append('<div class="s off"><span class="num">%s</span><span class="nm">%s</span></div>'
                        % (''.join(AR[int(c)] for c in str(n)), nm))
    out = (REL / '_index_tpl.html').read_text(encoding='utf-8')
    out = out.replace('COUNT', str(len(pages))).replace('ROWS', '\n'.join(rows))
    (REL / 'surahs.html').write_text(out, encoding='utf-8')
    return len(pages)


def main(argv):
    do_index = '--index' in argv
    want = [int(a) for a in argv if a.isdigit()]
    names = surah_names()
    items = [r for r in json.load(open(MAN))['items'] if r.get('tag') == 'noor-shorts']
    by_s = {}
    for r in items:
        t = r.get('title') or ''
        m = re.match(r'الحلقة\s*([٠-٩0-9]+)\s*·\s*سورة\s*([^:]+):', t)
        if not m:
            continue
        n = names.get(m.group(2).strip())
        if n is None:
            continue
        by_s.setdefault(n, []).append({'a0': label_num(m.group(1)), 'title': t,
                                       'url': r['url'], 'poster': r.get('poster') or ''})
    made = []
    for n in sorted(by_s):
        if want and n not in want:
            continue
        rows = sorted(by_s[n], key=lambda r: r['a0'])
        nm = [k for k, v in names.items() if v == n][0]
        out = build_page(n, nm, rows)
        made.append((n, out.name, len(rows)))
        print('wrote', out.name, len(rows), 'rows')
    missing = [n for n in want if n not in by_s]
    if missing:
        print('NO noor-shorts ROWS for', missing)
    if do_index:
        print('index surahs:', rebuild_index())
    print('pages', len(made), 'episodes', sum(x[2] for x in made))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
