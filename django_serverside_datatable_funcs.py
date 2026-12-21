"""مولّد تلقائياً — مكتبة django_serverside_datatable لـ APL.

مكتبة django_serverside_datatable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_serverside_datatable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_SERVERSIDE_DATATABLE_FUNCS = {
    "جانجو_سيرفر_سايد_داتا_تيبل_داتاتابل_بيانات_تابليس_سيرفير": "django_serverside_datatable.datatable.DataTablesServer",
    "جانجو_سيرفر_سايد_داتا_تيبل_داتاتابل_بيانات_تابليس_سيرفير_اوتبوت_نتيجة": "django_serverside_datatable.datatable.DataTablesServer.output_result",
    "جانجو_سيرفر_سايد_داتا_تيبل_داتاتابل_بيانات_تابليس_سيرفير_باجينج": "django_serverside_datatable.datatable.DataTablesServer.paging",
    "جانجو_سيرفر_سايد_داتا_تيبل_داتاتابل_بيانات_تابليس_سيرفير_سورتينج": "django_serverside_datatable.datatable.DataTablesServer.sorting",
    "جانجو_سيرفر_سايد_داتا_تيبل_داتاتابل_بيانات_تابليس_سيرفير_شغّل_كويريس": "django_serverside_datatable.datatable.DataTablesServer.run_queries",
    "جانجو_سيرفر_سايد_داتا_تيبل_داتاتابل_بيانات_تابليس_سيرفير_فيلتيرينج": "django_serverside_datatable.datatable.DataTablesServer.filtering",
    "جانجو_سيرفر_سايد_داتا_تيبل_عروض_سيرفير_سيد_داتاتابل_عرض": "django_serverside_datatable.views.ServerSideDatatableView",
    "جانجو_سيرفر_سايد_داتا_تيبل_عروض_سيرفير_سيد_داتاتابل_عرض_جلب": "django_serverside_datatable.views.ServerSideDatatableView.get",
    "جانجو_سيرفر_سايد_داتا_تيبل_عروض_سيرفير_سيد_داتاتابل_عرض_جلب_كويريسيت": "django_serverside_datatable.views.ServerSideDatatableView.get_queryset",
}

DJANGO_SERVERSIDE_DATATABLE_CONSTS = {
}

IMPORT_MODULES = ['django_serverside_datatable', 'django_serverside_datatable.datatable', 'django_serverside_datatable.views']
IMPORT_CHECK = r"(?<![\w.])(?:django_serverside_datatable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_SERVERSIDE_DATATABLE_HELP = [
    "# django_serverside_datatable - مكتبة django_serverside_datatable للغة APL",
]

_DJANGO_SERVERSIDE_DATATABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_serverside_datatable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_SERVERSIDE_DATATABLE_CONSTS:
        return DJANGO_SERVERSIDE_DATATABLE_CONSTS[word]
    if word in DJANGO_SERVERSIDE_DATATABLE_FUNCS:
        return DJANGO_SERVERSIDE_DATATABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_SERVERSIDE_DATATABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_SERVERSIDE_DATATABLE_TOKEN.sub(_django_serverside_datatable_replace, text)
