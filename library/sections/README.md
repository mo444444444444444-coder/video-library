# library/sections/

كل وكيل بيكتب ملف قسم بتاعه هنا، والمولّد بيقرأهم كلهم ويبني `library/manifest.json`.

الشكل:

```json
{"section":"cartoon","series":"الكرتون زمان","owner":"cartoon-a",
 "items":[{"slug":"kz-ep08-alkanz","title":"الكَنزُ الَّذي نَسِيتُه","url":"https://...mp4",
           "duration_s":215.7,"size_bytes":10640000,"tag":"cartoon"}]}
```

- `section` مفتاح القسم (cartoon / religious / maalouma / nasiha / shorts / compilations / nour).
- `series` اسم القسم اللي يظهر في المكتبة.
- `slug` معرّف ثابت للسجل. سجل واحد لكل فيديو.
- `url` رابط التحميل المباشر للملف.
- المولّد بيقرأ بس، ومبيعملش كتابة في أي ملف هنا.
- لو ملف مالوش وجود أو فاضي، سجلاته القديمة بتفضل زي ما هي في المانيفست.
