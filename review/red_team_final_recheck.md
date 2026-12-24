# Red Team — إعادة فحص مركّزة أخيرة (M1–M6)

التاريخ: 2026-12-24
النطاق: عوائق `review/red_team_final_publish.md` الستة فقط، في الملفات
الحالية، مع تشغيل مجموعة الاختبارات والتحقق من بصمات التجميد.
لم يُنشر شيء خارجياً ولم يُعدَّل أي ملف غير هذا التقرير.

## الحكم: ليست جاهزة حرفياً بعد — عائق متبقٍّ واحد محدد (رقم واحد)

خمسة عوائق أُصلحت فعلاً (M2–M6، مع ملاحظة صياغة صغيرة في M3)،
ونص منشور LinkedIn نفسه أُصلح وعدّه الفعلي صحيح. لكن ترويسة ملف
المنشور النهائي ما تزال تحمل العدّ القديم، وهو ما طلب إصلاح M1
تحديثه صراحة. الإصلاح سطر واحد، وبعده الحزمة جاهزة للنشر
بالترتيب المعتمد دون إعادة فحص شامل.

## العائق المتبقي

### R1 (بقية M1). ترويسة `content/linkedin_post_final.md:8` تقول 2685

- النص القابل للنشر صحيح: `content/linkedin_post_final.md:34`
  «GAO (GAO-26-107894) found FEMA did not consistently **use**
  sensitivity analyses…» — لا «publish» في جملة GAO.
- العدّ الفعلي برمجياً (Python `len()` على النص بين علامتي
  POST TEXT، فواصل الأسطر محسوبة، بلا سطر أخير):
  **2,681 حرفاً، هامش 319** تحت 3,000.
- كل الأسطح الأخرى محدّثة إلى 2,681/319: `README.md:27`،
  `STATUS.md:13`، `docs/publish_approval.md:12-14`،
  `docs/publish_checklist.md:22` و`:96` (319).
- لكن ترويسة الملف نفسه، سطر 8: «**Length:** 2685 characters…»
  بينما سطر 9 في الجملة نفسها يقول هامش 319 — و3,000−2,685=315
  لا 319. الرقم القديم بلا فاصلة آلاف (2685) نجا على الأرجح من
  بحث/استبدال عن «2,685».
- لأن `content/` داخل نطاق دفع GitHub المحدد (M6)، ستصبح هذه
  الترويسة المتناقضة علنية إن دُفعت كما هي.
- الإصلاح المطلوب: `2685` ← `2,681` في السطر 8 فقط، ثم إعادة
  توليد سطر بصمة هذا الملف في `docs/publish_freeze_manifest.sha256`
  (سطر 8 حالياً). نص المنشور لا يتغير، فلا حاجة لإعادة اعتماد
  المالك: سجل الاعتماد أصلاً على 2,681. يكفي بعدها تحقق
  `grep` + `sha256sum -c`، لا إعادة فحص كاملة.

## ما تحقق إصلاحه

### M1 — النص والعدّ الفعلي: مُصلح (عدا R1 أعلاه)
انظر R1: «use» في السطر 34، العدّ المقاس 2,681/319، وكل
الأسطح المرجعية (README/STATUS/الاعتماد/القائمة) على 2,681/319.

### M2 — ملف round14 المتناقض: مُصلح
- `content/` لم يعد يحتوي أي ملف round14 (ثمانية ملفات، النهائي
  الوحيد `linkedin_post_final.md`).
- الملف نُقل إلى `review/linkedin_post_final_round14_superseded.md`
  وسطرُه الأول: «SUPERSEDED — unchosen round-14 alternative;
  approved final post is content/linkedin_post_final.md».

### M3 — StoryMaps بلا embed/popups وبصياغة beta: مُصلح
- Scene 9 (`content/storymaps_outline.md:74-77`): خرائط ثابتة من
  `assets/charts/` + زر رابط إلى مستودع GitHub الموثّق؛ «No
  interactive embed and no hosted county layer in this release»؛
  «no popups or layer toggles claimed».
- نص Scene 9 القابل للنشر (سطر 76) يحمل صياغة beta حرفياً كما في
  `docs/publish_approval.md:48-51`: «Interactive atlas (beta):
  built and DOM-tested; real-browser visual QA is still pending,
  so layout on some screens may be imperfect — the audited numbers
  and methods are in the linked article.»
- Scene 2 (سطر 37) وScene 8 (سطر 67): خريطة ثابتة صراحة، بلا
  طبقة مستضافة/popups؛ والقائمة الداخلية (سطر 94) تؤكد القرار.
- ملاحظة صغيرة لا تمنع النشر: بقايا صياغة داخلية توحي بتفاعلية
  غير مخططة — Scene 2 سطر 35 «Interactive/map-tour choropleth»
  (يناقض «Static» في سطر 37)، وScene 5 سطر 52 «toggle to
  per-capita view if the hosted layer supports it»، و«choropleth
  swap»/«guided zoom» في المشاهد 3/4/6. النصوص القابلة للنشر لا
  تعد القارئ بأي منها، وسطر 94 يحسم «لا طبقة مستضافة»، لكن
  يُستحسن تنظيفها في نفس تمريرة إصلاح R1 حتى لا يرتجل منفّذ
  StoryMaps طبقة غير معتمدة.

### M4 — لا ادعاء CSV داخل المستودع: مُصلح
- StoryMaps Scene 9 (سطر 76) وMedium (`content/medium_article.md:80`)
  كلاهما الآن: «reproducible from the FEMA county table
  **downloaded from FEMA** (source link and SHA-256 in the
  repository README; **the raw table is not redistributed**) using
  the repository scripts».
- متسق مع `README.md:199` («Not redistributed in this repository
  — download it … and place it at data/NRI_Table_Counties.csv»)
  ومع `.gitignore` الذي يستبعد ملفات FEMA الخمسة بالاسم.

### M5 — Medium: السكان/المرونة للـ3,144 فقط وخمسة وسوم: مُصلح
- `content/medium_article.md:32`: «social vulnerability and
  community resilience scores **for the 3,144 scored counties**
  (the 88 territory counties lack those scores)»؛ وEAL وحده
  «for each county». لا ادعاء شمول متبقٍّ.
- الوسوم (سطر 22): خمسة بالضبط — GIS, Flood Risk, Data
  Visualization, FEMA, Geospatial — موسومة «(five, Medium
  limit)»؛ حُذف Resilience.

### M6 — README hero ونطاق دفع GitHub محدد: مُصلح
- `README.md:3`: `![National risk percentile map](assets/charts/national_risk_percentile_map.png)`
  والملف موجود فعلاً في `assets/charts/`.
- `docs/publish_checklist.md` Step 1 يحدد الدفع حصراً: «Push
  exactly: README.md, STATUS.md, LICENSE, LICENSE-CONTENT.md,
  .gitignore, requirements.txt, app/, analysis/, assets/,
  content/, data/processed/, docs/, maps/, review/, scripts/,
  tests/ — without raw FEMA downloads… verify git status/file
  list before pushing: no data/NRI_Table_Counties.csv, no zip,
  no credentials, no experiments/»، والـhero نفسه للمعاينة
  الاجتماعية.

## الاختبارات والبصمات

- `python3 tests/test_atlas.py`: **Ran 45 tests — OK (45/45)**،
  exit 0.
- `sha256sum -c docs/publish_freeze_manifest.sha256`: **15/15 OK**
  على الملفات الحالية (منها `app/index.html` و
  `data/processed/counties.json` بالبصمتين المجمّدتين). تنبيه:
  إصلاح R1 يغيّر بصمة `content/linkedin_post_final.md` فيلزم
  تحديث سطرها في الـmanifest قبل الدفع، وإلا فشل التحقق.

## الخلاصة

أصلح رقماً واحداً (`2685` ← `2,681` في
`content/linkedin_post_final.md:8`) وحدّث بصمته في الـmanifest،
ويُستحسن معه تنظيف صياغات M3 الداخلية الثلاث. بعد ذلك لا يبقى
في نطاق M1–M6 ما يمنع النشر بالترتيب المعتمد
(GitHub ← Medium ← StoryMaps ← LinkedIn ← X إن أمكن)، مع بقاء
البقايا المقبولة من المالك كما هي مسجلة (لا QA متصفح حقيقي،
صياغة beta إلزامية حيث يُوصف التطبيق).
