"""مولّد تلقائياً — مكتبة annotated_types لـ APL.

مكتبة annotated_types للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية annotated_types، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANNOTATED_TYPES_FUNCS = {
    "انوتاتيد_أنواع_أدنى_طول": "annotated_types.MinLen",
    "انوتاتيد_أنواع_أساس_ميتاداتا": "annotated_types.BaseMetadata",
    "انوتاتيد_أنواع_أقصى_طول": "annotated_types.MaxLen",
    "انوتاتيد_أنواع_تيست_كاسيس_كاس": "annotated_types.test_cases.Case",
    "انوتاتيد_أنواع_تيست_كاسيس_كاسيس": "annotated_types.test_cases.cases",
    "انوتاتيد_أنواع_تيميزون": "annotated_types.Timezone",
    "انوتاتيد_أنواع_جت": "annotated_types.Gt",
    "انوتاتيد_أنواع_جي": "annotated_types.Ge",
    "انوتاتيد_أنواع_سوبورتس_جت": "annotated_types.SupportsGt",
    "انوتاتيد_أنواع_سوبورتس_جي": "annotated_types.SupportsGe",
    "انوتاتيد_أنواع_سوبورتس_ديف": "annotated_types.SupportsDiv",
    "انوتاتيد_أنواع_سوبورتس_لت": "annotated_types.SupportsLt",
    "انوتاتيد_أنواع_سوبورتس_لي": "annotated_types.SupportsLe",
    "انوتاتيد_أنواع_سوبورتس_مود": "annotated_types.SupportsMod",
    "انوتاتيد_أنواع_طول": "annotated_types.Len",
    "انوتاتيد_أنواع_لت": "annotated_types.Lt",
    "انوتاتيد_أنواع_لي": "annotated_types.Le",
    "انوتاتيد_أنواع_مجمّع_ميتاداتا": "annotated_types.GroupedMetadata",
    "انوتاتيد_أنواع_محمول": "annotated_types.Predicate",
    "انوتاتيد_أنواع_مولتيبل_من": "annotated_types.MultipleOf",
    "انوتاتيد_أنواع_نوت": "annotated_types.Not",
    "انوتاتيد_أنواع_ونيت": "annotated_types.Unit",
    "انوتاتيد_أنواع_ينتيرفال": "annotated_types.Interval",
}

ANNOTATED_TYPES_CONSTS = {
    "انوتاتيد_أنواع_TYPE_تشيكينج": "annotated_types.TYPE_CHECKING",
}

IMPORT_MODULES = ['annotated_types', 'annotated_types.test_cases']
IMPORT_CHECK = r"(?<![\w.])(?:annotated_types)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANNOTATED_TYPES_HELP = [
    "# annotated_types - مكتبة annotated_types للغة APL",
]

_ANNOTATED_TYPES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _annotated_types_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANNOTATED_TYPES_CONSTS:
        return ANNOTATED_TYPES_CONSTS[word]
    if word in ANNOTATED_TYPES_FUNCS:
        return ANNOTATED_TYPES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANNOTATED_TYPES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANNOTATED_TYPES_TOKEN.sub(_annotated_types_replace, text)
