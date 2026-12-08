"""مولّد تلقائياً — مكتبة loopsie لـ APL.

مكتبة loopsie للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية loopsie، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOOPSIE_FUNCS = {
    "لوبسي_بارس_دوراتيون": "loopsie.parse_duration",
    "لوبسي_جلب_بيد_مسار": "loopsie.get_pid_path",
    "لوبسي_جلب_سجل_مسار": "loopsie.get_log_path",
    "لوبسي_جلب_كل_لوبس": "loopsie.get_all_loops",
    "لوبسي_جلب_ميتا_مسار": "loopsie.get_meta_path",
    "لوبسي_جينيرات_اسم": "loopsie.generate_name",
    "لوبسي_حمّل_الياسيس": "loopsie.load_aliases",
    "لوبسي_حمّل_ميتا": "loopsie.load_meta",
    "لوبسي_ساف_الياسيس": "loopsie.save_aliases",
    "لوبسي_ساف_ميتا": "loopsie.save_meta",
    "لوبسي_شغّل_لوب": "loopsie.run_loop",
    "لوبسي_كلينوب": "loopsie.cleanup",
    "لوبسي_كمد_الياس": "loopsie.cmd_alias",
    "لوبسي_كمد_شغّل": "loopsie.cmd_run",
    "لوبسي_كمد_كيل": "loopsie.cmd_kill",
    "لوبسي_كمد_لس": "loopsie.cmd_ls",
    "لوبسي_كمد_لوجس": "loopsie.cmd_logs",
    "لوبسي_مين": "loopsie.main",
    "لوبسي_هل_رونينج": "loopsie.is_running",
    "لوبسي_ينسور_دير": "loopsie.ensure_dir",
}

LOOPSIE_CONSTS = {
}

IMPORT_MODULES = ['loopsie']
IMPORT_CHECK = r"(?<![\w.])(?:loopsie)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOOPSIE_HELP = [
    "# loopsie - مكتبة loopsie للغة APL",
]

_LOOPSIE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _loopsie_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOOPSIE_CONSTS:
        return LOOPSIE_CONSTS[word]
    if word in LOOPSIE_FUNCS:
        return LOOPSIE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOOPSIE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOOPSIE_TOKEN.sub(_loopsie_replace, text)
