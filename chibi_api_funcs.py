"""مولّد تلقائياً — مكتبة chibi_api لـ APL.

مكتبة chibi_api للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chibi_api، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHIBI_API_FUNCS = {
    "تشيبي_ابي_تشيبي_ابي_تشيبي_ابي": "chibi_api.chibi_api.Chibi_api",
    "تشيبي_ابي_تشيبي_ابي_تشيبي_ينير_ابي": "chibi_api.chibi_api.Chibi_inner_api",
    "تشيبي_ابي_تشيبي_ابي_تشيبي_ينير_ابي_إنشاء": "chibi_api.chibi_api.Chibi_inner_api.create",
    "تشيبي_ابي_تشيبي_ابي_تشيبي_ينير_ابي_احذف": "chibi_api.chibi_api.Chibi_inner_api.delete",
    "تشيبي_ابي_تشيبي_ابي_تشيبي_ينير_ابي_بوت": "chibi_api.chibi_api.Chibi_inner_api.put",
    "تشيبي_ابي_تشيبي_ابي_تشيبي_ينير_ابي_بوست": "chibi_api.chibi_api.Chibi_inner_api.post",
    "تشيبي_ابي_تشيبي_ابي_تشيبي_ينير_ابي_بويلد_فروم_ورل": "chibi_api.chibi_api.Chibi_inner_api.build_from_url",
    "تشيبي_ابي_تشيبي_ابي_تشيبي_ينير_ابي_جلب": "chibi_api.chibi_api.Chibi_inner_api.get",
    "تشيبي_ابي_تشيبي_ابي_تشيبي_ينير_ابي_سولف_ريسبونس": "chibi_api.chibi_api.Chibi_inner_api.solve_response",
}

CHIBI_API_CONSTS = {
}

IMPORT_MODULES = ['chibi_api', 'chibi_api.chibi_api']
IMPORT_CHECK = r"(?<![\w.])(?:chibi_api)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHIBI_API_HELP = [
    "# chibi_api - مكتبة chibi_api للغة APL",
]

_CHIBI_API_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chibi_api_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHIBI_API_CONSTS:
        return CHIBI_API_CONSTS[word]
    if word in CHIBI_API_FUNCS:
        return CHIBI_API_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHIBI_API_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHIBI_API_TOKEN.sub(_chibi_api_replace, text)
