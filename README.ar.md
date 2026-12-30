<div dir="rtl">

# أداة Photo Archive Shrinker: ضغط مجلد كامل من صور JPG مع إمكانية التراجع

![صورة قديمة لدراجة سكوتر أمام عبارة Photo Archive](images/banner.png)

[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · **العربية** · [Français](README.fr.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Română](README.ro.md)

تصغّر أداة Photo Archive Shrinker صور JPG التي سلّمتها من قبل إلى نحو ثلث حجمها، فيشغل أرشيفك مساحة أقل. تعمل على حاسوبك بنظام Windows باستخدام مرمّز jpegli من Google، وتحافظ على أبعاد الصورة وبيانات EXIF والتقييمات وملف الألوان، وتنقل كل صورة أصلية إلى مجلد منفصل.

<p align="center">
<a href="../../releases/latest/download/PhotoArchiveShrinker.zip"><img src="https://img.shields.io/badge/Download_for_Windows_%28ZIP%29-7A6A00?style=for-the-badge&logoColor=white" alt="تنزيل لنظام Windows (ZIP)" height="46"></a>
&nbsp;
<a href="https://buy.stripe.com/5kQ8wQ01hbys7MVbGQ5wI01"><img src="https://img.shields.io/badge/Leave_a_tip-635BFF?style=for-the-badge&logo=stripe&logoColor=white" alt="اترك إكرامية" height="46"></a>
</p>

**لماذا هذه الأداة**

- **تراجع عن المجلد كله**: تُنقل الأصول جانبًا ويعيدها أمر واحد
- **سريعة وبملفات أصغر**: أسرع من Caesium بمقدار 1.6 مرة في اختباري، وملفات أصغر بنسبة 10% بجودة مقيسة متقاربة
- **آمنة افتراضيًا**: تحاكي أولًا وتحافظ على بيانات EXIF

> **إصدار مبكر (0.1).** قارن بعض العينات بحجم 100% قبل أن تصغّر أرشيفًا كاملًا.

![عرض توضيحي: Photo Archive Shrinker](images/demo.gif)

## ما الذي جرى اختباره

| البيئة | النتيجة |
| --- | --- |
| عدد 90 صورة معدّلة، Nikon Z 6II، بدقة 24 ميغابكسل | انخفض الحجم من 0.75 إلى 0.20 غيغابايت في 14 ثانية. بقيت البيانات الوصفية كما هي، وأعاد التراجع ملفات مطابقة تمامًا. |
| عدد 36,606 صور مُسلَّمة، ببرنامجي النصي السابق وإعدادات الترميز نفسها | انخفض الحجم من 148.7 إلى 39.4 غيغابايت دون أخطاء |
| صور من كاميرات أخرى | لم تُختبر |

## ماذا تفعل الأداة

- تبحث في كل المجلدات الفرعية عن صور JPG المحفوظة بجودة عالية جدًا.
- تعيد حفظها بجودة 80. عندما قارنتها بحجم 100% كان من الصعب جدًا ملاحظة الفرق.
- تتجاوز الصور الصغيرة أصلًا، فلا تُضغط الصورة مرتين عند إعادة التشغيل.
- تتجاوز الملفات التالفة والصور المتحركة وأي صورة لن يقل حجمها بنسبة 10% على الأقل.

## المتطلبات والاعتماديات

| العنصر | ضروري؟ | كيف تحصل عليه |
| --- | --- | --- |
| Windows 10 / 11 | نعم | جرى الاختبار على Windows 11 |
| cjpegli 0.11.2 | نعم | مضمّن في ملف ZIP. عند التشغيل من المصدر ينزّله `get-cjpegli.ps1` من الإصدار الرسمي لمكتبة libjxl (52 ميغابايت). |
| مساحة خالية | نعم | نحو ثلث حجم الصور إلى أن تحذف الأصول |
| Python 3.11+ | لا | يلزم Python 3.11 أو أحدث لتشغيل الشيفرة مباشرةً فقط. نسخة ZIP لا تحتاج إليه. |

## البدء السريع

![أربع خطوات: المقارنة ثم المحاكاة ثم التصغير ثم التراجع](images/steps.png)

1. نزّل ملف ZIP وفك ضغطه ثم افتح **shrink.exe**.
2. اسحب مجلد الصور إلى النافذة واضغط Enter. العدّ الأول لا يغيّر شيئًا.
3. اكتب `YES` لتصغير الصور.
4. راجع النتيجة. عندما ترضى عنها احذف مجلد `_originals` بنفسك، فعندها فقط تتحرر المساحة.

## كيف تُحمى بياناتك

- تُنقل الصور الأصلية إلى `<المجلد>_originals`، ولا تحذفها الأداة أبدًا.
- يعيدها الخيار `--undo` إلى مكانها. أما الصورة التي عدّلتها بعد التصغير فلا تُمس.
- يمكنك التوقف في أي وقت ثم التشغيل من جديد للمتابعة.
- لا يُرفع أي شيء إلى الإنترنت.

## سطر الأوامر

<div dir="ltr">

```powershell
git clone https://github.com/johhhnny-sins/photo-archive-shrinker
cd photo-archive-shrinker
powershell -ExecutionPolicy Bypass -File get-cjpegli.ps1
py shrink.py "D:\Photos\Wedding" --sample 5
py shrink.py "D:\Photos\Wedding"
py shrink.py "D:\Photos\Wedding" --run --exclude "album|print"
py shrink.py "D:\Photos\Wedding" --undo
```

</div>

## الاستخدام مع Claude Code أو Codex أو أداة ذكاء اصطناعي أخرى

يشرح الملف [`AGENTS.md`](AGENTS.md) للوكيل كيف يعمل بأمان. افتح أداتك داخل المجلد المستنسخ والصق ما يلي:

> اقرأ الملف AGENTS.md. شغّل المحاكاة واشرح لي النتيجة، واسألني قبل أن تغيّر أي شيء.

## مقارنة بأدوات أخرى

| الأداة | السعر | حجم التنزيل لنظام Windows |
|---|---|---|
| **Photo Archive Shrinker** | **مجاني** | **13 MB** |
| [Caesium 2.8.5](https://github.com/Lymphatus/caesium-image-compressor) | مجاني | 22 MB |
| [JPEGmini Pro](https://jpegmini.com/pricing) | 59$ دون خصومات | – |

جرى التحقق في 30 ديسمبر 2026. توفر Caesium وJPEGmini نافذة وتدعمان صيغًا أكثر. صُممت Photo Archive Shrinker لأرشيفات JPG كاملة: تنقل الأصول جانبًا، ويعيدها أمر واحد.

اختبار السرعة: 40 صورة بدقة 24 ميغابكسل، 340 MB. احتاجت Photo Archive Shrinker إلى 4.9 ثانية وأنتجت 40 MB. واحتاجت Caesium (سطر الأوامر 1.5.0، الجودة 83) إلى 7.6 ثانية وأنتجت 44 MB، بجودة متقاربة حسب قياس SSIMULACRA2. المعالج AMD Ryzen 5 5600X، نظام Windows 11.

## الأسئلة الشائعة

**هل تنخفض الجودة؟** نعم، قليلًا، فضغط JPG لا يمكن عكسه. احتفظ بأصول الصور التي ستطبعها بحجم كبير أو ستعدّلها مرة أخرى.

**لماذا لم تزد المساحة الخالية؟** لأن الصور الأصلية ما زالت موجودة. تتحرر المساحة بعد أن تراجع الصور وتحذف مجلد `_originals`.

**هل تعمل مع ملفات RAW؟** لا، مع JPG فقط.

**هل يمكنني اختيار الجودة؟** نعم، بالخيار `--quality` من 60 إلى 95، والقيمة الافتراضية 80.

## المزيد من الأدوات المجانية

- [SD Archive](https://github.com/johhhnny-sins/sd-archive/blob/main/README.ar.md): نسخ بطاقات SD إلى قرصين والتحقق من كل ملف
- [Wedding Auto Exposure](https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure/blob/main/README.ar.md): ضبط التعريض وتوازن اللون الأبيض دفعة واحدة في Lightroom Classic، بالتعلّم من تعديلاتك
- [RAW Cleanup](https://github.com/johhhnny-sins/raw-cleanup/blob/main/README.ar.md): العثور على صور RAW التي لم تصدّرها ونقلها إلى مجلد منفصل
- [Android Photo Backup](https://github.com/johhhnny-sins/android-photo-backup/blob/main/README.ar.md): نسخ الصور من هاتف Android إلى الحاسوب عبر USB مع التحقق منها
- [Debloat Android](https://github.com/johhhnny-sins/debloat-android/blob/main/README.ar.md): تعطيل تطبيقات Android غير الضرورية عبر ADB، دون روت وقابل للتراجع
- [Debloat LG TV](https://github.com/johhhnny-sins/debloat-lg-tv/blob/main/README.ar.md): تحرير الذاكرة على تلفاز LG webOS يعمل بصلاحيات الروت
- [Live Radio Translator](https://github.com/johhhnny-sins/live-radio-translator/blob/main/README.ar.md): تحويل الإذاعات الأجنبية إلى نص على حاسوبك، مع خادم MCP لـ Claude
- [WordPress Git Backup](https://github.com/johhhnny-sins/wordpress-git-backup/blob/main/README.ar.md): حفظ سجل صفحات ومقالات WordPress في Git

## المساهمة

افتح [issue](../../issues) واذكر طراز الكاميرا والبرنامج الذي صدّر ملف JPG والرسالة التي ظهرت. لا تنشر صور العملاء.

لديك سؤال أو فكرة؟ اكتب في [Discussions](../../discussions).

## الترخيص

رخصة [PolyForm Noncommercial 1.0.0](LICENSE). مجاني، حتى في أعمال التصوير والفيديو المدفوعة التي تنفّذها بنفسك. إذا أردت بيعه أو تقديمه كخدمة أو دمجه في منتج تجاري، فاسأل أولًا عبر [issue](../../issues). مشروع مستقل لا علاقة له بـ Google, Adobe, Nikon. الاستخدام على مسؤوليتك. يتضمن ملف ZIP أداة cjpegli من libjxl بموجب رخصة BSD الخاصة بها.

صورتا اللافتة ([الصورة الرئيسية](https://pixabay.com/photos/bike-porto-portugal-3875191/) و[يد بإبهام مرفوع](https://pixabay.com/photos/hand-finger-like-arm-thumbs-up-5983039/)) من Pixabay، وتبقيان خاضعتين لـ[رخصة محتوى Pixabay](https://pixabay.com/service/license-summary/).

</div>
