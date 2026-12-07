"""مولّد تلقائياً — مكتبة py_runner_base لـ APL.

مكتبة py_runner_base للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية py_runner_base، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_RUNNER_BASE_FUNCS = {
    "بي_رونير_أساس_رونير_أساس_رونير_أساس": "py_runner_base.runner_base.RunnerBase",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_أضف_صحيح_ارج": "py_runner_base.runner_base.RunnerBase.add_int_arg",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_أضف_عشري_ارج": "py_runner_base.runner_base.RunnerBase.add_float_arg",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_أضف_كمد": "py_runner_base.runner_base.RunnerBase.add_cmd",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_أضف_منطقي_ارج": "py_runner_base.runner_base.RunnerBase.add_bool_arg",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_أضف_نص_ارج": "py_runner_base.runner_base.RunnerBase.add_str_arg",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_احذف_كمد": "py_runner_base.runner_base.RunnerBase.delete_cmd",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_جلب_كلي_معلومات": "py_runner_base.runner_base.RunnerBase.get_cli_info",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_ريبورت_ير_مسج": "py_runner_base.runner_base.RunnerBase.report_err_msg",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_ريجيستير": "py_runner_base.runner_base.RunnerBase.register",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_شغّل_كل": "py_runner_base.runner_base.RunnerBase.run_all",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_شغّل_كمد": "py_runner_base.runner_base.RunnerBase.run_cmd",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_نوثينج_تشوسين": "py_runner_base.runner_base.RunnerBase.nothing_chosen",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_هاندل_ونكنون_ارج": "py_runner_base.runner_base.RunnerBase.handle_unknown_arg",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_هل_جيفين": "py_runner_base.runner_base.RunnerBase.is_given",
    "بي_رونير_أساس_رونير_أساس_رونير_أساس_ينيت_رونير_أساس": "py_runner_base.runner_base.RunnerBase.init_runner_base",
    "بي_رونير_أساس_سفك_سينجليتون_سيرفيسيس": "py_runner_base.svc.SingletonServices",
    "بي_رونير_أساس_سفك_سينجليتون_سيرفيسيس_ابورت": "py_runner_base.svc.SingletonServices.abort",
    "بي_رونير_أساس_كمد_طبّق_كمد_طبّق": "py_runner_base.cmd_map.CmdMap",
    "بي_رونير_أساس_كمد_طبّق_كمد_طبّق_أضف_كمد": "py_runner_base.cmd_map.CmdMap.add_cmd",
    "بي_رونير_أساس_كمد_طبّق_كمد_طبّق_برينت_هيلب": "py_runner_base.cmd_map.CmdMap.print_help",
    "بي_رونير_أساس_كمد_طبّق_كمد_طبّق_تشيك_فاليد_كمد": "py_runner_base.cmd_map.CmdMap.check_valid_cmd",
    "بي_رونير_أساس_كمد_طبّق_كمد_طبّق_جلب_بريريقس": "py_runner_base.cmd_map.CmdMap.get_prereqs",
    "بي_رونير_أساس_كمد_طبّق_كمد_طبّق_جلب_فن": "py_runner_base.cmd_map.CmdMap.get_fn",
    "بي_رونير_أساس_كمد_طبّق_كمد_طبّق_مرتب_كمدس": "py_runner_base.cmd_map.CmdMap.sorted_cmds",
    "بي_رونير_أساس_كمد_طبّق_كمد_طبّق_هل_ريجيستيريد": "py_runner_base.cmd_map.CmdMap.is_registered",
    "بي_رونير_أساس_كونستانتس_فيرسيون_كونستانتس_فيرسيون": "py_runner_base.constants_version.ConstantsVersion",
    "بي_رونير_أساس_كونستانتس_كونستانتس": "py_runner_base.constants.Constants",
}

PY_RUNNER_BASE_CONSTS = {
}

IMPORT_MODULES = ['py_runner_base', 'py_runner_base.cmd_map', 'py_runner_base.constants', 'py_runner_base.constants_version', 'py_runner_base.runner_base', 'py_runner_base.svc']
IMPORT_CHECK = r"(?<![\w.])(?:py_runner_base)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_RUNNER_BASE_HELP = [
    "# py_runner_base - مكتبة py_runner_base للغة APL",
]

_PY_RUNNER_BASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_runner_base_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_RUNNER_BASE_CONSTS:
        return PY_RUNNER_BASE_CONSTS[word]
    if word in PY_RUNNER_BASE_FUNCS:
        return PY_RUNNER_BASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_RUNNER_BASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_RUNNER_BASE_TOKEN.sub(_py_runner_base_replace, text)
