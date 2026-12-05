"""مولّد تلقائياً — مكتبة netconf_console2 لـ APL.

مكتبة netconf_console للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية netconf_console، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NETCONF_CONSOLE2_FUNCS = {
    "نيتكونف_كونسول_كومبليتيونس_NC_كومبليتير": "netconf_console.completions.NCCompleter",
    "نيتكونف_كونسول_كومبليتيونس_NC_كومبليتير_كومبليت_كوماند_ارجومينت": "netconf_console.completions.NCCompleter.complete_command_argument",
    "نيتكونف_كونسول_كومبليتيونس_NC_كومبليتير_كومبليت_كوماند_خيارات": "netconf_console.completions.NCCompleter.complete_command_options",
    "نيتكونف_كونسول_كومبليتيونس_NC_كومبليتير_كومبليت_ويث": "netconf_console.completions.NCCompleter.complete_with",
    "نيتكونف_كونسول_كومبليتيونس_NC_كومبليتير_لوكوب_خيار": "netconf_console.completions.NCCompleter.lookup_option",
    "نيتكونف_كونسول_كومبليتيونس_فاليدات_ارج_كومبليتيون": "netconf_console.completions.validate_arg_completion",
    "نيتكونف_كونسول_كومبليتيونس_فيكس_كومبليتيون_ديرنام": "netconf_console.completions.fix_completion_dirname",
    "نيتكونف_كونسول_كومبليتيونس_فيلينام_ارج_كومبليتيون": "netconf_console.completions.filename_arg_completion",
    "نيتكونف_كونسول_كومبليتيونس_كوميت_ارج_كومبليتيون": "netconf_console.completions.commit_arg_completion",
    "نيتكونف_كونسول_كومبليتيونس_نو_ارج_كومبليتيون": "netconf_console.completions.no_arg_completion",
    "نيتكونف_كونسول_نك_ارجبارسير": "netconf_console.ncc.argparser",
    "نيتكونف_كونسول_نك_بارس_يكسبر_ارجس": "netconf_console.ncc.parse_expr_args",
    "نيتكونف_كونسول_نك_بارسير_استثناء": "netconf_console.ncc.ParserException",
    "نيتكونف_كونسول_نك_ريبورت_استثناء": "netconf_console.ncc.report_exception",
    "نيتكونف_كونسول_نك_ساف_بارسير": "netconf_console.ncc.SafeParser",
    "نيتكونف_كونسول_نك_ساف_بارسير_خطأ": "netconf_console.ncc.SafeParser.error",
    "نيتكونف_كونسول_نك_كوماند_خيارات_بارسير": "netconf_console.ncc.command_options_parser",
    "نيتكونف_كونسول_نك_كونيكت": "netconf_console.ncc.connect",
    "نيتكونف_كونسول_نك_كونيكت_اند_بروسيس": "netconf_console.ncc.connect_and_process",
    "نيتكونف_كونسول_نك_مين": "netconf_console.ncc.main",
    "نيتكونف_كونسول_نك_وبيراتيون_ارج_اكتيون": "netconf_console.ncc.OperationArgAction",
    "نيتكونف_كونسول_نك_يكسبريسيون_بارسير": "netconf_console.ncc.expression_parser",
    "نيتكونف_كونسول_نك_يكسبريسيون_وبيراتيون": "netconf_console.ncc.ExpressionOperation",
    "نيتكونف_كونسول_نك_يكسبريسيون_وبيراتيون_ينفوك": "netconf_console.ncc.ExpressionOperation.invoke",
    "نيتكونف_كونسول_نك_ينتيراكتيف_بيانات": "netconf_console.ncc.interactive_data",
    "نيتكونف_كونسول_نك_ينتيراكتيف_وبيراتيونس": "netconf_console.ncc.interactive_operations",
    "نيتكونف_كونسول_نكترانسبورت_SSH_سيسيون": "netconf_console.nctransport.SSHSession",
    "نيتكونف_كونسول_نكترانسبورت_SSH_سيسيون_راو_بروسيسينج": "netconf_console.nctransport.SSHSession.raw_processing",
    "نيتكونف_كونسول_نكترانسبورت_TCP_ترانسبورت": "netconf_console.nctransport.TCPTransport",
    "نيتكونف_كونسول_نكترانسبورت_TCP_ترانسبورت_أغلق": "netconf_console.nctransport.TCPTransport.close",
    "نيتكونف_كونسول_نكترانسبورت_TCP_ترانسبورت_هل_اكتيف": "netconf_console.nctransport.TCPTransport.is_active",
    "نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل": "netconf_console.nctransport.TCPChannel",
    "نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_أغلق": "netconf_console.nctransport.TCPChannel.close",
    "نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_ريكف": "netconf_console.nctransport.TCPChannel.recv",
    "نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_سيند": "netconf_console.nctransport.TCPChannel.send",
    "نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_سيند_ريدي": "netconf_console.nctransport.TCPChannel.send_ready",
    "نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_عطّل": "netconf_console.nctransport.TCPChannel.deactivate",
    "نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_فيلينو": "netconf_console.nctransport.TCPChannel.fileno",
    "نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_هل_اكتيف": "netconf_console.nctransport.TCPChannel.is_active",
    "نيتكونف_كونسول_نكترانسبورت_TCP_سيسيون": "netconf_console.nctransport.TCPSession",
    "نيتكونف_كونسول_نكترانسبورت_TCP_سيسيون_كونيكت": "netconf_console.nctransport.TCPSession.connect",
    "نيتكونف_كونسول_وبيراتيونس_XRPC": "netconf_console.operations.XRPC",
    "نيتكونف_كونسول_وبيراتيونس_XRPC_ريكويست": "netconf_console.operations.XRPC.request",
    "نيتكونف_كونسول_وبيراتيونس_إنشاء": "netconf_console.operations.Create",
    "نيتكونف_كونسول_وبيراتيونس_إنشاء_سوبسكريبتيون": "netconf_console.operations.CreateSubscription",
    "نيتكونف_كونسول_وبيراتيونس_إنشاء_سوبسكريبتيون_بدء_ليستينير": "netconf_console.operations.CreateSubscription.start_listener",
    "نيتكونف_كونسول_وبيراتيونس_إنشاء_سوبسكريبتيون_ينفوك": "netconf_console.operations.CreateSubscription.invoke",
    "نيتكونف_كونسول_وبيراتيونس_إنشاء_موديفي_تارجيت": "netconf_console.operations.Create.modify_target",
    "نيتكونف_كونسول_وبيراتيونس_احذف": "netconf_console.operations.Delete",
    "نيتكونف_كونسول_وبيراتيونس_احذف_موديفي_تارجيت": "netconf_console.operations.Delete.modify_target",
    "نيتكونف_كونسول_وبيراتيونس_اكتيون": "netconf_console.operations.Action",
    "نيتكونف_كونسول_وبيراتيونس_اكتيون_ينفوك": "netconf_console.operations.Action.invoke",
    "نيتكونف_كونسول_وبيراتيونس_انسخ_إعداد": "netconf_console.operations.CopyConfig",
    "نيتكونف_كونسول_وبيراتيونس_انسخ_إعداد_ارج_كومبليتيون": "netconf_console.operations.CopyConfig.arg_completion",
    "نيتكونف_كونسول_وبيراتيونس_انسخ_إعداد_ينفوك": "netconf_console.operations.CopyConfig.invoke",
    "نيتكونف_كونسول_وبيراتيونس_انسخ_رونينج_إلى_ستارتوب": "netconf_console.operations.CopyRunningToStartup",
    "نيتكونف_كونسول_وبيراتيونس_انسخ_رونينج_إلى_ستارتوب_ينفوك": "netconf_console.operations.CopyRunningToStartup.invoke",
    "نيتكونف_كونسول_وبيراتيونس_بيانات_صفّي": "netconf_console.operations.data_filter",
    "نيتكونف_كونسول_وبيراتيونس_تجاهل_تشانجيس": "netconf_console.operations.DiscardChanges",
    "نيتكونف_كونسول_وبيراتيونس_تجاهل_تشانجيس_ينفوك": "netconf_console.operations.DiscardChanges.invoke",
    "نيتكونف_كونسول_وبيراتيونس_جلب": "netconf_console.operations.Get",
    "نيتكونف_كونسول_وبيراتيونس_جلب_إعداد": "netconf_console.operations.GetConfig",
    "نيتكونف_كونسول_وبيراتيونس_جلب_إعداد_ربك": "netconf_console.operations.GetConfigRpc",
    "نيتكونف_كونسول_وبيراتيونس_جلب_إعداد_ربك_ريكويست": "netconf_console.operations.GetConfigRpc.request",
    "نيتكونف_كونسول_وبيراتيونس_جلب_ربك": "netconf_console.operations.GetRpc",
    "نيتكونف_كونسول_وبيراتيونس_جلب_ربك_ريكويست": "netconf_console.operations.GetRpc.request",
    "نيتكونف_كونسول_وبيراتيونس_جلب_ستشيما": "netconf_console.operations.GetSchema",
    "نيتكونف_كونسول_وبيراتيونس_جلب_ستشيما_ينفوك": "netconf_console.operations.GetSchema.invoke",
    "نيتكونف_كونسول_وبيراتيونس_جلب_وبيراتيون": "netconf_console.operations.GetOperation",
    "نيتكونف_كونسول_وبيراتيونس_جلب_وبيراتيون_ينفوك": "netconf_console.operations.GetOperation.invoke",
    "نيتكونف_كونسول_وبيراتيونس_ربك": "netconf_console.operations.Rpc",
    "نيتكونف_كونسول_وبيراتيونس_ربك_ارج_كومبليتيون": "netconf_console.operations.Rpc.arg_completion",
    "نيتكونف_كونسول_وبيراتيونس_ربك_اكتيون": "netconf_console.operations.RpcAction",
    "نيتكونف_كونسول_وبيراتيونس_ربك_اكتيون_ينفوك": "netconf_console.operations.RpcAction.invoke",
    "نيتكونف_كونسول_وبيراتيونس_ربك_ينفوك": "netconf_console.operations.Rpc.invoke",
    "نيتكونف_كونسول_وبيراتيونس_شغّل_ربك_دري": "netconf_console.operations.run_rpc_dry",
    "نيتكونف_كونسول_وبيراتيونس_ضبط": "netconf_console.operations.Set",
    "نيتكونف_كونسول_وبيراتيونس_ضبط_موديفي_تارجيت": "netconf_console.operations.Set.modify_target",
    "نيتكونف_كونسول_وبيراتيونس_فاليدات": "netconf_console.operations.Validate",
    "نيتكونف_كونسول_وبيراتيونس_فاليدات_ارج_كومبليتيون": "netconf_console.operations.Validate.arg_completion",
    "نيتكونف_كونسول_وبيراتيونس_فاليدات_ربك": "netconf_console.operations.ValidateRpc",
    "نيتكونف_كونسول_وبيراتيونس_فاليدات_ربك_ريكويست": "netconf_console.operations.ValidateRpc.request",
    "نيتكونف_كونسول_وبيراتيونس_فاليدات_ينفوك": "netconf_console.operations.Validate.invoke",
    "نيتكونف_كونسول_وبيراتيونس_فيلينام_وبيراتيونس": "netconf_console.operations.FilenameOperations",
    "نيتكونف_كونسول_وبيراتيونس_فيلينام_وبيراتيونس_وبيراتيونس": "netconf_console.operations.FilenameOperations.operations",
    "نيتكونف_كونسول_وبيراتيونس_قفل": "netconf_console.operations.Lock",
    "نيتكونف_كونسول_وبيراتيونس_قفل_ينفوك": "netconf_console.operations.Lock.invoke",
    "نيتكونف_كونسول_وبيراتيونس_كسباث_بارسير": "netconf_console.operations.XpathParser",
    "نيتكونف_كونسول_وبيراتيونس_كسباث_بارسير_بويلد_تري": "netconf_console.operations.XpathParser.build_tree",
    "نيتكونف_كونسول_وبيراتيونس_كسباث_بارسير_بويلد_تري_عند": "netconf_console.operations.XpathParser.build_tree_on",
    "نيتكونف_كونسول_وبيراتيونس_كسباث_بارسير_بويلد_محمول": "netconf_console.operations.XpathParser.build_predicate",
    "نيتكونف_كونسول_وبيراتيونس_كسباث_بارسير_بويلد_نود": "netconf_console.operations.XpathParser.build_node",
    "نيتكونف_كونسول_وبيراتيونس_كوميت": "netconf_console.operations.Commit",
    "نيتكونف_كونسول_وبيراتيونس_كوميت_ارج_كومبليتيون": "netconf_console.operations.Commit.arg_completion",
    "نيتكونف_كونسول_وبيراتيونس_كوميت_ينفوك": "netconf_console.operations.Commit.invoke",
    "نيتكونف_كونسول_وبيراتيونس_كونسول_ديفيك_هاندلير": "netconf_console.operations.ConsoleDeviceHandler",
    "نيتكونف_كونسول_وبيراتيونس_كونسول_ديفيك_هاندلير_أضف_اديتيونال_وبيراتيونس": "netconf_console.operations.ConsoleDeviceHandler.add_additional_operations",
    "نيتكونف_كونسول_وبيراتيونس_كيل_سيسيون": "netconf_console.operations.KillSession",
    "نيتكونف_كونسول_وبيراتيونس_كيل_سيسيون_ينفوك": "netconf_console.operations.KillSession.invoke",
    "نيتكونف_كونسول_وبيراتيونس_مدّد_جلب_نود": "netconf_console.operations.extend_get_node",
    "نيتكونف_كونسول_وبيراتيونس_مسار_يكسبريسيون_استثناء": "netconf_console.operations.PathExpressionException",
    "نيتكونف_كونسول_وبيراتيونس_ملف_ربك": "netconf_console.operations.FileRpc",
    "نيتكونف_كونسول_وبيراتيونس_ملف_ربك_ينفوك": "netconf_console.operations.FileRpc.invoke",
    "نيتكونف_كونسول_وبيراتيونس_موديف_وب": "netconf_console.operations.ModifOp",
    "نيتكونف_كونسول_وبيراتيونس_موديف_وب_ينفوك": "netconf_console.operations.ModifOp.invoke",
    "نيتكونف_كونسول_وبيراتيونس_نسماب": "netconf_console.operations.nsmap",
    "نيتكونف_كونسول_وبيراتيونس_نوتيفيكاتيون_ليستينير": "netconf_console.operations.NotificationListener",
    "نيتكونف_كونسول_وبيراتيونس_نوتيفيكاتيون_ليستينير_رد_نداء": "netconf_console.operations.NotificationListener.callback",
    "نيتكونف_كونسول_وبيراتيونس_نوتيفيكاتيون_ليستينير_يرباك": "netconf_console.operations.NotificationListener.errback",
    "نيتكونف_كونسول_وبيراتيونس_نوم": "netconf_console.operations.Sleep",
    "نيتكونف_كونسول_وبيراتيونس_نوم_ينفوك": "netconf_console.operations.Sleep.invoke",
    "نيتكونف_كونسول_وبيراتيونس_هيلو": "netconf_console.operations.Hello",
    "نيتكونف_كونسول_وبيراتيونس_هيلو_ينفوك": "netconf_console.operations.Hello.invoke",
    "نيتكونف_كونسول_وبيراتيونس_وبيراتيون": "netconf_console.operations.Operation",
    "نيتكونف_كونسول_وبيراتيونس_وبيراتيون_ارج_كومبليتيون": "netconf_console.operations.Operation.arg_completion",
    "نيتكونف_كونسول_وبيراتيونس_وبيراتيون_ينفوك": "netconf_console.operations.Operation.invoke",
    "نيتكونف_كونسول_وبيراتيونس_ونلوك": "netconf_console.operations.Unlock",
    "نيتكونف_كونسول_وبيراتيونس_ونلوك_ينفوك": "netconf_console.operations.Unlock.invoke",
    "نيتكونف_كونسول_وبيراتيونس_يديت_إعداد": "netconf_console.operations.EditConfig",
    "نيتكونف_كونسول_وبيراتيونس_يديت_إعداد_1": "netconf_console.operations.EditConfig1",
    "نيتكونف_كونسول_وبيراتيونس_يديت_إعداد_1_ارج_كومبليتيون": "netconf_console.operations.EditConfig1.arg_completion",
    "نيتكونف_كونسول_وبيراتيونس_يديت_إعداد_1_ينفوك": "netconf_console.operations.EditConfig1.invoke",
    "نيتكونف_كونسول_وبيراتيونس_يديت_إعداد_ارج_كومبليتيون": "netconf_console.operations.EditConfig.arg_completion",
    "نيتكونف_كونسول_وبيراتيونس_يديت_إعداد_ينفوك": "netconf_console.operations.EditConfig.invoke",
    "نيتكونف_كونسول_وبيراتيونس_يكسيكوت_ربك": "netconf_console.operations.ExecuteRpc",
    "نيتكونف_كونسول_وبيراتيونس_يكسيكوت_ربك_ريكويست": "netconf_console.operations.ExecuteRpc.request",
}

NETCONF_CONSOLE2_CONSTS = {
    "نيتكونف_كونسول_وبيراتيونس_IETF_NACM_NS": "netconf_console.operations.IETF_NACM_NS",
    "نيتكونف_كونسول_وبيراتيونس_TAILF_AAA_NS": "netconf_console.operations.TAILF_AAA_NS",
    "نيتكونف_كونسول_وبيراتيونس_ديفاولتس_NS": "netconf_console.operations.DEFAULTS_NS",
    "نيتكونف_كونسول_وبيراتيونس_نوتيفيكاتيون_NS": "netconf_console.operations.NOTIFICATION_NS",
    "نيتكونف_كونسول_وبيراتيونس_يناكتيف_NS": "netconf_console.operations.INACTIVE_NS",
}

IMPORT_MODULES = ['netconf_console', 'netconf_console.completions', 'netconf_console.ncc', 'netconf_console.nctransport', 'netconf_console.operations']
IMPORT_CHECK = r"(?<![\w.])(?:netconf_console)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NETCONF_CONSOLE2_HELP = [
    "# netconf_console2 - مكتبة netconf_console للغة APL",
]

_NETCONF_CONSOLE2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _netconf_console2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NETCONF_CONSOLE2_CONSTS:
        return NETCONF_CONSOLE2_CONSTS[word]
    if word in NETCONF_CONSOLE2_FUNCS:
        return NETCONF_CONSOLE2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NETCONF_CONSOLE2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NETCONF_CONSOLE2_TOKEN.sub(_netconf_console2_replace, text)
