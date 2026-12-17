"""مولّد تلقائياً — مكتبة pysafebrowsing لـ APL.

مكتبة pysafebrowsing للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pysafebrowsing، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSAFEBROWSING_FUNCS = {
    "بيسافيبروسينج_ابي_تشونكس": "pysafebrowsing.api.chunks",
    "بيسافيبروسينج_ابي_ساف_بروسينج": "pysafebrowsing.api.SafeBrowsing",
    "بيسافيبروسينج_ابي_ساف_بروسينج_استثناء": "pysafebrowsing.api.SafeBrowsingException",
    "بيسافيبروسينج_ابي_ساف_بروسينج_بيرميسيون_دينيد": "pysafebrowsing.api.SafeBrowsingPermissionDenied",
    "بيسافيبروسينج_ابي_ساف_بروسينج_لوكوب_ورل": "pysafebrowsing.api.SafeBrowsing.lookup_url",
    "بيسافيبروسينج_ابي_ساف_بروسينج_لوكوب_ورلس": "pysafebrowsing.api.SafeBrowsing.lookup_urls",
    "بيسافيبروسينج_ابي_ساف_بروسينج_ويرد_خطأ": "pysafebrowsing.api.SafeBrowsingWeirdError",
    "بيسافيبروسينج_ابي_ساف_بروسينج_ينفاليد_ابي_مفتاح": "pysafebrowsing.api.SafeBrowsingInvalidApiKey",
    "بيسافيبروسينج_كلي_تشونكس": "pysafebrowsing.cli.chunks",
    "بيسافيبروسينج_كلي_مين": "pysafebrowsing.cli.main",
}

PYSAFEBROWSING_CONSTS = {
}

IMPORT_MODULES = ['pysafebrowsing', 'pysafebrowsing.api', 'pysafebrowsing.cli']
IMPORT_CHECK = r"(?<![\w.])(?:pysafebrowsing)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSAFEBROWSING_HELP = [
    "# pysafebrowsing - مكتبة pysafebrowsing للغة APL",
]

_PYSAFEBROWSING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pysafebrowsing_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSAFEBROWSING_CONSTS:
        return PYSAFEBROWSING_CONSTS[word]
    if word in PYSAFEBROWSING_FUNCS:
        return PYSAFEBROWSING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSAFEBROWSING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSAFEBROWSING_TOKEN.sub(_pysafebrowsing_replace, text)
