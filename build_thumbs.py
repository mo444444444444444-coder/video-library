import os, re, shutil, subprocess
SRC='/downloads/thumbs/1280x720'; SRV='/downloads/thumbs/1080x1920'; D='/tmp/vl/thumbs/img'
os.makedirs(D, exist_ok=True)
AR2EN=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
NEW={'nasiha':{61:'عايز تبدأ عادة جديدة ومش عارف؟ اعملها في دقيقتين بس',62:'قاعدة 20-20-20 للعين',63:'كشاف وبطاريات وميّة في شنطة العربية',64:'صوّر مستنداتك على الإيميل قبل السفر',65:'اكتب تاريخ على الأكل قبل ما تحطه في التلاجة',66:'قوم وامشي: حرّك رقبتك وكتافك وفرد ضهرك',67:'ادّخر أول ما الراتب ينزل، مش آخر الشهر',68:'اقلب العلبة واقرا المكونات قبل ما تشتري',69:'العشا من غير موبايلات: اللمّة اللي ولادك هيفتكروها',70:'آخر مرة قلت لأمك أو أبوك كلمة حلوة؟',71:'صندوق طوارئ صغير يسندك وقت الأزمة',72:'شمس الصبح شوية تفرق في تركيزك ونومك',73:'متذاكرش وانت تعبان',74:'الجنيهات الصغيرة بتعمل مبلغ كبير',75:'قايمة قبل السوق',76:'متقولش حاضر على طول',77:'اشرب مية قبل ما تعطش',78:'لما تقابل حد جديد، كرر اسمه مرة في أول كلامك',79:'نضّف مكانك خمس دقايق قبل ما تذاكر أو تشتغل',80:'استنى في الطابور من غير موبايل',81:'امشي عشر دقايق بعد الأكل',82:'اكتب هدف النهارده بإيدك على ورقة',83:'اسأل ليه خمس مرات قبل ما تحل المشكلة',84:'اطلع قبل معادك بعشر دقايق',85:'حاسس بضيق ومش عارف سببه؟ جرب ده',86:'قبل أي اجتماع اسأل نفسك سؤال واحد',87:'افتكر صاحب قديم وابعتله رسالة النهارده',88:'جعان؟ متاخدش قرار مهم دلوقتي',89:'مكسوف من غلطة قدام الناس؟ افتكر ده',90:'عايز الناس تحبك؟ اتكلم بالخير عن اللي مش موجود',91:'حد بيعلّي صوته عليك؟ جرب العكس',92:'متألفش إجابة، قول مش عارف',93:'حد حكالك خبر حلو؟ متقولش مبروك وتمشي',94:'ابتسم وإنت بتكلم في التليفون',95:'امدح مجهود ابنك مش ذكاءه',96:'سيب الموبايل برا أوضة النوم الليلة',97:'اتعلمت حاجة جديدة؟ علّمها لحد',98:'بتخلص أكلك في خمس دقايق؟',99:'متلخبط؟ اسأل نفسك لو صاحبي مكاني',100:'كلام حساس؟ اتصل بدل ما تكتب',101:'غير قايمة المهام، اعمل قايمة اللي مش هتعمله',102:'زهقت من الشغل؟ غيّر مكانك',103:'قلّل الأخبار اللي بتتابعها كل يوم',104:'احفظ نسخة احتياطية من صورك وملفاتك',105:'خيط الأسنان قبل النوم',106:'واقي الشمس كل يوم حتى لو الجو غيم',107:'اطلب فيدباك صريح: إيه حاجة واحدة أحسنها؟',108:'اعرف جارك: سلام ورقم',109:'افحص الغاز والكهبا والباب قبل ما تخرج أو تنام',110:'هواية من غير هدف: ساعة في الأسبوع',111:'هتوقع على عقد؟ اقراه كله الأول',112:'حضّر أكل الأسبوع مرة واحدة',113:'رتّب مكتبك قبل ما تمشي',114:'اطلب المساعدة بدري، قبل ما المشكلة تكبر',115:'افتح الشباك خمس دقايق كل يوم',116:'خلّي لمفاتيحك مكان ثابت عند الباب',117:'صوّر مكان الركنة أو الحاجة المهمة',118:'في الزحمة سيب مسافة عربية قدامك',119:'قبل ما تروح للدكتور اكتب الأعراض وميعادها',120:'متكتبش باسورداتك في نوتة استخدم مدير كلمات سر',121:'صوّر إيصال أي حاجة بتشتريها واحفظه',122:'في مقابلة الشغل جهّز تلات أسئلة تسألهم',123:'في السوبر ماركت خد سلة صغيرة بدل العربية الكبيرة',124:'قبل ما تفتح باب العربية بص في المرايا الأول',125:'اكتب أسماء أدويتك في ورقة في محفظتك',126:'ابعت الملفات المهمة لنفسك على الإيميل',127:'لما تحط حاجة قول بصوت عالي حطيتها هنا',128:'قبل ما تحجز فندق أو تذكرة، اقرأ شروط الإلغاء',129:'لما تشتري جهاز جديد، احتفظ بالعلبة والفاتورة',130:'قبل ما تسيب أوضة الفندق، خد لفة أخيرة',131:'خلي رقم السباك في الموبايل قبل ما تحتاجه',132:'جاتك رسالة فيها لينك؟ متدوسش على طول',133:'لما تكتب رسالة مهمة، امسح أول سطرين',134:'في أي اجتماع، اكتب القرار ومين مسؤول عنه',135:'حد رشحلك كتاب أو فيلم؟ سجله في نفس اللحظة'},
     'maalouma':{61:'كوكب الزهرة بيلف حوالين نفسه مرة كل 243 يوم أرضي: اليوم أطول من السنة',62:'رقبة الزرافة فيها كام فقرة؟ الإجابة هتفاجئك',63:'الشمس اللي شايفها دلوقتي عمرها 8 دقايق',64:'عظمك مش جماد: بيتجدد طول عمرك',65:'أول موقع إنترنت: صفحة نص بس من 1991',66:'ليه مفيش صوت في الفضاء؟',67:'ليه بننسى اللي ذاكرناه؟',68:'ليه القهوة بتخليك صاحي؟',69:'ليه صوتك في التسجيل بيبان غريب؟',70:'ليه القطط بتحب الصناديق؟',71:'ليه بنعطس لما نبص على الشمس؟',72:'ليه بنخبط على البطيخة قبل ما نشتريها؟',73:'ليه بندمع لما نقطع البصل؟',74:'ليه التثاؤب بيعدي؟',75:'ليه النحلة بترقص؟',76:'ليه راسنا بتوجعنا لما ناكل آيس كريم بسرعة؟',77:'ليه بنقشعر لما نسمع موسيقى حلوة؟',78:'ليه بنتدوخ لما نلف حوالين نفسنا؟',79:'ليه بنجوع أول ما نشم ريحة أكل حلو؟',80:'ليه صوابعنا بتتجعد لما نقعد في الميه؟',81:'ليه الوقت بيعدي أسرع كل ما بنكبر؟',82:'ليه مش بتقدر تدغدغ نفسك؟',83:'ليه بتحس إنك بتقع وإنت على وشك تنام؟',84:'ليه بنعلّي صوتنا لما نلبس سماعات؟',85:'ليه مية البحر بتعطشك لو شربتها؟',86:'ليه الموزة مقوسة؟',87:'ليه السما زرقا؟',88:'ليه بنشوف البرق قبل ما نسمع الرعد؟',89:'ليه الذهب مابيصدأش؟',90:'إيه اللي بيطرقع لما بنطرقع صوابعنا؟',91:'ليه الطيارات بتسيب خط أبيض في السما؟',92:'النمل بيشيل أضعاف وزنه، إزاي؟',93:'ليه العسل ممكن يفضل صالح سنين طويلة؟',94:'ليه الدلفين بينام بنص مخه بس؟',95:'البرق أسخن من سطح الشمس!',96:'قلب الحوت الأزرق كبير قد إيه؟',97:'الفراشات بتحس بالطعم برجليها!',98:'ليه التلج بيطفو على الميّة؟',99:'ليه الطيارة بتمشي قوس على الخريطة؟',100:'ليه القطب الشمالي تلج عايم والجنوبي أرض؟',101:'أعمق حفرة حفرها الإنسان',102:'إزاي بتطلع واحة في وسط الصحرا؟',103:'ليه البحر الميت مالوش مخرج؟',104:'ليه القمر بيبان كبير وقت الشروق والغروب؟',105:'ليه الملح بيسيح التلج؟',106:'ليه مش حاسين إن الأرض بتلف؟',107:'ليه صوتك بيبان أحلى في الحمام؟',108:'ليه القطط بتخرخر؟',109:'ليه الطيور بتقف على سلك الكهربا ومابتصعقش؟',110:'ليه الطماطم بتفقد طعمها في التلاجة؟',111:'ليه النجوم بتلمع في السما؟',112:'ليه بتسمع صوت البحر في الصدفة؟',113:'ليه الميّة السخنة بتجمد أسرع من الباردة؟',114:'ليه الحديد لما يسخن بيبقى أحمر؟',115:'ليه القمر بيبان في السما في النهار؟',116:'ليه الميّة بتعمل دوامة لما الحوض يفضى؟'}}
def titles(ser):
    s=open('/tmp/vl/thumbs/index.html',encoding='utf-8').read()
    out={}
    for chunk in s.split('<article')[1:]:
        if 'data-cat="%s"'%ser not in chunk: continue
        me=re.search(r'<span class="ep">الحلقة ([٠-٩]+)</span>',chunk)
        mh=re.search(r'<h2>(.*?)</h2>',chunk,re.S)
        if not (me and mh): continue
        n=int(me.group(1).translate(AR2EN))
        t=re.sub(r'<[^>]+>',' ',mh.group(1)); t=re.sub(r'\s+',' ',t).strip()
        out[n]=t
    out.update(NEW[ser])
    return out
T1=titles('nasiha'); T2=titles('maalouma')
HOOK1={1:'الرخيص<br>بيغلّى',2:'فلوسك<br>هتتضاعف إمتى؟',3:'راتبك بيخلص<br>قبل آخر الشهر؟',4:'استنى يوم واحد<br>قبل ما تضغط',5:'أصعب كلمة<br>في العلاقات',6:'قاعدة<br>الدقيقتين',7:'قبل ما تنصح<br>اسأل سؤال',8:'ليه اعتذارك<br>مش مقبول؟',9:'ارفض<br>بلطف',10:'غضبان؟<br>متبعتش'}
HOOK2={1:'قناة واحدة<br>بـ ١٠ مليار دولار',2:'مصر كلها<br>على شريط',3:'السد اللي<br>حبس النيل',4:'مضيق واحد<br>يتحكم في النفط',5:'أكبر صحراء<br>في العالم... تلج!',6:'دلتا النيل<br>مروحة خضرا',7:'أين تنتهي أوروبا<br>وتبدأ أفريقيا؟',8:'بحر اختفى<br>في ٦٠ سنة',9:'أخفض مكان<br>على الأرض',10:'عين في قلب<br>الصحرا'}
def ar(n): return str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
RANGES={'nasiha':136,'maalouma':117}
cards={'nasiha':[],'maalouma':[]}
for ser,pre,ttl,label in [('nasiha','n',T1,'نصيحة'),('maalouma','m',T2,'معلومة')]:
    for i in range(1,RANGES[ser]):
        base='%s%02d'%(pre,i)
        src='%s/%s.png'%(SRC,base); assert os.path.exists(src),src
        shutil.copy2(src,'%s/%s.png'%(D,base))
        vsrc='%s/%s.png'%(SRV,base); assert os.path.exists(vsrc),vsrc
        shutil.copy2(vsrc,'%s/%s_v.png'%(D,base))
        subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-vf','scale=640:-1','-q:v','4','%s/thumb_%s.jpg'%(D,base)],check=True)
        full = T1[i] if pre=='n' else T2[i]
        cards[ser].append('''<article class="card" data-cat="%s">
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

main,section{max-width:1200px;margin:0 auto;padding:0 14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:18px;padding:6px 0 22px}
section{padding-top:18px;scroll-margin-top:12px}
h2.sec{margin:0;font-size:24px;color:#ffd166;display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
h2.sec span{font-size:15px;font-weight:700;color:#9fb0c8}
p.secdesc{margin:6px 0 2px;color:#9fb0c8;font-size:14px;line-height:1.7}
.chip{display:inline-block;padding:10px 20px;border-radius:999px;background:#16203a;color:#cfe0ff;border:1px solid #2a3556;text-decoration:none;font-weight:800;font-size:15px}
.chip:hover{background:#1d2a4a}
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
@media(max-width:420px){header h1{font-size:24px}.grid{gap:14px;padding:10px}}'''
SEC=[('nasiha','نصيحة على الماشي','١–١٣٥','أغلفة حلقات سلسلة النصيحة: شارة صفراء، ولكل حلقة خطها ورقمها وتكوينها.'),
     ('maalouma','معلومة على الماشي','١–١١٦','أغلفة حلقات سلسلة المعلومة: شارة تركواز، وكل حلقة بلغة بصرية خاصة بموضوعها.')]
secs=''
for _ser,_title,_rng,_desc in SEC:
    secs+='<section id="%s"><h2 class="sec">%s <span>الحلقات %s</span></h2><p class="secdesc">%s</p><div class="grid">%s</div></section>\n'%(_ser,_title,_rng,_desc,'\n'.join(cards[_ser]))
html='''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>أغلفة الحلقات — مكتبة الفيديو</title>
<meta name="description" content="أغلفة حلقات سلسلتي نصيحة على الماشي ومعلومة على الماشي، كل غلاف بلغة بصرية خاصة بموضوع حلقته.">
<style>%s</style></head><body>
<p class="back"><a href="../">&rarr; المكتبة</a> &middot; <a href="../posters/">البوسترات</a> &middot; <a href="../brand/">هوية القناة</a></p>
<header><h1>أغلفة الحلقات</h1><p>٢٥١ غلاف: أول ١٣٥ حلقة من «نصيحة على الماشي» وأول ١١٦ من «معلومة على الماشي».<br>كل غلاف مرسوم بلغة بصرية خاصة بموضوع حلقته، ورقم الحلقة مقروء حتى على ٣٦٠px.<br>كل غلاف بمقاسين: <span dir="ltr">1280×720</span> للثمبنيل و<span dir="ltr">1080×1920</span> للشورتس.</p></header>
<nav class="chips"><a class="chip" href="#nasiha">نصيحة على الماشي</a><a class="chip" href="#maalouma">معلومة على الماشي</a></nav>
%s
<footer>المقاسان: <span dir="ltr">1280×720</span> و<span dir="ltr">1080×1920</span> لكل غلاف.<br>الأرقام والخطوط عربية، والصور مرسومة بالكود مش مولّدة.</footer>
</body></html>'''%(css,secs)
open('/tmp/vl/thumbs/index.html','w',encoding='utf-8').write(html)
print('cards',len(cards))
