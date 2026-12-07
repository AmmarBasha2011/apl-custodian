"""مولّد تلقائياً — مكتبة custodian لـ APL.

مكتبة custodian للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية custodian، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CUSTODIAN_FUNCS = {
    "كوستوديان_انسيبل_اكتيونس_جلب_نيستيد_قاموس": "custodian.ansible.actions.get_nested_dict",
    "كوستوديان_انسيبل_اكتيونس_قاموس_اكتيونس": "custodian.ansible.actions.DictActions",
    "كوستوديان_انسيبل_اكتيونس_قاموس_اكتيونس_أضف_إلى_ضبط": "custodian.ansible.actions.DictActions.add_to_set",
    "كوستوديان_انسيبل_اكتيونس_قاموس_اكتيونس_اسحب": "custodian.ansible.actions.DictActions.pop",
    "كوستوديان_انسيبل_اكتيونس_قاموس_اكتيونس_بوش": "custodian.ansible.actions.DictActions.push",
    "كوستوديان_انسيبل_اكتيونس_قاموس_اكتيونس_بوش_كل": "custodian.ansible.actions.DictActions.push_all",
    "كوستوديان_انسيبل_اكتيونس_قاموس_اكتيونس_بول": "custodian.ansible.actions.DictActions.pull",
    "كوستوديان_انسيبل_اكتيونس_قاموس_اكتيونس_بول_كل": "custodian.ansible.actions.DictActions.pull_all",
    "كوستوديان_انسيبل_اكتيونس_قاموس_اكتيونس_رينام": "custodian.ansible.actions.DictActions.rename",
    "كوستوديان_انسيبل_اكتيونس_قاموس_اكتيونس_ضبط": "custodian.ansible.actions.DictActions.set",
    "كوستوديان_انسيبل_اكتيونس_قاموس_اكتيونس_ونسيت": "custodian.ansible.actions.DictActions.unset",
    "كوستوديان_انسيبل_اكتيونس_قاموس_اكتيونس_ينك": "custodian.ansible.actions.DictActions.inc",
    "كوستوديان_انسيبل_اكتيونس_ملف_اكتيونس": "custodian.ansible.actions.FileActions",
    "كوستوديان_انسيبل_اكتيونس_ملف_اكتيونس_ملف_إنشاء": "custodian.ansible.actions.FileActions.file_create",
    "كوستوديان_انسيبل_اكتيونس_ملف_اكتيونس_ملف_احذف": "custodian.ansible.actions.FileActions.file_delete",
    "كوستوديان_انسيبل_اكتيونس_ملف_اكتيونس_ملف_انسخ": "custodian.ansible.actions.FileActions.file_copy",
    "كوستوديان_انسيبل_اكتيونس_ملف_اكتيونس_ملف_موديفي": "custodian.ansible.actions.FileActions.file_modify",
    "كوستوديان_انسيبل_اكتيونس_ملف_اكتيونس_ملف_موف": "custodian.ansible.actions.FileActions.file_move",
    "كوستوديان_انسيبل_ينتيربريتير_مودير": "custodian.ansible.interpreter.Modder",
    "كوستوديان_انسيبل_ينتيربريتير_مودير_موديفي": "custodian.ansible.interpreter.Modder.modify",
    "كوستوديان_انسيبل_ينتيربريتير_مودير_موديفي_وبجيكت": "custodian.ansible.interpreter.Modder.modify_object",
    "كوستوديان_جدفتكس_جوبس_JDF_تكس_جوب": "custodian.jdftx.jobs.JDFTxJob",
    "كوستوديان_جدفتكس_جوبس_JDF_تكس_جوب_بوستبروسيس": "custodian.jdftx.jobs.JDFTxJob.postprocess",
    "كوستوديان_جدفتكس_جوبس_JDF_تكس_جوب_تيرمينات": "custodian.jdftx.jobs.JDFTxJob.terminate",
    "كوستوديان_جدفتكس_جوبس_JDF_تكس_جوب_تيرمينات_بروسيس": "custodian.jdftx.jobs.JDFTxJob.terminate_process",
    "كوستوديان_جدفتكس_جوبس_JDF_تكس_جوب_سيتوب": "custodian.jdftx.jobs.JDFTxJob.setup",
    "كوستوديان_جدفتكس_جوبس_JDF_تكس_جوب_شغّل": "custodian.jdftx.jobs.JDFTxJob.run",
    "كوستوديان_فيف_جوبس_فيف_جوب": "custodian.feff.jobs.FeffJob",
    "كوستوديان_فيف_جوبس_فيف_جوب_بوستبروسيس": "custodian.feff.jobs.FeffJob.postprocess",
    "كوستوديان_فيف_جوبس_فيف_جوب_سيتوب": "custodian.feff.jobs.FeffJob.setup",
    "كوستوديان_فيف_جوبس_فيف_جوب_شغّل": "custodian.feff.jobs.FeffJob.run",
    "كوستوديان_قتشيم_وتيلس_بيرتورب_كورديناتيس": "custodian.qchem.utils.perturb_coordinates",
    "كوستوديان_قتشيم_وتيلس_فيكتور_قائمة_ديف": "custodian.qchem.utils.vector_list_diff",
    "كوستوديان_كلي_كستدن_برينت_يكسامبل": "custodian.cli.cstdn.print_example",
    "كوستوديان_كلي_كستدن_شغّل": "custodian.cli.cstdn.run",
    "كوستوديان_كلي_كستدن_مين": "custodian.cli.cstdn.main",
    "كوستوديان_كوستوديان_أقصى_كوريكتيونس_بير_جوب_خطأ": "custodian.custodian.MaxCorrectionsPerJobError",
    "كوستوديان_كوستوديان_أقصى_كوريكتيونس_بير_هاندلير_خطأ": "custodian.custodian.MaxCorrectionsPerHandlerError",
    "كوستوديان_كوستوديان_أقصى_كوريكتيونس_خطأ": "custodian.custodian.MaxCorrectionsError",
    "كوستوديان_كوستوديان_جوب": "custodian.custodian.Job",
    "كوستوديان_كوستوديان_جوب_بوستبروسيس": "custodian.custodian.Job.postprocess",
    "كوستوديان_كوستوديان_جوب_تيرمينات": "custodian.custodian.Job.terminate",
    "كوستوديان_كوستوديان_جوب_سيتوب": "custodian.custodian.Job.setup",
    "كوستوديان_كوستوديان_جوب_شغّل": "custodian.custodian.Job.run",
    "كوستوديان_كوستوديان_خطأ_هاندلير": "custodian.custodian.ErrorHandler",
    "كوستوديان_كوستوديان_خطأ_هاندلير_تشيك": "custodian.custodian.ErrorHandler.check",
    "كوستوديان_كوستوديان_خطأ_هاندلير_كوريكت": "custodian.custodian.ErrorHandler.correct",
    "كوستوديان_كوستوديان_ريتورن_كود_خطأ": "custodian.custodian.ReturnCodeError",
    "كوستوديان_كوستوديان_فاليداتور": "custodian.custodian.Validator",
    "كوستوديان_كوستوديان_فاليداتور_تشيك": "custodian.custodian.Validator.check",
    "كوستوديان_كوستوديان_فاليداتيون_خطأ": "custodian.custodian.ValidationError",
    "كوستوديان_كوستوديان_كوستوديان": "custodian.custodian.Custodian",
    "كوستوديان_كوستوديان_كوستوديان_خطأ": "custodian.custodian.CustodianError",
    "كوستوديان_كوستوديان_كوستوديان_شغّل": "custodian.custodian.Custodian.run",
    "كوستوديان_كوستوديان_كوستوديان_شغّل_ينتيروبتيد": "custodian.custodian.Custodian.run_interrupted",
    "كوستوديان_كوستوديان_كوستوديان_فروم_سبيك": "custodian.custodian.Custodian.from_spec",
    "كوستوديان_كوستوديان_نون_ريكوفيرابل_خطأ": "custodian.custodian.NonRecoverableError",
    "كوستوديان_لوبستير_جوبس_لوبستير_جوب": "custodian.lobster.jobs.LobsterJob",
    "كوستوديان_لوبستير_جوبس_لوبستير_جوب_بوستبروسيس": "custodian.lobster.jobs.LobsterJob.postprocess",
    "كوستوديان_لوبستير_جوبس_لوبستير_جوب_سيتوب": "custodian.lobster.jobs.LobsterJob.setup",
    "كوستوديان_لوبستير_جوبس_لوبستير_جوب_شغّل": "custodian.lobster.jobs.LobsterJob.run",
    "كوستوديان_نوتشيم_جوبس_نوتشيم_جوب": "custodian.nwchem.jobs.NwchemJob",
    "كوستوديان_نوتشيم_جوبس_نوتشيم_جوب_بوستبروسيس": "custodian.nwchem.jobs.NwchemJob.postprocess",
    "كوستوديان_نوتشيم_جوبس_نوتشيم_جوب_سيتوب": "custodian.nwchem.jobs.NwchemJob.setup",
    "كوستوديان_نوتشيم_جوبس_نوتشيم_جوب_شغّل": "custodian.nwchem.jobs.NwchemJob.run",
    "كوستوديان_وتيلس_باكوب": "custodian.utils.backup",
    "كوستوديان_وتيلس_تراكيد_الأقل_حديثاً_ذاكرة_مؤقتة": "custodian.utils.tracked_lru_cache",
    "كوستوديان_وتيلس_تراكيد_الأقل_حديثاً_ذاكرة_مؤقتة_تراكيد_ذاكرة_مؤقتة_امسح": "custodian.utils.tracked_lru_cache.tracked_cache_clear",
    "كوستوديان_وتيلس_جلب_يكسيكوتيون_هوست_معلومات": "custodian.utils.get_execution_host_info",
}

CUSTODIAN_CONSTS = {
    "كوستوديان_PKG_DIR": "custodian.PKG_DIR",
    "كوستوديان_ROOT": "custodian.ROOT",
    "كوستوديان_كوستوديان_كوستوديان_LOG_FILE": "custodian.custodian.Custodian.LOG_FILE",
    "كوستوديان_وتيلس_TYPE_تشيكينج": "custodian.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['custodian', 'custodian.ansible.actions', 'custodian.ansible.interpreter', 'custodian.cli.cstdn', 'custodian.custodian', 'custodian.feff.jobs', 'custodian.jdftx.jobs', 'custodian.lobster.jobs', 'custodian.nwchem.jobs', 'custodian.qchem.utils', 'custodian.utils']
IMPORT_CHECK = r"(?<![\w.])(?:custodian)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CUSTODIAN_HELP = [
    "# custodian - مكتبة custodian للغة APL",
]

_CUSTODIAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _custodian_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CUSTODIAN_CONSTS:
        return CUSTODIAN_CONSTS[word]
    if word in CUSTODIAN_FUNCS:
        return CUSTODIAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CUSTODIAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CUSTODIAN_TOKEN.sub(_custodian_replace, text)
