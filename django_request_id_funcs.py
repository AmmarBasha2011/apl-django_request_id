"""مولّد تلقائياً — مكتبة django_request_id لـ APL.

مكتبة request_id للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية request_id، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_REQUEST_ID_FUNCS = {
    "ريكويست_يد_ابس_ريكويست_يد_إعداد": "request_id.apps.RequestIdConfig",
    "ريكويست_يد_تسجيل_ريكويست_يد_صفّي": "request_id.logging.RequestIdFilter",
    "ريكويست_يد_تسجيل_ريكويست_يد_صفّي_صفّي": "request_id.logging.RequestIdFilter.filter",
    "ريكويست_يد_تيمبلاتيتاجس_ريكويست_يد_جلب_ريكويست_يد": "request_id.templatetags.request_id.get_request_id",
    "ريكويست_يد_جلب_كورينت_ريكويست_يد": "request_id.get_current_request_id",
    "ريكويست_يد_جينيرات_ريكويست_يد": "request_id.generate_request_id",
    "ريكويست_يد_وسجي_أضف_ريكويست_يد_هيدير_ميدليوار": "request_id.wsgi.AddRequestIdHeaderMiddleware",
}

DJANGO_REQUEST_ID_CONSTS = {
    "ريكويست_يد_ديفاولتس_افتراضي_ريكويست_ID_هيدير_NAME": "request_id.defaults.DEFAULT_REQUEST_ID_HEADER_NAME",
    "ريكويست_يد_وسجي_أضف_ريكويست_يد_هيدير_ميدليوار_هيدير_NAME": "request_id.wsgi.AddRequestIdHeaderMiddleware.HEADER_NAME",
    "ريكويست_يد_وسجي_افتراضي_ريكويست_ID_هيدير_NAME": "request_id.wsgi.DEFAULT_REQUEST_ID_HEADER_NAME",
}

IMPORT_MODULES = ['request_id', 'request_id.apps', 'request_id.defaults', 'request_id.local', 'request_id.logging', 'request_id.templatetags.request_id', 'request_id.wsgi']
IMPORT_CHECK = r"(?<![\w.])(?:request_id)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_REQUEST_ID_HELP = [
    "# django_request_id - مكتبة request_id للغة APL",
]

_DJANGO_REQUEST_ID_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_request_id_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_REQUEST_ID_CONSTS:
        return DJANGO_REQUEST_ID_CONSTS[word]
    if word in DJANGO_REQUEST_ID_FUNCS:
        return DJANGO_REQUEST_ID_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_REQUEST_ID_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_REQUEST_ID_TOKEN.sub(_django_request_id_replace, text)
