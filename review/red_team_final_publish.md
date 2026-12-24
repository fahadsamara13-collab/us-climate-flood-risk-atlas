# Red Team — فحص أخير لحزمة نشر أطلس المناخ

التاريخ: 2026-12-24
النطاق المفحوص فقط: `README.md`، `STATUS.md`، `docs/publish_checklist.md`،
`docs/publish_approval.md`، `LICENSE`، `LICENSE-CONTENT.md`، `.gitignore`،
وكل ملفات `content/` التسعة. لم يُعاد حساب الأرقام من CSV الخام (خارج
النطاق)، بل دُقّقت الاتساقات الداخلية والحساب من الأرقام المنشورة نفسها،
وتُحقّق من بصمتَي SHA-256 المجمّدتين مقابل الملفين.

## الحكم: رفض (REJECT) — ليست جاهزة للنشر كما هي

لا عائق قاتلاً: الأرقام الأساسية متسقة داخلياً، وعدّ الحروف صحيح،
والترخيص و`.gitignore` وترتيب المنصات سليمة (انظر «ما اجتاز الفحص»).
لكن توجد عوائق كبيرة (Major) محددة أدناه، أهمها خطأ وقائعي في نص
LinkedIn المعتمد نفسه، وملفّا «نهائي» متناقضان، وخطة StoryMaps تفترض
استضافة/تضميناً غير موجودين. كلها قابلة للإصلاح السريع، لكن النشر
قبل إصلاحها يعني نشر ادعاء GAO بصياغة تخالف بقية الحزمة، ومستودعاً
عاماً يحتوي تعليمات متناقضة عن حالته.

## عوائق كبيرة (Major) — يجب إصلاحها قبل أي نشر

### M1. ادعاء GAO في منشور LinkedIn النهائي بصياغة خاطئة: «publish» بدل «use»

- `content/linkedin_post_final.md:34`: «GAO … found FEMA did not
  consistently **publish** sensitivity analyses…»
- كل سطح آخر في الحزمة يقول «**use** … to verify NRI outputs or inform
  significant methodology changes»: `content/medium_article.md:68`،
  `content/linkedin_post.md:30`، `content/storymaps_outline.md:71`،
  و`content/linkedin_post_final_round14.md:78,100` — بل إن ملف round14
  (سطر 32–38) ينبّه صراحة أن «use» هي الصياغة المطابقة وأن «publish»
  كانت مقترحاً سابقاً تُرك عمداً.
- «لم تنشر بانتظام» ادعاء مختلف وقائعياً عن «لم تستخدم بانتظام
  للتحقق/إرشاد التغييرات»، وهو الادعاء الوحيد من نوعه في المنشور
  القصير المعتمد؛ نشره كما هو ينسب إلى GAO نتيجة لم ترد في أي مصدر
  آخر بالحزمة.
- الإصلاح: استبدال كلمة واحدة publish ← use. الأثر على العدّ:
  2,685 ← **2,681 حرفاً**، والهامش 315 ← **319**. يلزم تحديث الرقم في
  `content/linkedin_post_final.md` (الترويسة)، `README.md:26`،
  `STATUS.md:13`، `docs/publish_approval.md:15`،
  `docs/publish_checklist.md:22,49`، وإعادة اعتماد النص المعدّل من
  المالك (لأنه يغيّر النص المعتمد حرفياً، ولو للأصح).

### M2. ملفّا LinkedIn «نهائيان» متناقضان في `content/`

- المعتمد: `content/linkedin_post_final.md` (2,685 حرفاً، الروابط داخل
  المنشور إن اتسعت وإلا التعليق الأول).
- غير مُلغى: `content/linkedin_post_final_round14.md` يعلن نفسه
  «FINAL DRAFT — awaiting per-platform publish approval (do not publish
  yet)» بنص مختلف (2,949 حرفاً، تحقق برمجياً)، وميكانيكا روابط معاكسة
  (كلها في التعليق الأول حصراً)، ويقول إن قرارات الترخيص والوصولية
  وCSV الخام «still open» (أسطر 224–228) وإن موافقة كل منصة لم تُعطَ
  بعد — وكل ذلك نُقض بقرارات 2026-12-24 المسجلة في
  `docs/publish_approval.md`.
- قائمة النشر تشير بوضوح إلى الملف الأول، لكن دفع الحزمة إلى GitHub
  كما هي ينشر الملف الثاني أيضاً بوصفه «نهائياً» متناقضاً، ويعرّض
  الناشر لنسخ النص الخطأ. المسودتان الأقدم (`linkedin_post_short.md`،
  `linkedin_post_trimmed_round12.md`) موسومتان SUPERSEDED بشكل صحيح؛
  round14 وحده بلا وسم.
- الإصلاح: وسم round14 في سطره الأول SUPERSEDED مع إشارة إلى
  `linkedin_post_final.md` (أو حذفه من نطاق الدفع)، دون مسّ نصه.

### M3. StoryMaps كما هو مخطط يفترض تطبيقاً مستضافاً/طبقة منشورة غير موجودين

- `content/storymaps_outline.md` Scene 9: «Embedded interactive atlas
  (iframe/app embed)… Toggle all 18 hazards … and search any county»؛
  ومشاهد 2/5/8 تفترض طبقة مقاطعات بمنبثقات (popups) وتبديل طبقات.
- لكن القرار المعتمد: jsdom بلا استضافة (`docs/publish_approval.md`)،
  ولا خطوة في `docs/publish_checklist.md` §3 Step 3 تنشر طبقة ArcGIS
  أو تستضيف التطبيق؛ والقائمة الداخلية للمخطط نفسه تترك «County layer
  published/hosted for StoryMaps» غير منجزة (سطر 94).
- كما أن نص Scene 9 القابل للنشر لا يحمل صياغة beta الإلزامية في
  `docs/publish_approval.md:48` («Interactive atlas (beta): built and
  DOM-tested; real-browser visual QA is still pending…»)، بل يعد
  ببحث/تبديل كاملين. ترويسة الملف وقائمة النشر تقولان «beta wording»
  لكن نص المشهد نفسه لا يحتويها — التنفيذ الحرفي للمخطط يخالف
  تنزيل الادعاءات المعتمد.
- الإصلاح: إعادة كتابة Scene 9 رابطاً إلى GitHub/Medium مع صياغة beta
  حرفياً، وحسم مصدر خرائط المشاهد (صور ثابتة من `assets/charts/`
  بدل طبقة تفاعلية) أو إضافة خطوة نشر طبقة صريحة ومتحقق منها إلى
  قائمة النشر قبل Step 3.

### M4. ادعاءات «قابلية إعادة الإنتاج من المستودع» تخالف قرار عدم تضمين CSV

- `content/storymaps_outline.md` Scene 9: «Every figure in this story
  is reproducible from the FEMA county table **in the project
  repository**» — الجدول الخام ليس ولن يكون في المستودع
  (`.gitignore` + قرار المالك).
- `content/medium_article.md:80`: «the numbers are reproducible **from
  the repository**» دون ذكر أن البداية تنزيل FEMA.
- الصياغة الصحيحة موجودة في `README.md` (رابط FEMA + SHA-256 +
  «place it at data/… to reproduce»). الإصلاح: نقل تلك الصياغة إلى
  السطحين («from the repository scripts plus the FEMA table downloaded
  from …»).

### M5. Medium: ادعاء شمول يخالف الحزمة، ووسوم فوق حد المنصة

- `content/medium_article.md:32`: «for **each county** an expected
  annual loss estimate, a social vulnerability score, and a community
  resilience score» — خطأ بالنسبة إلى 88 مقاطعة إقليمية بلا SOVI/RESL
  (وهو ما تقوله الحزمة كلها، والمقال نفسه لاحقاً). يُصحَّح إلى
  «for each scored county … (88 territory counties have EAL but no
  composite/SOVI/RESL scores)».
- الوسوم المقترحة ستة (GIS, Flood Risk, Data Visualization, FEMA,
  Geospatial, Resilience) وMedium يقبل خمسة كحد أقصى؛ قائمة النشر
  تقول «tags as drafted» فيتعثر الناشر عند الإدخال. يُحذف وسم واحد
  مسبقاً ويُسجَّل الاختيار.

### M6. README بلا صورة hero رغم أن قائمة النشر تفترضها، ونطاق دفع GitHub غير محدد

- `docs/publish_checklist.md` §4 وStep 1: hero map هي «README hero +
  social preview» و«Verify logged-out: repo, README images…»، لكن
  `README.md` لا يحتوي أي تضمين صورة (`![…]` صفر نتائج). إما إضافة
  التضمين قبل التجميد أو تصحيح القائمة.
- Step 1 يقول «Push the frozen package» دون قائمة ملفات/مجلدات
  مشمولة، و`.gitignore` لا يستبعد إلا ملفات FEMA الخمسة و`__pycache__`.
  دفعٌ شامل (`git add .`) ينشر أيضاً المسودات الداخلية بقوائمها
  القديمة (انظر m1) وكل ما في المجلد. يلزم تحديد نطاق الدفع صراحة
  في Step 1 والتحقق منه قبل الدفع، كما هو مقرر أصلاً لملفات CSV.

## ملاحظات صغيرة (Minor) — لا تمنع النشر وحدها

- m1. قوائم داخلية قديمة داخل مسودات معتمدة تناقض ترويساتها:
  `content/github_release_notes.md:128-130` (موافقة ما تزال مطلوبة،
  CSV غير محسوم، «no license is stated… must not be published»)،
  ومثيلاتها في `medium_article.md:101`، `storymaps_outline.md:93`،
  `linkedin_post.md:11,58` («pending owner choice R13-2»)،
  و`STATUS.md` أقسام Round 7 و«Next highest-value steps (round 13)»
  التي تعرض قرارات حُسمت. كلها موسومة «do not publish» داخلياً، لكنها
  تصبح علنية إن دُفعت إلى GitHub (يرتبط بـM6).
- m2. `docs/publish_checklist.md` §7 يحيل إلى «§3 Step 5» لروابط
  back-fill وهي Step 6. وGate في §2 موسوم منجزاً («final freeze check
  recorded in review/») قبل وجود هذا التقرير — أصبح صحيحاً الآن فقط.
- m3. صياغة beta غائبة أيضاً عن نص إصدار GitHub القابل للنشر
  (`github_release_notes.md` «Interactive atlas app» بلا تحفظ، ووصف
  «Draft charts / Draft publication content» قديم) وعن عنوان Medium
  الفرعي («interactive GIS atlas»)؛ أخف من M3 لأن README المرتبط
  يحمل التحفظ كاملاً، لكن `publish_approval.md` يطلب الصياغة «where
  the app is described».
- m4. موضع إدخال رابط GitHub في Medium غير محدد بجملة بعينها
  (المقال لا يذكر «repository» إلا سطر 80)، وScene 11 في StoryMaps
  بلا موضع روابط رغم أن القائمة تقول إن Scene 9 تربط GitHub/Medium.
  يُحدَّد الموضعان قبل التنفيذ حتى لا يُرتجل.
- m5. `LICENSE-CONTENT.md` يغطي `content/` و`assets/charts/` و`docs/`
  و`README.md` صراحة؛ حالة نصوص `analysis/*.md` و`data/processed/`
  (مشتقة من FEMA) غير منصوصة. يُستحسن سطر توضيحي واحد.
- m6. وصف GitHub Option A طوله 344 حرفاً (تحقق برمجياً) — داخل حد
  350. مواضيع المستودع تتضمن `open-data` رغم عدم إعادة توزيع الخام؛
  مقبول ما دامت البيانات المعالجة منشورة، لكنه يستحق قراراً واعياً.

## ما اجتاز الفحص (متحقق منه)

- **عدّ LinkedIn النهائي برمجياً:** النص بين العلامتين في
  `content/linkedin_post_final.md` = **2,685 حرفاً** بـPython `len()`
  (نقاط Unicode، فواصل الأسطر محسوبة، بلا سطر أخير)؛ الهامش تحت
  3,000 = **315** — مطابق تماماً لما تدّعيه الترويسة وREADME وSTATUS
  وقائمة النشر والموافقة. (بعد إصلاح M1 يصبح 2,681/319.)
- **عدّ X:** 252 حرفاً حرفياً مع `[LINK]` كما هو مدّعى؛ وبقاعدة X
  (الرابط = 23) يصبح 269 من 280. ادعاء «near the bottom» مدعوم
  بالرتبة #3,129/3,232 في بقية الحزمة.
- **عدّات المسودات الأخرى:** trimmed ‏2,735، short ‏2,955، round14
  ‏2,949، long ‏10,326 — كلها مطابقة لمدّعاها برمجياً.
- **الحساب الداخلي:** 3,144+88=3,232؛ 588=500+88=436+64+88؛
  2,644+588=3,232؛ 162+17=179؛ $65.3B+$0.99B≈$66.3B؛
  26.5+14.2+11.5=52.2 < 65.3 (عنوان «يتجاوز الثلاثة التالية» صحيح)؛
  66.3/154=43.1%؛ تقسيمات B/P/A تجمع 100.0 (داخلي 96.5+2.9+0.7=
  100.1 تقريب معلن)؛ $40.7B/$13.7M≈2,970 مكافئ وفاة؛
  Suffolk: 193+25.3≈219، 219/321=68.2%، 277+40.3+2.74≈321 (تقريب
  ثلاث خانات)، $321M/1.52M≈$210، و97.3 متسقة مع #85/3,144
  (3,059/3,144=97.30%). لا رقم متناقضاً بين الأسطح في العناوين
  الأساسية (97.3 #85/3,144؛ $193M #40/3,232؛ $219M #33/3,232؛
  $66.3B=43.1%؛ $210 مقابل وسيط $564؛ صفر تداخل top-100).
- **لا ادعاء متصفح/موبايل/وصولية زائد** في منشور LinkedIn النهائي
  (لا ذكر للتطبيق أصلاً) ولا في README (jsdom/static مصرّح بهما،
  «real-browser visual QA is still pending»، «not colourblind-safe»،
  «no WCAG conformance is claimed»؛ عبارة «text contrast passes AA by
  computation» مقيدة بالحساب ومطابقة لسجل الموافقة). الاستثناء
  الوحيد M3/m3 أعلاه.
- **لا CSV خام مضمّناً:** `.gitignore` يستبعد بالاسم الملفات الخمسة
  الموجودة فعلاً في `data/` (الجدول، zip، القاموس، hazard info،
  metadata PDF)، ولا ملفات CSV/zip/PDF أخرى خارج `experiments/`.
  README يربط صفحة FEMA الرسمية ويسجل الإصدار v1.20 وSHA-256 للملف
  المستخدم. (يبقى تحديد نطاق الدفع، M6.)
- **الترخيص واضح:** MIT للكود + CC BY 4.0 للمحتوى/الرسوم، كلاهما
  Copyright (c) 2026 Rana Haddad، مع نطاق كل منهما وعدم إعادة ترخيص
  بيانات FEMA، متسقاً في LICENSE وLICENSE-CONTENT وREADME وقائمة
  النشر والموافقة.
- **ترتيب الروابط منطقي:** GitHub ← Medium ← StoryMaps ← LinkedIn ← X،
  كل منصة تربط فقط ما تحقّق حياً قبلها (Medium يأخذ GitHub؛ StoryMaps
  يأخذ GitHub+Medium؛ LinkedIn يأخذ الثلاثة داخل المنشور إن اتسع
  العدّ وإلا التعليق الأول؛ X يأخذ LinkedIn وإلا Medium)، ثم back-fill
  في Step 6، و placeholders ‏`{{…}}` لا تُملأ إلا بعد التحقق الحي.
  لا URL مخترع في أي سطح؛ الروابط الوحيدة FEMA وCreative Commons
  وlocalhost تعليمي.
- **البصمات المجمّدة مطابقة:** `app/index.html`
  `3dee013b…c841` و`data/processed/counties.json` `6df20208…4720`
  كما في STATUS وقائمة النشر.
- **إسناد FEMA** حرفي ومتطابق في كل الأسطح القابلة للنشر، وإطار
  «historical baseline, not a climate forecast» حاضر في كل سطح،
  وقاعدة الصور (خرائط/بيانات navy-teal، لا أشخاص) مصرّح بها في كل
  مسودة.

## الخلاصة التنفيذية

أصلح M1–M6 (أكبرها كلمة واحدة في المنشور المعتمد مع إعادة عدّ
واعتماد، ووسم round14، وإعادة كتابة Scene 9 بصياغة beta وروابط بدل
تضمين، وتصحيح جملتَي إعادة الإنتاج وجملة Medium الشمولية ووسومها،
وحسم صورة README ونطاق دفع GitHub)، ثم أعد فحصاً مركزاً على الأسطر
المعدّلة فقط. عندها لا يبقى في الحزمة ما يمنع النشر بالترتيب المعتمد.
لم يُنشر شيء خارجياً ولم يُعدَّل أي ملف غير هذا التقرير.
