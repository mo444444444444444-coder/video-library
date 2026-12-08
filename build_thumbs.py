import os, re, shutil, subprocess
SRC='/downloads/thumbs/1280x720'; SRV='/downloads/thumbs/1080x1920'; D='/tmp/vl/thumbs/img'
os.makedirs(D, exist_ok=True)
def titles(ser):
    s=open('/tmp/vl/%s/index.html'%ser,encoding='utf-8').read()
    out={}
    for c in re.findall(r'<h2>(.*?)</h2>',s,re.S):
        t=re.sub(r'<[^>]+>',' ',c); t=re.sub(r'\s+',' ',t).strip()
        m=re.match(r'(\d+)\s+(.*)',t)
        if m: out[int(m.group(1))]=m.group(2)
    return out
T1=titles('nasiha'); T2=titles('maalouma')
HOOK1={1:'الرخيص<br>بيغلّى',2:'فلوسك<br>هتتضاعف إمتى؟',3:'راتبك بيخلص<br>قبل آخر الشهر؟',4:'استنى يوم واحد<br>قبل ما تضغط',5:'أصعب كلمة<br>في العلاقات',6:'قاعدة<br>الدقيقتين',7:'قبل ما تنصح<br>اسأل سؤال',8:'ليه اعتذارك<br>مش مقبول؟',9:'ارفض<br>بلطف',10:'غضبان؟<br>متبعتش'}
HOOK2={1:'قناة واحدة<br>بـ ١٠ مليار دولار',2:'مصر كلها<br>على شريط',3:'السد اللي<br>حبس النيل',4:'مضيق واحد<br>يتحكم في النفط',5:'أكبر صحراء<br>في العالم... تلج!',6:'دلتا النيل<br>مروحة خضرا',7:'أين تنتهي أوروبا<br>وتبدأ أفريقيا؟',8:'بحر اختفى<br>في ٦٠ سنة',9:'أخفض مكان<br>على الأرض',10:'عين في قلب<br>الصحرا'}
def ar(n): return str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
cards=[]
for ser,pre,ttl,label in [('nasiha','n',T1,'نصيحة'),('maalouma','m',T2,'معلومة')]:
    for i in range(1,51):
        base='%s%02d'%(pre,i)
        src='%s/%s.png'%(SRC,base); assert os.path.exists(src),src
        shutil.copy2(src,'%s/%s.png'%(D,base))
        vsrc='%s/%s.png'%(SRV,base); assert os.path.exists(vsrc),vsrc
        shutil.copy2(vsrc,'%s/%s_v.png'%(D,base))
        subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf','scale=640:-1','-q:v','4','%s/thumb_%s.jpg'%(D,base)],check=True)
        full = T1[i] if pre=='n' else T2[i]
        cards.append('''<article class="card" data-cat="%s">
<div class="top"><span class="badge %s">%s</span><span class="ep">الحلقة %s</span></div>
<h2>%s</h2>
<a href="img/%s.png" target="_blank" rel="noopener"><img src="img/thumb_%s.jpg" alt="غلاف %s الحلقة %s" loading="lazy" width="640" height="360"></a>
<div class="btns"><a class="dl" href="img/%s.png" download="%s_ep%s_1280x720.png">تحميل <span dir="ltr">1280×720</span></a><a class="dl2" href="img/%s_v.png?v=3" download="%s_ep%s_1080x1920.png">تحميل <span dir="ltr">1080×1920</span></a></div>
</article>'''%(ser,'n' if pre=='n' else 'm',label,ar(i),full,base,base,label,ar(i),base,label,i,base,label,i))
css='''*{box-sizing:border-box}
body{margin:0;background:#0b1020;color:#eef2f8;font-family:"Cairo","Segoe UI",Tahoma,sans-serif}
.back{margin:16px 18px 0}.back a{color:#8fb6ff;text-decoration:none;font-weight:700}
header{padding:14px 18px 6px;text-align:center}
header h1{margin:0 0 8px;font-size:30px;color:#ffd166}
header p{margin:0;color:#9fb0c8;font-size:15px;line-height:1.7}
.chips{display:flex;gap:10px;justify-content:center;flex-wrap:wrap;padding:14px 12px 6px}
.chips button{font-family:inherit;font-size:15px;font-weight:800;padding:10px 20px;border-radius:999px;background:#16203a;color:#cfe0ff;border:1px solid #2a3556;cursor:pointer}
.chips button.on{background:#ffd166;color:#1b1b1b;border-color:#ffd166}
main{max-width:1200px;margin:0 auto;padding:14px;display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:18px}
.card{background:#131c33;border:1px solid #1f2b47;border-radius:18px;padding:14px;display:flex;flex-direction:column;gap:10px}
.card.hide{display:none}
.top{display:flex;justify-content:space-between;align-items:center}
.badge{font-size:13px;font-weight:800;padding:5px 14px;border-radius:999px}
.badge.n{background:#ffc400;color:#1c1812}.badge.m{background:#19c3b1;color:#06231f}
.ep{font-size:14px;font-weight:800;color:#9fb0c8}
.card h2{margin:0;font-size:17px;line-height:1.5;font-weight:800;color:#ffffff}
.card img{width:100%;height:auto;border-radius:12px;display:block;border:1px solid #223050}
.ttl{margin:0;font-size:13px;color:#93a4bd;line-height:1.6}
.btns{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.dl{display:block;text-align:center;padding:12px 6px;border-radius:12px;background:#ffd166;color:#1b1b1b;font-weight:800;text-decoration:none;font-size:14px}
.dl2{display:block;text-align:center;padding:12px 6px;border-radius:12px;background:transparent;border:2px solid #ffd166;color:#ffd166;font-weight:800;text-decoration:none;font-size:14px}
footer{text-align:center;color:#7d8ca6;font-size:13px;padding:26px 18px 40px;line-height:1.8}
@media(max-width:420px){header h1{font-size:24px}main{padding:10px;gap:14px}}'''
html='''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>أغلفة الحلقات — مكتبة الفيديو</title>
<meta name="description" content="أغلفة حلقات سلسلتي نصيحة على الماشي ومعلومة على الماشي، كل غلاف بلغة بصرية خاصة بموضوع حلقته.">
<style>%s</style></head><body>
<p class="back"><a href="../">&rarr; المكتبة</a></p>
<header><h1>أغلفة الحلقات</h1><p>١٠٠ غلاف: أول ٥٠ حلقة من «نصيحة على الماشي» وأول ٥٠ من «معلومة على الماشي».<br>كل غلاف مرسوم بلغة بصرية خاصة بموضوع حلقته، ورقم الحلقة مقروء حتى على ٣٦٠px.<br>كل غلاف بمقاسين: <span dir="ltr">1280×720</span> للثمبنيل و<span dir="ltr">1080×1920</span> للشورتس.</p></header>
<nav class="chips" id="chips"><button class="on" data-f="all">الكل</button><button data-f="nasiha">نصيحة</button><button data-f="maalouma">معلومة</button></nav>
<main id="grid">%s</main>
<footer>المقاسان: <span dir="ltr">1280×720</span> و<span dir="ltr">1080×1920</span> لكل غلاف.<br>الأرقام والخطوط عربية، والصور مرسومة بالكود مش مولّدة.</footer>
<script>
var c=document.getElementById('chips');
c.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
var bs=c.querySelectorAll('button');for(var i=0;i<bs.length;i++)bs[i].classList.toggle('on',bs[i]===b);
var f=b.getAttribute('data-f'),cards=document.querySelectorAll('.card');
for(var j=0;j<cards.length;j++)cards[j].classList.toggle('hide',f!=='all'&&cards[j].getAttribute('data-cat')!==f);});
</script></body></html>'''%(css,'\n'.join(cards))
open('/tmp/vl/thumbs/index.html','w',encoding='utf-8').write(html)
print('cards',len(cards))
