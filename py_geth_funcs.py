"""مولّد تلقائياً — مكتبة py_geth لـ APL.

مكتبة geth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية geth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PY_GETH_FUNCS = {
    "جيث_أنواع_جيث_كوارجس_تيبيد_قاموس": "geth.types.GethKwargsTypedDict",
    "جيث_أنواع_جينيسيس_بيانات_تيبيد_قاموس": "geth.types.GenesisDataTypedDict",
    "جيث_اكاونتس_إنشاء_جديد_اكاونت": "geth.accounts.create_new_account",
    "جيث_اكاونتس_بارس_جيث_اكاونتس": "geth.accounts.parse_geth_accounts",
    "جيث_اكاونتس_جلب_اكاونتس": "geth.accounts.get_accounts",
    "جيث_اكاونتس_ينسور_اكاونت_يكسيستس": "geth.accounts.ensure_account_exists",
    "جيث_بروسيس_أساس_جيث_بروسيس": "geth.process.BaseGethProcess",
    "جيث_بروسيس_أساس_جيث_بروسيس_إيقاف": "geth.process.BaseGethProcess.stop",
    "جيث_بروسيس_أساس_جيث_بروسيس_انتظار_فور_ربك": "geth.process.BaseGethProcess.wait_for_rpc",
    "جيث_بروسيس_أساس_جيث_بروسيس_انتظار_فور_يبك": "geth.process.BaseGethProcess.wait_for_ipc",
    "جيث_بروسيس_أساس_جيث_بروسيس_بدء": "geth.process.BaseGethProcess.start",
    "جيث_بروسيس_تيستنيت_جيث_بروسيس": "geth.process.TestnetGethProcess",
    "جيث_بروسيس_ديف_جيث_بروسيس": "geth.process.DevGethProcess",
    "جيث_بروسيس_سيبوليا_جيث_بروسيس": "geth.process.SepoliaGethProcess",
    "جيث_بروسيس_موديفي_جينيسيس_باسيد_عند_جيث_فيرسيون": "geth.process.modify_genesis_based_on_geth_version",
    "جيث_بروسيس_مينيت_جيث_بروسيس": "geth.process.MainnetGethProcess",
    "جيث_سلسلة_اكتب_جينيسيس_ملف": "geth.chain.write_genesis_file",
    "جيث_سلسلة_جلب_افتراضي_أساس_دير": "geth.chain.get_default_base_dir",
    "جيث_سلسلة_جلب_جينيسيس_ملف_مسار": "geth.chain.get_genesis_file_path",
    "جيث_سلسلة_جلب_سلسلة_بيانات_دير": "geth.chain.get_chain_data_dir",
    "جيث_سلسلة_جلب_سيبوليا_بيانات_دير": "geth.chain.get_sepolia_data_dir",
    "جيث_سلسلة_جلب_ليف_بيانات_دير": "geth.chain.get_live_data_dir",
    "جيث_سلسلة_هل_سيبوليا_سلسلة": "geth.chain.is_sepolia_chain",
    "جيث_سلسلة_هل_ليف_سلسلة": "geth.chain.is_live_chain",
    "جيث_سلسلة_ينيتياليز_سلسلة": "geth.chain.initialize_chain",
    "جيث_غلاف_جلب_أقصى_سوكيت_مسار_طول": "geth.wrapper.get_max_socket_path_length",
    "جيث_غلاف_جلب_جيث_بيناري_مسار": "geth.wrapper.get_geth_binary_path",
    "جيث_غلاف_جيث_غلاف": "geth.wrapper.geth_wrapper",
    "جيث_غلاف_سباون_جيث": "geth.wrapper.spawn_geth",
    "جيث_غلاف_كوماند_بويلدير": "geth.wrapper.CommandBuilder",
    "جيث_غلاف_كوماند_بويلدير_ألحق": "geth.wrapper.CommandBuilder.append",
    "جيث_غلاف_كوماند_بويلدير_مدّد": "geth.wrapper.CommandBuilder.extend",
    "جيث_غلاف_كونستروكت_بوبين_كوماند": "geth.wrapper.construct_popen_command",
    "جيث_غلاف_كونستروكت_تيست_سلسلة_كوارجس": "geth.wrapper.construct_test_chain_kwargs",
    "جيث_ميكسينس_تسجيل_ميكسين": "geth.mixins.LoggingMixin",
    "جيث_ميكسينس_جوينابل_كويوي": "geth.mixins.JoinableQueue",
    "جيث_ميكسينس_جوينابل_كويوي_اربط": "geth.mixins.JoinableQueue.join",
    "جيث_ميكسينس_كونستروكت_لوجير_ملف_مسار": "geth.mixins.construct_logger_file_path",
    "جيث_ميكسينس_ينتيرسيبتيد_ستريمس_ميكسين": "geth.mixins.InterceptedStreamsMixin",
    "جيث_ميكسينس_ينتيرسيبتيد_ستريمس_ميكسين_إيقاف": "geth.mixins.InterceptedStreamsMixin.stop",
    "جيث_ميكسينس_ينتيرسيبتيد_ستريمس_ميكسين_استهلك_ستداوت_كويوي": "geth.mixins.InterceptedStreamsMixin.consume_stdout_queue",
    "جيث_ميكسينس_ينتيرسيبتيد_ستريمس_ميكسين_استهلك_ستدير_كويوي": "geth.mixins.InterceptedStreamsMixin.consume_stderr_queue",
    "جيث_ميكسينس_ينتيرسيبتيد_ستريمس_ميكسين_بدء": "geth.mixins.InterceptedStreamsMixin.start",
    "جيث_ميكسينس_ينتيرسيبتيد_ستريمس_ميكسين_برودوك_ستداوت_كويوي": "geth.mixins.InterceptedStreamsMixin.produce_stdout_queue",
    "جيث_ميكسينس_ينتيرسيبتيد_ستريمس_ميكسين_برودوك_ستدير_كويوي": "geth.mixins.InterceptedStreamsMixin.produce_stderr_queue",
    "جيث_ميكسينس_ينتيرسيبتيد_ستريمس_ميكسين_ريجيستير_ستداوت_رد_نداء": "geth.mixins.InterceptedStreamsMixin.register_stdout_callback",
    "جيث_ميكسينس_ينتيرسيبتيد_ستريمس_ميكسين_ريجيستير_ستدير_رد_نداء": "geth.mixins.InterceptedStreamsMixin.register_stderr_callback",
    "جيث_مين_جلب_جيث_فيرسيون": "geth.main.get_geth_version",
    "جيث_مين_جلب_جيث_فيرسيون_معلومات_نص": "geth.main.get_geth_version_info_string",
    "جيث_وتيلس_بروك_انتظار_فور_بوبين": "geth.utils.proc.wait_for_popen",
    "جيث_وتيلس_بروك_فورمات_خطأ_ميساج": "geth.utils.proc.format_error_message",
    "جيث_وتيلس_بروك_كيل_بروك": "geth.utils.proc.kill_proc",
    "جيث_وتيلس_ثريد_سباون": "geth.utils.thread.spawn",
    "جيث_وتيلس_فاليداتيون_جيث_كوارجس": "geth.utils.validation.GethKwargs",
    "جيث_وتيلس_فاليداتيون_جينيسيس_بيانات": "geth.utils.validation.GenesisData",
    "جيث_وتيلس_فاليداتيون_جينيسيس_بيانات_إعداد": "geth.utils.validation.GenesisDataConfig",
    "جيث_وتيلس_فاليداتيون_جينيسيس_بيانات_إعداد_تشيك_بلوب_ستشيدول_ريكويريد": "geth.utils.validation.GenesisDataConfig.check_blob_schedule_required",
    "جيث_وتيلس_فاليداتيون_فاليدات_جيث_كوارجس": "geth.utils.validation.validate_geth_kwargs",
    "جيث_وتيلس_فاليداتيون_فاليدات_جينيسيس_بيانات": "geth.utils.validation.validate_genesis_data",
    "جيث_وتيلس_فيليسيستيم_احذف_دير_يف_يكسيستس": "geth.utils.filesystem.remove_dir_if_exists",
    "جيث_وتيلس_فيليسيستيم_احذف_ملف_يف_يكسيستس": "geth.utils.filesystem.remove_file_if_exists",
    "جيث_وتيلس_فيليسيستيم_مكدير": "geth.utils.filesystem.mkdir",
    "جيث_وتيلس_فيليسيستيم_هل_سام_مسار": "geth.utils.filesystem.is_same_path",
    "جيث_وتيلس_فيليسيستيم_هل_يكسيكوتابل_افيلابل": "geth.utils.filesystem.is_executable_available",
    "جيث_وتيلس_فيليسيستيم_ينسور_مسار_يكسيستس": "geth.utils.filesystem.ensure_path_exists",
    "جيث_وتيلس_مهلة_مهلة": "geth.utils.timeout.Timeout",
    "جيث_وتيلس_مهلة_مهلة_بدء": "geth.utils.timeout.Timeout.start",
    "جيث_وتيلس_مهلة_مهلة_تشيك": "geth.utils.timeout.Timeout.check",
    "جيث_وتيلس_مهلة_مهلة_كانسيل": "geth.utils.timeout.Timeout.cancel",
    "جيث_وتيلس_نيتوركينج_انتظار_فور_هتب_كونيكتيون": "geth.utils.networking.wait_for_http_connection",
    "جيث_وتيلس_نيتوركينج_جلب_افتح_ب_2_ب_بورت": "geth.utils.networking.get_open_p2p_port",
    "جيث_وتيلس_نيتوركينج_جلب_افتح_بورت": "geth.utils.networking.get_open_port",
    "جيث_وتيلس_نيتوركينج_جلب_يبك_سوكيت": "geth.utils.networking.get_ipc_socket",
    "جيث_وتيلس_نيتوركينج_هل_ب_2_ب_بورت_افتح": "geth.utils.networking.is_p2p_port_open",
    "جيث_وتيلس_نيتوركينج_هل_بورت_افتح": "geth.utils.networking.is_port_open",
    "جيث_وتيلس_ينكودينج_فورك_بايتات": "geth.utils.encoding.force_bytes",
    "جيث_وتيلس_ينكودينج_فورك_نص": "geth.utils.encoding.force_text",
    "جيث_وتيلس_ينكودينج_فورك_وبج_إلى_نص": "geth.utils.encoding.force_obj_to_text",
    "جيث_وتيلس_ينكودينج_هل_نص": "geth.utils.encoding.is_string",
    "جيث_يكسيبتيونس_بي_جيث_OS_خطأ": "geth.exceptions.PyGethOSError",
    "جيث_يكسيبتيونس_بي_جيث_اتريبوت_خطأ": "geth.exceptions.PyGethAttributeError",
    "جيث_يكسيبتيونس_بي_جيث_استثناء": "geth.exceptions.PyGethException",
    "جيث_يكسيبتيونس_بي_جيث_جيث_خطأ": "geth.exceptions.PyGethGethError",
    "جيث_يكسيبتيونس_بي_جيث_قيمة_خطأ": "geth.exceptions.PyGethValueError",
    "جيث_يكسيبتيونس_بي_جيث_مفتاح_خطأ": "geth.exceptions.PyGethKeyError",
    "جيث_يكسيبتيونس_بي_جيث_ملف_نوت_فاوند_خطأ": "geth.exceptions.PyGethFileNotFoundError",
    "جيث_يكسيبتيونس_بي_جيث_نوت_يمبليمينتيد_خطأ": "geth.exceptions.PyGethNotImplementedError",
    "جيث_يكسيبتيونس_بي_جيث_نوع_خطأ": "geth.exceptions.PyGethTypeError",
    "جيث_يكسيبتيونس_جيث_خطأ": "geth.exceptions.GethError",
    "جيث_يكسيبتيونس_فورك_نص_ميب": "geth.exceptions.force_text_maybe",
    "جيث_ينستال_بويلد_فروم_ساورك_كود": "geth.install.build_from_source_code",
    "جيث_ينستال_تشدير": "geth.install.chdir",
    "جيث_ينستال_تشمود_زائد_كس": "geth.install.chmod_plus_x",
    "جيث_ينستال_تشيك_سوبروسيس_استدعاء": "geth.install.check_subprocess_call",
    "جيث_ينستال_تشيك_سوبروسيس_اوتبوت": "geth.install.check_subprocess_output",
    "جيث_ينستال_تشيكاوت_ساورك_كود_ريليس": "geth.install.checkout_source_code_release",
    "جيث_ينستال_جلب_أساس_ينستال_مسار": "geth.install.get_base_install_path",
    "جيث_ينستال_جلب_بلاتفورم": "geth.install.get_platform",
    "جيث_ينستال_جلب_بويلت_يكسيكوتابل_مسار": "geth.install.get_built_executable_path",
    "جيث_ينستال_جلب_بويلد_مسار": "geth.install.get_build_path",
    "جيث_ينستال_جلب_جو_يكسيكوتابل_مسار": "geth.install.get_go_executable_path",
    "جيث_ينستال_جلب_ساورك_كود_ارتشيف_مسار": "geth.install.get_source_code_archive_path",
    "جيث_ينستال_جلب_ساورك_كود_مسار": "geth.install.get_source_code_path",
    "جيث_ينستال_جلب_ساورك_كود_يكستراكت_مسار": "geth.install.get_source_code_extract_path",
    "جيث_ينستال_جلب_يكسيكوتابل_مسار": "geth.install.get_executable_path",
    "جيث_ينستال_دونلود_ساورك_كود_ريليس": "geth.install.download_source_code_release",
    "جيث_ينستال_هل_جو_افيلابل": "geth.install.is_go_available",
    "جيث_ينستال_هل_جيت_افيلابل": "geth.install.is_git_available",
    "جيث_ينستال_هل_يكسيكوتابل_افيلابل": "geth.install.is_executable_available",
    "جيث_ينستال_يكستراكت_ساورك_كود_ريليس": "geth.install.extract_source_code_release",
    "جيث_ينستال_ينستال_جيث": "geth.install.install_geth",
    "جيث_ينستال_ينستال_فروم_ساورك_كود_ريليس": "geth.install.install_from_source_code_release",
    "جيث_ينستال_ينسور_بارينت_دير_يكسيستس": "geth.install.ensure_parent_dir_exists",
    "جيث_ينستال_ينسور_مسار_يكسيستس": "geth.install.ensure_path_exists",
}

PY_GETH_CONSTS = {
    "جيث_غلاف_ALL_APIS": "geth.wrapper.ALL_APIS",
    "جيث_غلاف_افتراضي_باسورد_PATH": "geth.wrapper.DEFAULT_PASSWORD_PATH",
    "جيث_غلاف_بيجيث_DIR": "geth.wrapper.PYGETH_DIR",
    "جيث_ميكسينس_TYPE_تشيكينج": "geth.mixins.TYPE_CHECKING",
    "جيث_مين_فيرسيون_REGEX": "geth.main.VERSION_REGEX",
    "جيث_ينستال_LINUX": "geth.install.LINUX",
    "جيث_ينستال_OSX": "geth.install.OSX",
    "جيث_ينستال_V1_16_0": "geth.install.V1_16_0",
    "جيث_ينستال_V1_16_1": "geth.install.V1_16_1",
    "جيث_ينستال_V1_16_2": "geth.install.V1_16_2",
    "جيث_ينستال_V1_16_3": "geth.install.V1_16_3",
    "جيث_ينستال_V1_16_4": "geth.install.V1_16_4",
    "جيث_ينستال_V1_16_5": "geth.install.V1_16_5",
    "جيث_ينستال_V1_16_6": "geth.install.V1_16_6",
    "جيث_ينستال_V1_16_7": "geth.install.V1_16_7",
    "جيث_ينستال_V1_16_8": "geth.install.V1_16_8",
    "جيث_ينستال_V1_16_9": "geth.install.V1_16_9",
    "جيث_ينستال_V1_17_0": "geth.install.V1_17_0",
    "جيث_ينستال_V1_17_1": "geth.install.V1_17_1",
    "جيث_ينستال_V1_17_2": "geth.install.V1_17_2",
    "جيث_ينستال_دونلود_ساورك_CODE_URI_تيمبلات": "geth.install.DOWNLOAD_SOURCE_CODE_URI_TEMPLATE",
    "جيث_ينستال_ساورك_CODE_GIT_ريبوسيتوري": "geth.install.SOURCE_CODE_GIT_REPOSITORY",
    "جيث_ينستال_نوافذ": "geth.install.WINDOWS",
}

IMPORT_MODULES = ['geth', 'geth.accounts', 'geth.chain', 'geth.exceptions', 'geth.install', 'geth.main', 'geth.mixins', 'geth.process', 'geth.types', 'geth.utils.encoding', 'geth.utils.filesystem', 'geth.utils.networking', 'geth.utils.proc', 'geth.utils.thread', 'geth.utils.timeout', 'geth.utils.validation', 'geth.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:geth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PY_GETH_HELP = [
    "# py_geth - مكتبة geth للغة APL",
]

_PY_GETH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _py_geth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PY_GETH_CONSTS:
        return PY_GETH_CONSTS[word]
    if word in PY_GETH_FUNCS:
        return PY_GETH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PY_GETH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PY_GETH_TOKEN.sub(_py_geth_replace, text)
