"""مولّد تلقائياً — مكتبة nose_htmloutput لـ APL.

مكتبة nose_htmloutput للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nose_htmloutput، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NOSE_HTMLOUTPUT_FUNCS = {
    "باي_موجة_ثالثة_جمّع": "nose_htmloutput.Group",
    "باي_موجة_ثالثة_نيك_كلاسنام": "nose_htmloutput.nice_classname",
    "باي_موجة_ثالثة_هتمل_اوتبوت": "nose_htmloutput.HtmlOutput",
    "باي_موجة_ثالثة_هتمل_اوتبوت_أضف_خطأ": "nose_htmloutput.HtmlOutput.addError",
    "باي_موجة_ثالثة_هتمل_اوتبوت_أضف_سوكسيس": "nose_htmloutput.HtmlOutput.addSuccess",
    "باي_موجة_ثالثة_هتمل_اوتبوت_أضف_فيلور": "nose_htmloutput.HtmlOutput.addFailure",
    "باي_موجة_ثالثة_هتمل_اوتبوت_خيارات": "nose_htmloutput.HtmlOutput.options",
    "باي_موجة_ثالثة_هتمل_اوتبوت_ريبورت": "nose_htmloutput.HtmlOutput.report",
    "باي_موجة_ثالثة_هتمل_اوتبوت_كونفيجور": "nose_htmloutput.HtmlOutput.configure",
    "باي_موجة_ثالثة_يد_قسّم": "nose_htmloutput.id_split",
    "باي_موجة_ثالثة_يكسك_ميساج": "nose_htmloutput.exc_message",
}

NOSE_HTMLOUTPUT_CONSTS = {
}

IMPORT_MODULES = ['nose_htmloutput']
IMPORT_CHECK = r"(?<![\w.])(?:nose_htmloutput)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NOSE_HTMLOUTPUT_HELP = [
    "# nose_htmloutput - مكتبة nose_htmloutput للغة APL",
]

_NOSE_HTMLOUTPUT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nose_htmloutput_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NOSE_HTMLOUTPUT_CONSTS:
        return NOSE_HTMLOUTPUT_CONSTS[word]
    if word in NOSE_HTMLOUTPUT_FUNCS:
        return NOSE_HTMLOUTPUT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NOSE_HTMLOUTPUT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NOSE_HTMLOUTPUT_TOKEN.sub(_nose_htmloutput_replace, text)
