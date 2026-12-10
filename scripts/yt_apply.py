#!/usr/bin/env python3
"""Applies youtube_links.json (public entries only) to the library pages.
Usage: python3 ytapply.py            # dry run, prints what would change
       python3 ytapply.py --commit   # writes one commit per page
"""
import json,base64,urllib.request,re,sys
TOK=open('/home/sandbox/.vault/github-token-hoksh-preview-071834/password').read().strip()
R='mo444444444444444-coder/video-library'
MAP=json.load(open(sys.argv[1] if len(sys.argv)>1 and sys.argv[1].endswith('.json') else '/tmp/youtube_links.json'))
COMMIT='--commit' in sys.argv
def api(u,d=None,m=None):
    body=json.dumps(d).encode() if d is not None else None
    r=urllib.request.Request(u,data=body,method=m or ('POST' if d is not None else 'GET'))
    r.add_header('Authorization','token '+TOK); r.add_header('Accept','application/vnd.github+json'); r.add_header('Content-Type','application/json')
    return json.load(urllib.request.urlopen(r))
ref=api(f'https://api.github.com/repos/{R}/git/ref/heads/main')
head=ref['object']['sha']; base=api(f'https://api.github.com/repos/{R}/git/commits/{head}')['tree']['sha']
entries=[]
for ch,mapping in MAP.items():
    if ch.startswith('_') or not isinstance(mapping,dict): continue
    c=api(f'https://api.github.com/repos/{R}/contents/{ch}/index.html')
    h=base64.b64decode(c['content']).decode('utf-8')
    added=0
    for key,v in mapping.items():
        if key.startswith('_') or not isinstance(v,dict) or v.get('status')!='public': continue
        target=f'/{key}.mp4' if not key.endswith('.mp4') else key
        if key.isdigit(): target=f'/ep{key}.mp4'
        if ch=='religious': target=f'/ep{key}-vertical.mp4' if key.isdigit() else f'/{key}'
        block = r'<section class="ep".*?</section>' if ch=='religious' else r'<article class="card".*?</article>'
        for mm in re.finditer(block,h,re.S):
            b=mm.group(0)
            if target not in b or 'youtu' in b: continue
            new=b.replace('<div class="acts">',f'<div class="acts"><a class="dl" href="{v["url"]}" target="_blank" rel="noopener">يوتيوب</a>',1)
            h=h[:mm.start()]+new+h[mm.end():]; added+=1
            break
    print(ch,'added',added)
    if added and COMMIT:
        bl=api(f'https://api.github.com/repos/{R}/git/blobs',{'content':base64.b64encode(h.encode()).decode(),'encoding':'base64'})
        entries.append({'path':f'{ch}/index.html','mode':'100644','type':'blob','sha':bl['sha']})
if entries:
    tree=api(f'https://api.github.com/repos/{R}/git/trees',{'base_tree':base,'tree':entries})
    cm=api(f'https://api.github.com/repos/{R}/git/commits',{'message':'library: add YouTube buttons for public videos','tree':tree['sha'],'parents':[head]})
    api(f'https://api.github.com/repos/{R}/git/refs/heads/main',{'sha':cm['sha'],'force':False},'PATCH')
    print('commit',cm['sha'])
