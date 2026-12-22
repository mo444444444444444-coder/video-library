# مولد صفحات السور

يبني `religious/<slug>.html` لأي سورة عندها صفوف في المانيفست بتاج `noor-shorts`، ويقدر يحدّث `religious/surahs.html`.

## الاستخدام
```
python3 religious/_tools/mksurah_page.py             # كل السور اللي عندها صفوف noor-shorts
python3 religious/_tools/mksurah_page.py 45          # سورة واحدة
python3 religious/_tools/mksurah_page.py 45 --index  # + تحديث الفهرس
```

## الملفات اللي بيقراها (كلها في الريبو — مفيش مسارات محلية)
- `library/manifest.json` — صفوف الحلقات (tag = `noor-shorts`)
- `religious/_page_tpl.html` — قالب صفحة السورة
- `religious/_index_tpl.html` — قالب الفهرس
- `religious/_tools/surah_names.json` — أسماء السور ١–١١٤ (مأخوذة مرة واحدة من quran.json، محفوظة هنا فمش محتاج تنزّل أي حاجة)

مفيش أي مسار تحت `/downloads` مطلوب. اختياريًا: `QURAN_JSON=/path/quran.json` وبيستخدمه بس لو `surah_names.json` مش موجود.

## الترتيب
الصفوف بتترتب برقم الحلقة المذكور بعد كلمة «الحلقة» في العنوان، يعني ترتيب الآيات.
