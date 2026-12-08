"""مولّد تلقائياً — مكتبة gemfyi لـ APL.

مكتبة gemfyi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gemfyi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GEMFYI_FUNCS = {
    "جيمفي_ابي_جيم_FYI": "gemfyi.api.GemFYI",
    "جيمفي_ابي_جيم_FYI_أغلق": "gemfyi.api.GemFYI.close",
    "جيمفي_ابي_جيم_FYI_جلب_تيرم": "gemfyi.api.GemFYI.get_term",
    "جيمفي_ابي_جيم_FYI_جلب_جلوساري_كاتيجوري": "gemfyi.api.GemFYI.get_glossary_category",
    "جيمفي_ابي_جيم_FYI_جلب_جويد": "gemfyi.api.GemFYI.get_guide",
    "جيمفي_ابي_جيم_FYI_جلب_جويد_سيري": "gemfyi.api.GemFYI.get_guide_sery",
    "جيمفي_ابي_جيم_FYI_جلب_جيم": "gemfyi.api.GemFYI.get_gem",
    "جيمفي_ابي_جيم_FYI_جلب_فاق": "gemfyi.api.GemFYI.get_faq",
    "جيمفي_ابي_جيم_FYI_جلب_كاتيجوري": "gemfyi.api.GemFYI.get_category",
    "جيمفي_ابي_جيم_FYI_جلب_كومباريسون": "gemfyi.api.GemFYI.get_comparison",
    "جيمفي_ابي_جيم_FYI_جلب_وريجين": "gemfyi.api.GemFYI.get_origin",
    "جيمفي_ابي_جيم_FYI_سيرتش": "gemfyi.api.GemFYI.search",
    "جيمفي_ابي_جيم_FYI_قائمة_جلوساري": "gemfyi.api.GemFYI.list_glossary",
    "جيمفي_ابي_جيم_FYI_قائمة_جلوساري_كاتيجوريس": "gemfyi.api.GemFYI.list_glossary_categories",
    "جيمفي_ابي_جيم_FYI_قائمة_جويد_سيريس": "gemfyi.api.GemFYI.list_guide_series",
    "جيمفي_ابي_جيم_FYI_قائمة_جويديس": "gemfyi.api.GemFYI.list_guides",
    "جيمفي_ابي_جيم_FYI_قائمة_جيمس": "gemfyi.api.GemFYI.list_gems",
    "جيمفي_ابي_جيم_FYI_قائمة_فاقس": "gemfyi.api.GemFYI.list_faqs",
    "جيمفي_ابي_جيم_FYI_قائمة_كاتيجوريس": "gemfyi.api.GemFYI.list_categories",
    "جيمفي_ابي_جيم_FYI_قائمة_كومباريسونس": "gemfyi.api.GemFYI.list_comparisons",
    "جيمفي_ابي_جيم_FYI_قائمة_وريجينس": "gemfyi.api.GemFYI.list_origins",
    "جيمفي_كلي_سيرتش": "gemfyi.cli.search",
}

GEMFYI_CONSTS = {
}

IMPORT_MODULES = ['gemfyi', 'gemfyi.api', 'gemfyi.cli']
IMPORT_CHECK = r"(?<![\w.])(?:gemfyi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GEMFYI_HELP = [
    "# gemfyi - مكتبة gemfyi للغة APL",
]

_GEMFYI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gemfyi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GEMFYI_CONSTS:
        return GEMFYI_CONSTS[word]
    if word in GEMFYI_FUNCS:
        return GEMFYI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GEMFYI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GEMFYI_TOKEN.sub(_gemfyi_replace, text)
