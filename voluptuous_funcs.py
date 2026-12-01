"""مولّد تلقائياً — مكتبة voluptuous لـ APL.

التحقق من البيانات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية voluptuous، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VOLUPTUOUS_FUNCS = {
    "فولبتشوس_خطأ_أي_ينفاليد": "voluptuous.error.AnyInvalid",
    "فولبتشوس_خطأ_بولين_ينفاليد": "voluptuous.error.BooleanInvalid",
    "فولبتشوس_خطأ_تاريخ_ووقت_ينفاليد": "voluptuous.error.DatetimeInvalid",
    "فولبتشوس_خطأ_تاريخ_ينفاليد": "voluptuous.error.DateInvalid",
    "فولبتشوس_خطأ_تسلسل_نوع_ينفاليد": "voluptuous.error.SequenceTypeInvalid",
    "فولبتشوس_خطأ_تو_كثير_فاليد": "voluptuous.error.TooManyValid",
    "فولبتشوس_خطأ_خطأ": "voluptuous.error.Error",
    "فولبتشوس_خطأ_خطأ_ينفاليد": "voluptuous.error.FalseInvalid",
    "فولبتشوس_خطأ_دير_ينفاليد": "voluptuous.error.DirInvalid",
    "فولبتشوس_خطأ_ريكويريد_فيلد_ينفاليد": "voluptuous.error.RequiredFieldInvalid",
    "فولبتشوس_خطأ_ستشيما_خطأ": "voluptuous.error.SchemaError",
    "فولبتشوس_خطأ_سكالار_ينفاليد": "voluptuous.error.ScalarInvalid",
    "فولبتشوس_خطأ_صحيح_ينفاليد": "voluptuous.error.TrueInvalid",
    "فولبتشوس_خطأ_طابق_ينفاليد": "voluptuous.error.MatchInvalid",
    "فولبتشوس_خطأ_طول_ينفاليد": "voluptuous.error.LengthInvalid",
    "فولبتشوس_خطأ_قاموس_ينفاليد": "voluptuous.error.DictInvalid",
    "فولبتشوس_خطأ_قيمة_ينفاليد": "voluptuous.error.ValueInvalid",
    "فولبتشوس_خطأ_كل_ينفاليد": "voluptuous.error.AllInvalid",
    "فولبتشوس_خطأ_كويرك_ينفاليد": "voluptuous.error.CoerceInvalid",
    "فولبتشوس_خطأ_ليتيرال_ينفاليد": "voluptuous.error.LiteralInvalid",
    "فولبتشوس_خطأ_مدى_ينفاليد": "voluptuous.error.RangeInvalid",
    "فولبتشوس_خطأ_مسار_ينفاليد": "voluptuous.error.PathInvalid",
    "فولبتشوس_خطأ_ملف_ينفاليد": "voluptuous.error.FileInvalid",
    "فولبتشوس_خطأ_مولتيبل_ينفاليد": "voluptuous.error.MultipleInvalid",
    "فولبتشوس_خطأ_مولتيبل_ينفاليد_أضف": "voluptuous.error.MultipleInvalid.add",
    "فولبتشوس_خطأ_مولتيبل_ينفاليد_بريبيند": "voluptuous.error.MultipleInvalid.prepend",
    "فولبتشوس_خطأ_نوت_ين_ينفاليد": "voluptuous.error.NotInInvalid",
    "فولبتشوس_خطأ_نوت_يناوغ_فاليد": "voluptuous.error.NotEnoughValid",
    "فولبتشوس_خطأ_نوع_ينفاليد": "voluptuous.error.TypeInvalid",
    "فولبتشوس_خطأ_وبجيكت_ينفاليد": "voluptuous.error.ObjectInvalid",
    "فولبتشوس_خطأ_ورل_ينفاليد": "voluptuous.error.UrlInvalid",
    "فولبتشوس_خطأ_يحتوي_ينفاليد": "voluptuous.error.ContainsInvalid",
    "فولبتشوس_خطأ_يكساكت_تسلسل_ينفاليد": "voluptuous.error.ExactSequenceInvalid",
    "فولبتشوس_خطأ_يكسكلوسيف_ينفاليد": "voluptuous.error.ExclusiveInvalid",
    "فولبتشوس_خطأ_يميل_ينفاليد": "voluptuous.error.EmailInvalid",
    "فولبتشوس_خطأ_ين_ينفاليد": "voluptuous.error.InInvalid",
    "فولبتشوس_خطأ_ينفاليد": "voluptuous.error.Invalid",
    "فولبتشوس_خطأ_ينفاليد_بريبيند": "voluptuous.error.Invalid.prepend",
    "فولبتشوس_خطأ_ينكلوسيف_ينفاليد": "voluptuous.error.InclusiveInvalid",
    "فولبتشوس_ستشيما_بويلدير_احذف": "voluptuous.schema_builder.Remove",
    "فولبتشوس_ستشيما_بويلدير_افتراضي_فاكتوري": "voluptuous.schema_builder.default_factory",
    "فولبتشوس_ستشيما_بويلدير_ريسيس": "voluptuous.schema_builder.raises",
    "فولبتشوس_ستشيما_بويلدير_ريكويريد": "voluptuous.schema_builder.Required",
    "فولبتشوس_ستشيما_بويلدير_ستشيما": "voluptuous.schema_builder.Schema",
    "فولبتشوس_ستشيما_بويلدير_ستشيما_مدّد": "voluptuous.schema_builder.Schema.extend",
    "فولبتشوس_ستشيما_بويلدير_ستشيما_ينفير": "voluptuous.schema_builder.Schema.infer",
    "فولبتشوس_ستشيما_بويلدير_سيلف": "voluptuous.schema_builder.Self",
    "فولبتشوس_ستشيما_بويلدير_فاليدات": "voluptuous.schema_builder.validate",
    "فولبتشوس_ستشيما_بويلدير_فيرتوال_مسار_كومبونينت": "voluptuous.schema_builder.VirtualPathComponent",
    "فولبتشوس_ستشيما_بويلدير_ماركير": "voluptuous.schema_builder.Marker",
    "فولبتشوس_ستشيما_بويلدير_مسج": "voluptuous.schema_builder.Msg",
    "فولبتشوس_ستشيما_بويلدير_ميساج": "voluptuous.schema_builder.message",
    "فولبتشوس_ستشيما_بويلدير_وبتيونال": "voluptuous.schema_builder.Optional",
    "فولبتشوس_ستشيما_بويلدير_وبجيكت": "voluptuous.schema_builder.Object",
    "فولبتشوس_ستشيما_بويلدير_ونديفينيد": "voluptuous.schema_builder.Undefined",
    "فولبتشوس_ستشيما_بويلدير_يكسترا": "voluptuous.schema_builder.Extra",
    "فولبتشوس_ستشيما_بويلدير_يكسكلوسيف": "voluptuous.schema_builder.Exclusive",
    "فولبتشوس_ستشيما_بويلدير_ينكلوسيف": "voluptuous.schema_builder.Inclusive",
    "فولبتشوس_فاليداتورس_أي": "voluptuous.validators.Any",
    "فولبتشوس_فاليداتورس_اتحاد": "voluptuous.validators.Union",
    "فولبتشوس_فاليداتورس_بولين": "voluptuous.validators.Boolean",
    "فولبتشوس_فاليداتورس_تاريخ": "voluptuous.validators.Date",
    "فولبتشوس_فاليداتورس_تاريخ_ووقت": "voluptuous.validators.Datetime",
    "فولبتشوس_فاليداتورس_تروث": "voluptuous.validators.truth",
    "فولبتشوس_فاليداتورس_رقم": "voluptuous.validators.Number",
    "فولبتشوس_فاليداتورس_ريبلاك": "voluptuous.validators.Replace",
    "فولبتشوس_فاليداتورس_سوم_من": "voluptuous.validators.SomeOf",
    "فولبتشوس_فاليداتورس_طابق": "voluptuous.validators.Match",
    "فولبتشوس_فاليداتورس_طول": "voluptuous.validators.Length",
    "فولبتشوس_فاليداتورس_فريد": "voluptuous.validators.Unique",
    "فولبتشوس_فاليداتورس_فقدن_ورل": "voluptuous.validators.FqdnUrl",
    "فولبتشوس_فاليداتورس_قيّد": "voluptuous.validators.Clamp",
    "فولبتشوس_فاليداتورس_كل": "voluptuous.validators.All",
    "فولبتشوس_فاليداتورس_كويرك": "voluptuous.validators.Coerce",
    "فولبتشوس_فاليداتورس_مدى": "voluptuous.validators.Range",
    "فولبتشوس_فاليداتورس_مسار_يكسيستس": "voluptuous.validators.PathExists",
    "فولبتشوس_فاليداتورس_ميب": "voluptuous.validators.Maybe",
    "فولبتشوس_فاليداتورس_نوت_ين": "voluptuous.validators.NotIn",
    "فولبتشوس_فاليداتورس_هل_خطأ": "voluptuous.validators.IsFalse",
    "فولبتشوس_فاليداتورس_هل_دير": "voluptuous.validators.IsDir",
    "فولبتشوس_فاليداتورس_هل_صحيح": "voluptuous.validators.IsTrue",
    "فولبتشوس_فاليداتورس_هل_ملف": "voluptuous.validators.IsFile",
    "فولبتشوس_فاليداتورس_ورل": "voluptuous.validators.Url",
    "فولبتشوس_فاليداتورس_ونورديريد": "voluptuous.validators.Unordered",
    "فولبتشوس_فاليداتورس_يحتوي": "voluptuous.validators.Contains",
    "فولبتشوس_فاليداتورس_يكساكت_تسلسل": "voluptuous.validators.ExactSequence",
    "فولبتشوس_فاليداتورس_يكوال": "voluptuous.validators.Equal",
    "فولبتشوس_فاليداتورس_يميل": "voluptuous.validators.Email",
    "فولبتشوس_فاليداتورس_ين": "voluptuous.validators.In",
    "فولبتشوس_هومانيز_فاليدات_ويث_هومانيزيد_يرورس": "voluptuous.humanize.validate_with_humanized_errors",
    "فولبتشوس_هومانيز_هومانيز_خطأ": "voluptuous.humanize.humanize_error",
    "فولبتشوس_وتيل_افتراضي_إلى": "voluptuous.util.DefaultTo",
    "فولبتشوس_وتيل_تيتل": "voluptuous.util.Title",
    "فولبتشوس_وتيل_ستريب": "voluptuous.util.Strip",
    "فولبتشوس_وتيل_ضبط": "voluptuous.util.Set",
    "فولبتشوس_وتيل_ضبط_إلى": "voluptuous.util.SetTo",
    "فولبتشوس_وتيل_كابيتاليز": "voluptuous.util.Capitalize",
    "فولبتشوس_وتيل_لوير": "voluptuous.util.Lower",
    "فولبتشوس_وتيل_ليتيرال": "voluptuous.util.Literal",
    "فولبتشوس_وتيل_وبير": "voluptuous.util.Upper",
}

VOLUPTUOUS_CONSTS = {
    "فولبتشوس_ALLOW_EXTRA": "voluptuous.ALLOW_EXTRA",
    "فولبتشوس_احذف_EXTRA": "voluptuous.REMOVE_EXTRA",
    "فولبتشوس_بريفينت_EXTRA": "voluptuous.PREVENT_EXTRA",
    "فولبتشوس_ستشيما_بويلدير_ALLOW_EXTRA": "voluptuous.schema_builder.ALLOW_EXTRA",
    "فولبتشوس_ستشيما_بويلدير_احذف_EXTRA": "voluptuous.schema_builder.REMOVE_EXTRA",
    "فولبتشوس_ستشيما_بويلدير_بريفينت_EXTRA": "voluptuous.schema_builder.PREVENT_EXTRA",
    "فولبتشوس_فاليداتورس_تاريخ_افتراضي_فورمات": "voluptuous.validators.Date.DEFAULT_FORMAT",
    "فولبتشوس_فاليداتورس_تاريخ_ووقت_افتراضي_فورمات": "voluptuous.validators.Datetime.DEFAULT_FORMAT",
    "فولبتشوس_هومانيز_MAX_فاليداتيون_ERROR_ITEM_طول": "voluptuous.humanize.MAX_VALIDATION_ERROR_ITEM_LENGTH",
}

IMPORT_MODULES = ['voluptuous', 'voluptuous.error', 'voluptuous.humanize', 'voluptuous.schema_builder', 'voluptuous.util', 'voluptuous.validators']
IMPORT_CHECK = r"(?<![\w.])(?:voluptuous)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VOLUPTUOUS_HELP = [
    "# voluptuous - التحقق من البيانات",
]

_VOLUPTUOUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _voluptuous_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VOLUPTUOUS_CONSTS:
        return VOLUPTUOUS_CONSTS[word]
    if word in VOLUPTUOUS_FUNCS:
        return VOLUPTUOUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VOLUPTUOUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VOLUPTUOUS_TOKEN.sub(_voluptuous_replace, text)
