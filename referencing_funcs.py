"""مولّد تلقائياً — مكتبة referencing لـ APL.

مكتبة referencing للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية referencing، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REFERENCING_FUNCS = {
    "ريفيرينسينج_تيبينج_انتشور": "referencing.typing.Anchor",
    "ريفيرينسينج_تيبينج_انتشور_ريسولف": "referencing.typing.Anchor.resolve",
    "ريفيرينسينج_تيبينج_ريتريف": "referencing.typing.Retrieve",
    "ريفيرينسينج_جسونستشيما_ديناميك_انتشور": "referencing.jsonschema.DynamicAnchor",
    "ريفيرينسينج_جسونستشيما_ديناميك_انتشور_ريسولف": "referencing.jsonschema.DynamicAnchor.resolve",
    "ريفيرينسينج_جسونستشيما_سبيسيفيكاتيون_ويث": "referencing.jsonschema.specification_with",
    "ريفيرينسينج_جسونستشيما_لوكوب_ريكورسيف_ريف": "referencing.jsonschema.lookup_recursive_ref",
    "ريفيرينسينج_جسونستشيما_ونكنون_دياليكت": "referencing.jsonschema.UnknownDialect",
    "ريفيرينسينج_ريتريفال_إلى_مخزّن_ريساورك": "referencing.retrieval.to_cached_resource",
    "ريفيرينسينج_يكسيبتيونس_بوينتير_إلى_نوهير": "referencing.exceptions.PointerToNowhere",
    "ريفيرينسينج_يكسيبتيونس_كانوت_ديتيرمين_سبيسيفيكاتيون": "referencing.exceptions.CannotDetermineSpecification",
    "ريفيرينسينج_يكسيبتيونس_نو_سوتش_انتشور": "referencing.exceptions.NoSuchAnchor",
    "ريفيرينسينج_يكسيبتيونس_نو_سوتش_ريساورك": "referencing.exceptions.NoSuchResource",
    "ريفيرينسينج_يكسيبتيونس_نو_ينتيرنال_ID": "referencing.exceptions.NoInternalID",
    "ريفيرينسينج_يكسيبتيونس_ونريتريفابل": "referencing.exceptions.Unretrievable",
    "ريفيرينسينج_يكسيبتيونس_ونريسولفابل": "referencing.exceptions.Unresolvable",
    "ريفيرينسينج_يكسيبتيونس_ينفاليد_انتشور": "referencing.exceptions.InvalidAnchor",
}

REFERENCING_CONSTS = {
    "ريفيرينسينج_تيبينج_TYPE_تشيكينج": "referencing.typing.TYPE_CHECKING",
    "ريفيرينسينج_ريتريفال_TYPE_تشيكينج": "referencing.retrieval.TYPE_CHECKING",
    "ريفيرينسينج_يكسيبتيونس_TYPE_تشيكينج": "referencing.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['referencing', 'referencing.exceptions', 'referencing.jsonschema', 'referencing.retrieval', 'referencing.typing']
IMPORT_CHECK = r"(?<![\w.])(?:referencing)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REFERENCING_HELP = [
    "# referencing - مكتبة referencing للغة APL",
]

_REFERENCING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _referencing_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REFERENCING_CONSTS:
        return REFERENCING_CONSTS[word]
    if word in REFERENCING_FUNCS:
        return REFERENCING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REFERENCING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REFERENCING_TOKEN.sub(_referencing_replace, text)
