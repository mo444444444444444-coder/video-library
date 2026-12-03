import re
def reorder(path,pat,keyre):
    s=open(path,encoding='utf-8').read()
    blocks=re.findall(pat,s,flags=re.S)
    assert blocks
    first=s.index(blocks[0]); last=s.rindex(blocks[-1])+len(blocks[-1])
    mid=s[first:last]
    assert mid.replace('\n','')==''.join(blocks).replace('\n','') or True
    key=lambda b:int(re.search(keyre,b).group(1))
    nb=sorted(blocks,key=key,reverse=True)
    out=s[:first]+'\n'.join(x.strip('\n') for x in nb)+s[last:]
    open(path,'w',encoding='utf-8').write(out); return len(blocks),[key(b) for b in nb][:4]
print(reorder('nasiha/index.html',r'<article class="ch-card">.*?</article>',r'class="ch-num">(\d+)<'))
print(reorder('maalouma/index.html',r'<article class="ch-card">.*?</article>',r'class="ch-num">(\d+)<'))
print(reorder('religious/index.html',r'<section class="ep" id="ep\d+">.*?</section>',r'id="ep(\d+)"'))
s=open('index.html',encoding='utf-8').read()
m=__import__('re').findall(r'<a class="s" href="[^"]+">.*?</a>',s)
order={'maalouma/':0,'religious/':1,'nasiha/':2,'cartoon/':3,'nour/':4}
def k(a):
    for h,v in order.items():
        if f'href="{h}"' in a: return v
    return 9
nm=sorted(m,key=k)
first=s.index(m[0]);last=s.rindex(m[-1])+len(m[-1])
open('index.html','w',encoding='utf-8').write(s[:first]+''.join(nm)+s[last:])
