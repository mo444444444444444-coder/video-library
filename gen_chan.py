import re
CH={'nasiha':'نصيحة على الماشي','maalouma':'معلومة على الماشي','religious':'السلسلة الدينية','cartoon':'قناة الكرتون زمان'}
for k,name in CH.items():
    p=f'/downloads/vlib/{k}/index.html'
    h=open(p,encoding='utf-8').read()
    span=f'<span class="chan" data-ch="{k}">{name}</span>'
    n=0
    def sub(m):
        global n
        n+=1
        return m.group(0)+span
    h2=re.sub(r'<article class="ch-card">|<article class="ep">|<section class="ep"[^>]*>',lambda m: sub(m) if not h[m.end():m.end()+20].startswith('<span class="chan"') else m.group(0),h)
    if 'chan.css' not in h2:
        h2=h2.replace('</head>','<link rel="stylesheet" href="../chan.css"><script src="../channels.js" defer></script></head>',1)
    open(p,'w',encoding='utf-8').write(h2)
    print(k,'cards labeled',n,'total chan',h2.count('class="chan"'))
