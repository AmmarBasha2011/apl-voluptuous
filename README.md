Last updated: 2026-12-01

# مكتبة voluptuous للغة APL

التحقق من البيانات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `voluptuous`.

## التثبيت

```
عمار مكتبة تحميل voluptuous
```

أو من داخل مشروعك:

```apl
استورد voluptuous
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `voluptuous`، فلازم تكون متسطبة:

```
pip install voluptuous
```

## الكلمات اللي بتضيفها

**109 عنصراً عربياً** (الدوال: 100، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فولبتشوس_خطأ_أي_ينفاليد` | `voluptuous.error.AnyInvalid` | دالة |
| `فولبتشوس_خطأ_بولين_ينفاليد` | `voluptuous.error.BooleanInvalid` | دالة |
| `فولبتشوس_خطأ_تاريخ_ووقت_ينفاليد` | `voluptuous.error.DatetimeInvalid` | دالة |
| `فولبتشوس_خطأ_تاريخ_ينفاليد` | `voluptuous.error.DateInvalid` | دالة |
| `فولبتشوس_خطأ_تسلسل_نوع_ينفاليد` | `voluptuous.error.SequenceTypeInvalid` | دالة |
| `فولبتشوس_خطأ_تو_كثير_فاليد` | `voluptuous.error.TooManyValid` | دالة |
| `فولبتشوس_خطأ_خطأ` | `voluptuous.error.Error` | دالة |
| `فولبتشوس_خطأ_خطأ_ينفاليد` | `voluptuous.error.FalseInvalid` | دالة |
| `فولبتشوس_خطأ_دير_ينفاليد` | `voluptuous.error.DirInvalid` | دالة |
| `فولبتشوس_خطأ_ريكويريد_فيلد_ينفاليد` | `voluptuous.error.RequiredFieldInvalid` | دالة |
| `فولبتشوس_خطأ_ستشيما_خطأ` | `voluptuous.error.SchemaError` | دالة |
| `فولبتشوس_خطأ_سكالار_ينفاليد` | `voluptuous.error.ScalarInvalid` | دالة |
| `فولبتشوس_خطأ_صحيح_ينفاليد` | `voluptuous.error.TrueInvalid` | دالة |
| `فولبتشوس_خطأ_طابق_ينفاليد` | `voluptuous.error.MatchInvalid` | دالة |
| `فولبتشوس_خطأ_طول_ينفاليد` | `voluptuous.error.LengthInvalid` | دالة |
| `فولبتشوس_خطأ_قاموس_ينفاليد` | `voluptuous.error.DictInvalid` | دالة |
| `فولبتشوس_خطأ_قيمة_ينفاليد` | `voluptuous.error.ValueInvalid` | دالة |
| `فولبتشوس_خطأ_كل_ينفاليد` | `voluptuous.error.AllInvalid` | دالة |
| `فولبتشوس_خطأ_كويرك_ينفاليد` | `voluptuous.error.CoerceInvalid` | دالة |
| `فولبتشوس_خطأ_ليتيرال_ينفاليد` | `voluptuous.error.LiteralInvalid` | دالة |
| `فولبتشوس_خطأ_مدى_ينفاليد` | `voluptuous.error.RangeInvalid` | دالة |
| `فولبتشوس_خطأ_مسار_ينفاليد` | `voluptuous.error.PathInvalid` | دالة |
| `فولبتشوس_خطأ_ملف_ينفاليد` | `voluptuous.error.FileInvalid` | دالة |
| `فولبتشوس_خطأ_مولتيبل_ينفاليد` | `voluptuous.error.MultipleInvalid` | دالة |
| `فولبتشوس_خطأ_مولتيبل_ينفاليد_أضف` | `voluptuous.error.MultipleInvalid.add` | دالة |
| `فولبتشوس_خطأ_مولتيبل_ينفاليد_بريبيند` | `voluptuous.error.MultipleInvalid.prepend` | دالة |
| `فولبتشوس_خطأ_نوت_ين_ينفاليد` | `voluptuous.error.NotInInvalid` | دالة |
| `فولبتشوس_خطأ_نوت_يناوغ_فاليد` | `voluptuous.error.NotEnoughValid` | دالة |
| `فولبتشوس_خطأ_نوع_ينفاليد` | `voluptuous.error.TypeInvalid` | دالة |
| `فولبتشوس_خطأ_وبجيكت_ينفاليد` | `voluptuous.error.ObjectInvalid` | دالة |
| `فولبتشوس_خطأ_ورل_ينفاليد` | `voluptuous.error.UrlInvalid` | دالة |
| `فولبتشوس_خطأ_يحتوي_ينفاليد` | `voluptuous.error.ContainsInvalid` | دالة |
| `فولبتشوس_خطأ_يكساكت_تسلسل_ينفاليد` | `voluptuous.error.ExactSequenceInvalid` | دالة |
| `فولبتشوس_خطأ_يكسكلوسيف_ينفاليد` | `voluptuous.error.ExclusiveInvalid` | دالة |
| `فولبتشوس_خطأ_يميل_ينفاليد` | `voluptuous.error.EmailInvalid` | دالة |
| `فولبتشوس_خطأ_ين_ينفاليد` | `voluptuous.error.InInvalid` | دالة |
| `فولبتشوس_خطأ_ينفاليد` | `voluptuous.error.Invalid` | دالة |
| `فولبتشوس_خطأ_ينفاليد_بريبيند` | `voluptuous.error.Invalid.prepend` | دالة |
| `فولبتشوس_خطأ_ينكلوسيف_ينفاليد` | `voluptuous.error.InclusiveInvalid` | دالة |
| `فولبتشوس_ستشيما_بويلدير_احذف` | `voluptuous.schema_builder.Remove` | دالة |
| `فولبتشوس_ستشيما_بويلدير_افتراضي_فاكتوري` | `voluptuous.schema_builder.default_factory` | دالة |
| `فولبتشوس_ستشيما_بويلدير_ريسيس` | `voluptuous.schema_builder.raises` | دالة |
| `فولبتشوس_ستشيما_بويلدير_ريكويريد` | `voluptuous.schema_builder.Required` | دالة |
| `فولبتشوس_ستشيما_بويلدير_ستشيما` | `voluptuous.schema_builder.Schema` | دالة |
| `فولبتشوس_ستشيما_بويلدير_ستشيما_مدّد` | `voluptuous.schema_builder.Schema.extend` | دالة |
| `فولبتشوس_ستشيما_بويلدير_ستشيما_ينفير` | `voluptuous.schema_builder.Schema.infer` | دالة |
| `فولبتشوس_ستشيما_بويلدير_سيلف` | `voluptuous.schema_builder.Self` | دالة |
| `فولبتشوس_ستشيما_بويلدير_فاليدات` | `voluptuous.schema_builder.validate` | دالة |
| `فولبتشوس_ستشيما_بويلدير_فيرتوال_مسار_كومبونينت` | `voluptuous.schema_builder.VirtualPathComponent` | دالة |
| `فولبتشوس_ستشيما_بويلدير_ماركير` | `voluptuous.schema_builder.Marker` | دالة |
| `فولبتشوس_ستشيما_بويلدير_مسج` | `voluptuous.schema_builder.Msg` | دالة |
| `فولبتشوس_ستشيما_بويلدير_ميساج` | `voluptuous.schema_builder.message` | دالة |
| `فولبتشوس_ستشيما_بويلدير_وبتيونال` | `voluptuous.schema_builder.Optional` | دالة |
| `فولبتشوس_ستشيما_بويلدير_وبجيكت` | `voluptuous.schema_builder.Object` | دالة |
| `فولبتشوس_ستشيما_بويلدير_ونديفينيد` | `voluptuous.schema_builder.Undefined` | دالة |
| `فولبتشوس_ستشيما_بويلدير_يكسترا` | `voluptuous.schema_builder.Extra` | دالة |
| `فولبتشوس_ستشيما_بويلدير_يكسكلوسيف` | `voluptuous.schema_builder.Exclusive` | دالة |
| `فولبتشوس_ستشيما_بويلدير_ينكلوسيف` | `voluptuous.schema_builder.Inclusive` | دالة |
| `فولبتشوس_فاليداتورس_أي` | `voluptuous.validators.Any` | دالة |
| `فولبتشوس_فاليداتورس_اتحاد` | `voluptuous.validators.Union` | دالة |
| `فولبتشوس_فاليداتورس_بولين` | `voluptuous.validators.Boolean` | دالة |
| `فولبتشوس_فاليداتورس_تاريخ` | `voluptuous.validators.Date` | دالة |
| `فولبتشوس_فاليداتورس_تاريخ_ووقت` | `voluptuous.validators.Datetime` | دالة |
| `فولبتشوس_فاليداتورس_تروث` | `voluptuous.validators.truth` | دالة |
| `فولبتشوس_فاليداتورس_رقم` | `voluptuous.validators.Number` | دالة |
| `فولبتشوس_فاليداتورس_ريبلاك` | `voluptuous.validators.Replace` | دالة |
| `فولبتشوس_فاليداتورس_سوم_من` | `voluptuous.validators.SomeOf` | دالة |
| `فولبتشوس_فاليداتورس_طابق` | `voluptuous.validators.Match` | دالة |
| `فولبتشوس_فاليداتورس_طول` | `voluptuous.validators.Length` | دالة |
| `فولبتشوس_فاليداتورس_فريد` | `voluptuous.validators.Unique` | دالة |
| `فولبتشوس_فاليداتورس_فقدن_ورل` | `voluptuous.validators.FqdnUrl` | دالة |
| `فولبتشوس_فاليداتورس_قيّد` | `voluptuous.validators.Clamp` | دالة |
| `فولبتشوس_فاليداتورس_كل` | `voluptuous.validators.All` | دالة |
| `فولبتشوس_فاليداتورس_كويرك` | `voluptuous.validators.Coerce` | دالة |
| `فولبتشوس_فاليداتورس_مدى` | `voluptuous.validators.Range` | دالة |
| `فولبتشوس_فاليداتورس_مسار_يكسيستس` | `voluptuous.validators.PathExists` | دالة |
| `فولبتشوس_فاليداتورس_ميب` | `voluptuous.validators.Maybe` | دالة |
| `فولبتشوس_فاليداتورس_نوت_ين` | `voluptuous.validators.NotIn` | دالة |
| `فولبتشوس_فاليداتورس_هل_خطأ` | `voluptuous.validators.IsFalse` | دالة |
| `فولبتشوس_فاليداتورس_هل_دير` | `voluptuous.validators.IsDir` | دالة |
| `فولبتشوس_فاليداتورس_هل_صحيح` | `voluptuous.validators.IsTrue` | دالة |
| `فولبتشوس_فاليداتورس_هل_ملف` | `voluptuous.validators.IsFile` | دالة |
| `فولبتشوس_فاليداتورس_ورل` | `voluptuous.validators.Url` | دالة |
| `فولبتشوس_فاليداتورس_ونورديريد` | `voluptuous.validators.Unordered` | دالة |
| `فولبتشوس_فاليداتورس_يحتوي` | `voluptuous.validators.Contains` | دالة |
| `فولبتشوس_فاليداتورس_يكساكت_تسلسل` | `voluptuous.validators.ExactSequence` | دالة |
| `فولبتشوس_فاليداتورس_يكوال` | `voluptuous.validators.Equal` | دالة |
| `فولبتشوس_فاليداتورس_يميل` | `voluptuous.validators.Email` | دالة |
| `فولبتشوس_فاليداتورس_ين` | `voluptuous.validators.In` | دالة |
| `فولبتشوس_هومانيز_فاليدات_ويث_هومانيزيد_يرورس` | `voluptuous.humanize.validate_with_humanized_errors` | دالة |
| `فولبتشوس_هومانيز_هومانيز_خطأ` | `voluptuous.humanize.humanize_error` | دالة |
| `فولبتشوس_وتيل_افتراضي_إلى` | `voluptuous.util.DefaultTo` | دالة |
| `فولبتشوس_وتيل_تيتل` | `voluptuous.util.Title` | دالة |
| `فولبتشوس_وتيل_ستريب` | `voluptuous.util.Strip` | دالة |
| `فولبتشوس_وتيل_ضبط` | `voluptuous.util.Set` | دالة |
| `فولبتشوس_وتيل_ضبط_إلى` | `voluptuous.util.SetTo` | دالة |
| `فولبتشوس_وتيل_كابيتاليز` | `voluptuous.util.Capitalize` | دالة |
| `فولبتشوس_وتيل_لوير` | `voluptuous.util.Lower` | دالة |
| `فولبتشوس_وتيل_ليتيرال` | `voluptuous.util.Literal` | دالة |
| `فولبتشوس_وتيل_وبير` | `voluptuous.util.Upper` | دالة |
| `فولبتشوس_ALLOW_EXTRA` | `voluptuous.ALLOW_EXTRA` | ثابت |
| `فولبتشوس_احذف_EXTRA` | `voluptuous.REMOVE_EXTRA` | ثابت |
| `فولبتشوس_بريفينت_EXTRA` | `voluptuous.PREVENT_EXTRA` | ثابت |
| `فولبتشوس_ستشيما_بويلدير_ALLOW_EXTRA` | `voluptuous.schema_builder.ALLOW_EXTRA` | ثابت |
| `فولبتشوس_ستشيما_بويلدير_احذف_EXTRA` | `voluptuous.schema_builder.REMOVE_EXTRA` | ثابت |
| `فولبتشوس_ستشيما_بويلدير_بريفينت_EXTRA` | `voluptuous.schema_builder.PREVENT_EXTRA` | ثابت |
| `فولبتشوس_فاليداتورس_تاريخ_افتراضي_فورمات` | `voluptuous.validators.Date.DEFAULT_FORMAT` | ثابت |
| `فولبتشوس_فاليداتورس_تاريخ_ووقت_افتراضي_فورمات` | `voluptuous.validators.Datetime.DEFAULT_FORMAT` | ثابت |
| `فولبتشوس_هومانيز_MAX_فاليداتيون_ERROR_ITEM_طول` | `voluptuous.humanize.MAX_VALIDATION_ERROR_ITEM_LENGTH` | ثابت |
