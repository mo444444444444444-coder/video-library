import json,os,subprocess
os.chdir('/downloads/vlib/cartoon')
M=json.load(open('../cartoon_manifest.json',encoding='utf-8'))
def info(f):
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    h=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=height','-of','csv=p=0',f]).split()[0])
    return f"{int(d//60)}:{int(d%60):02d}",os.path.getsize(f)/1048576,h
def card(pref,i,title,remote=None):
    f=f"{pref}-ep{i:02d}"
    base=f
    if remote:
        f=("/downloads/vlib3/cartoon/" if "video-library-3" in remote else "/downloads/vlib2/cartoon/")+f; base=remote+base
    if not os.path.exists(f+".mp4"): return ""
    if not os.path.exists(f+".jpg"): subprocess.run(['ffmpeg','-v','error','-y','-ss','3','-i',f+'.mp4','-frames:v','1','-vf','scale=480:-2','-q:v','5',f+'.jpg'])
    d,mb,h=info(f+".mp4")
    return f'''<article class="ep"><h3><span class="n">{i}</span>{title}</h3>
<video controls playsinline preload="none" poster="{base}.jpg"><source src="{base}.mp4" type="video/mp4"></video>
<a class="dl" href="{base}.mp4" download>تحميل الحلقة ({d} · {mb:.0f} ميجا · {h}p)</a></article>'''
jump="";body=""
for s in M['series']:
    n=0;cards=[]
    i=1
    while True:
        t=(s['eps'][i-1] if i<=len(s['eps']) and '%d' not in s['eps'][0] else (s['eps'][0]%i if '%d' in s['eps'][0] else None))
        t=s.get('titles',{}).get(str(i),t) if t else t
        c=card(s['pref'],i,t,s.get('remote',{}).get(str(i))) if t else ""
        if not c: break
        cards.append(c);i+=1
    jump+=f'<a href="#{s["id"]}">{s["title"].replace("سلسلة ","")}</a>'
    body+=f'<h2 id="{s["id"]}">{s["title"]} ({len(cards)} حلقة)</h2>\n'+"\n".join(cards)+"\n"
old=open('index.html',encoding='utf-8').read()
head=old[:old.index('<div class="jump">')]
html=head+f'<div class="jump">{jump}</div></header>\n<main>\n{body}</main></body></html>'
open('index.html','w',encoding='utf-8').write(html)
print(html.count('<video'))
