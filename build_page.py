import os, shutil, subprocess
B1='/downloads/posters_batch1'; B2='/downloads/posters_batch2'; B3='/downloads/posters_batch3'
D='/tmp/vl/posters/img'; os.makedirs(D, exist_ok=True)
sizes=[('1280x720','عريض'),('1080x1350','مربع'),('1080x1920','طولي')]
designs=[
 ('d1_mihrab',B1,'mihrab','محراب','«أَلا بِذِكْرِ اللَّهِ تَطْمَئِنُّ الْقُلُوبُ» — الرعد ٢٨','أخضر غامق وقوس ذهبي، خط نسخ'),
 ('d2_editorial',B1,'edit','افتتاحية','«خَيْرُكُمْ مَنْ تَعَلَّمَ الْقُرْآنَ وَعَلَّمَهُ» — رواه البخاري','شريط عنابي وورق كريمي، خط ElMessiri'),
 ('d3_numeral',B1,'num','رقم','١١٤ سورة في القرآن الكريم — أطولها سورة البقرة، ٢٨٦ آية','كحلي متدرج ونجمة خاتم، خط Kufi Black'),
 ('d4_portrait',B1,'port','بورتريه','«اللَّهُمَّ صَلِّ وَسَلِّمْ عَلَى نَبِيِّنَا مُحَمَّد»','فحمي وذهبي مع صورة محمد، خط ElMessiri'),
 ('d5_nastaliq',B1,'mushaf','مخطوطة','«ٱقْرَأْ بِٱسْمِ رَبِّكَ ٱلَّذِى خَلَقَ» — العلق ١','صفحة مصحف بإطار ذهبي، خط Amiri بالرسم العثماني'),
 ('d6_swiss',B1,'swiss','سويسري','«الطُّهُورُ شَطْرُ الْإِيمَانِ» — رواه مسلم','تيل وأوكر، خط Lalezar'),
 ('p1_chalk',B2,'chalk','سبورة','«مَنْ سَلَكَ طَرِيقًا يَبْتَغِي فِيهِ عِلْمًا سَهَّلَ اللَّهُ لَهُ طَرِيقًا إِلَى الْجَنَّةِ» — رواه مسلم','سبورة خضراء وطباشير، خط Changa'),
 ('p2_diagonal',B2,'diag','مثلث','«وَمَنْ يَتَّقِ اللَّهَ يَجْعَلْ لَهُ مَخْرَجًا» — الطلاق ٢','مثلث بنفسجي وورق كريمي، خط نسخ'),
 ('p3_pop',B2,'pop','بوب','«إِنَّ اللَّهَ جَمِيلٌ يُحِبُّ الْجَمَالَ» — رواه مسلم','أصفر وأحمر وأسود، خط Noto Sans'),
 ('p4_sunset',B2,'sunset','غروب','«فَإِنَّ مَعَ الْعُسْرِ يُسْرًا» — الشرح ٥','غروب وظل مسجد وهلال، خط Amiri'),
 ('p5_ticket',B2,'ticket','تذكرة','«الْمُسْلِمُ مَنْ سَلِمَ الْمُسْلِمُونَ مِنْ لِسَانِهِ وَيَدِهِ» — رواه البخاري','تذكرة ورقية بخط Cairo'),
 ('p6_typo',B2,'typo','خطي','«وَقُلْ رَبِّ زِدْنِي عِلْمًا» — طه ١١٤','أسود وخط كبير، Kufi Light'),
 ('q1_tile',B3,'tile','بلاط','«وَأَقِمِ الصَّلَاةَ لِذِكْرِي» — طه ١٤','بلاط فيروزي ومدالية كريمية، خط رقعة (Aref Ruqaa)'),
 ('q2_neon',B3,'neon','نيون','«وَهُوَ مَعَكُمْ أَيْنَ مَا كُنْتُمْ» — الحديد ٤','أسود وإطار نيون، خط Reem Kufi'),
 ('q3_grid',B3,'grid','شبكة','«إِنَّ اللَّهَ لَا يُغَيِّرُ مَا بِقَوْمٍ حَتَّى يُغَيِّرُوا مَا بِأَنْفُسِهِمْ» — الرعد ١١','شبكة كوبالت على أبيض، خط Tajawal'),
 ('q4_paper',B3,'paper','ورق','«مَنْ كَانَ يُؤْمِنُ بِاللَّهِ وَالْيَوْمِ الْآخِرِ فَلْيَقُلْ خَيْرًا أَوْ لِيَصْمُتْ» — رواه البخاري ومسلم','ورق مركّب وشريط لاصق، خط نسخ'),
 ('q5_outline',B3,'outline','خط مفرّغ','«وَاللَّهُ خَيْرُ الرَّازِقِينَ» — الجمعة ١١','كريمي وخط مفرّغ وذهبي، Kufi ExtraBold'),
 ('q6_sunburst',B3,'sun','شمس','«إِنَّ اللَّهَ مَعَ الصَّابِرِينَ» — البقرة ١٥٣','أشعة خضراء وذهبية ومدالية، Noto Sans'),
]
cards=[]
for base,src,cat,title,line,desc in designs:
    for sz,_ in sizes:
        p=f'{src}/{sz}/{base}_{sz}.png'
        assert os.path.exists(p), p
        shutil.copy2(p, f'{D}/{base}_{sz}.png')
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/{base}_1280x720.png','-vf','scale=640:-1','-q:v','4',f'{D}/thumb_{base}.jpg'],check=True)
    dls=''.join('<a class="dl" href="img/%s_%s.png" download="%s_%s.png"><b dir="ltr">%s</b><span>%s</span></a>'%(base,sz,base,sz,sz.replace('x','×'),lbl) for sz,lbl in sizes)
    cards.append('''<article class="card" data-cat="%s">
<h2>%s</h2><p class="sub">%s<br><i>%s</i></p>
<a href="img/%s_1280x720.png" target="_blank" rel="noopener"><img src="img/thumb_%s.jpg" alt="تصميم %s" loading="lazy" width="640" height="360"></a>
<div class="dls">%s</div></article>''' % (cat,title,line,desc,base,base,title,dls))
chips='<button class="on" data-f="all">الكل</button>' + ''.join('<button data-f="%s">%s</button>'%(c,t) for _,_,c,t,_,_ in designs)
css = open('/tmp/vl/posters/index.html',encoding='utf-8').read().split('<style>')[1].split('</style>')[0]
html = '''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>التصاميم والبوسترات — مكتبة الفيديو</title>
<meta name="description" content="ثمانية عشر تصميماً إسلامياً بثلاثة مقاسات (1280×720 و1080×1350 و1080×1920) جاهزة للنشر والتحميل.">
<style>%s</style></head><body>
<p class="back"><a href="../">&rarr; المكتبة</a></p>
<header><h1>التصاميم والبوسترات</h1><p>١٨ تصميم × ٣ مقاسات. اضغط على المقاس لتحميل الصورة كاملة.</p></header>
<nav class="chips" id="chips">%s</nav>
<main id="grid">%s</main>
<footer>كل التصاميم بخطوط مجانية (Cairo، Changa، ElMessiri، Lalezar، Amiri، Aref Ruqaa، Reem Kufi، Tajawal، Noto).<br>المقاسات: 1280×720 و1080×1350 و1080×1920.</footer>
<script>
var chips=document.getElementById('chips');
chips.addEventListener('click',function(e){
  var b=e.target.closest('button'); if(!b) return;
  var bs=chips.querySelectorAll('button');
  for(var i=0;i<bs.length;i++) bs[i].classList.toggle('on',bs[i]===b);
  var f=b.getAttribute('data-f');
  var cards=document.querySelectorAll('.card');
  for(var j=0;j<cards.length;j++){
    cards[j].classList.toggle('hide', f!=='all' && cards[j].getAttribute('data-cat')!==f);
  }
});
</script>
</body></html>''' % (css, chips, '\n'.join(cards))
open('/tmp/vl/posters/index.html','w',encoding='utf-8').write(html)
print('cards', len(cards))
