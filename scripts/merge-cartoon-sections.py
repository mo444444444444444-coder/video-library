#!/usr/bin/env python3
"""دمج صفوف library/sections (الكرتون) في library/manifest.json — إضافة بس.

- صف واحد لكل slug: id = cartoon/<slug>. لو موجود، بيتخطى.
- صفوف المراجعات (-rN / -vN) بتتخطى لو حلقتها الأساسية موجودة أو داخلة في نفس الدفعة
  (قاعدة الطي: الحلقة ليها كارت واحد، والمراجعة بتفضل في المانيفست لو اتضافت قبل كده).
- مفيش صف بيتشال، ومفيش صف موجود بيتعدل.
"""
import json, re, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAN = ROOT / 'library/manifest.json'
SEC = ROOT / 'library/sections'
REV = re.compile(r'-(r|v)\d+$')
FILES = ['cartoon-a.json', 'cartoon-b.json', 'cartoon-shorts.json']

man = json.loads(MAN.read_text(encoding='utf-8'))
have = {i['id'] for i in man['items']}
today = datetime.date.today().isoformat()
added, skipped_rev, skipped_dupe, skipped_nourl = [], [], [], []

for f in FILES:
    p = SEC / f
    if not p.exists():
        continue
    d = json.loads(p.read_text(encoding='utf-8'))
    section = d.get('series') or d.get('section')
    for it in d.get('items', []):
        slug = it.get('slug')
        if not slug:
            continue
        cid = 'cartoon/' + slug
        if cid in have:
            skipped_dupe.append(cid)
            continue
        url = it.get('url')
        if not url:
            skipped_nourl.append(cid)
            continue
        if REV.search(slug):
            base = 'cartoon/' + REV.sub('', slug)
            if base in have or base in {a['id'] for a in added}:
                skipped_rev.append(cid)
                continue
        row = {
            'id': cid,
            'section': section,
            'kind': 'كرتون',
            'title': it.get('title') or slug,
            'url': url,
            'poster': it.get('poster'),
            'mb': round((it.get('size_bytes') or 0) / 1048576, 2),
            'at': it.get('at') or today,
            'tag': it.get('tag') or 'cartoon',
        }
        if it.get('duration_s') is not None:
            row['duration_s'] = float(it['duration_s'])
        added.append(row)
        have.add(cid)

if added:
    man['items'].extend(added)
    man['count'] = len(man['items'])
    MAN.write_text(json.dumps(man, ensure_ascii=False), encoding='utf-8')
print('added', len(added), '| dup', len(skipped_dupe), '| revision', len(skipped_rev), '| no-url', skipped_nourl)
print('manifest rows', len(man['items']), 'count', man['count'])

