Last updated: 2026-12-05

# مكتبة netconf_console2 للغة APL

مكتبة netconf_console للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `netconf_console`.

## التثبيت

```
عمار مكتبة تحميل netconf_console2
```

أو من داخل مشروعك:

```apl
استورد netconf_console
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `netconf_console`، فلازم تكون متسطبة:

```
pip install netconf-console2
```

## الكلمات اللي بتضيفها

**131 عنصراً عربياً** (الدوال: 126، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نيتكونف_كونسول_كومبليتيونس_NC_كومبليتير` | `netconf_console.completions.NCCompleter` | دالة |
| `نيتكونف_كونسول_كومبليتيونس_NC_كومبليتير_كومبليت_كوماند_ارجومينت` | `netconf_console.completions.NCCompleter.complete_command_argument` | دالة |
| `نيتكونف_كونسول_كومبليتيونس_NC_كومبليتير_كومبليت_كوماند_خيارات` | `netconf_console.completions.NCCompleter.complete_command_options` | دالة |
| `نيتكونف_كونسول_كومبليتيونس_NC_كومبليتير_كومبليت_ويث` | `netconf_console.completions.NCCompleter.complete_with` | دالة |
| `نيتكونف_كونسول_كومبليتيونس_NC_كومبليتير_لوكوب_خيار` | `netconf_console.completions.NCCompleter.lookup_option` | دالة |
| `نيتكونف_كونسول_كومبليتيونس_فاليدات_ارج_كومبليتيون` | `netconf_console.completions.validate_arg_completion` | دالة |
| `نيتكونف_كونسول_كومبليتيونس_فيكس_كومبليتيون_ديرنام` | `netconf_console.completions.fix_completion_dirname` | دالة |
| `نيتكونف_كونسول_كومبليتيونس_فيلينام_ارج_كومبليتيون` | `netconf_console.completions.filename_arg_completion` | دالة |
| `نيتكونف_كونسول_كومبليتيونس_كوميت_ارج_كومبليتيون` | `netconf_console.completions.commit_arg_completion` | دالة |
| `نيتكونف_كونسول_كومبليتيونس_نو_ارج_كومبليتيون` | `netconf_console.completions.no_arg_completion` | دالة |
| `نيتكونف_كونسول_نك_ارجبارسير` | `netconf_console.ncc.argparser` | دالة |
| `نيتكونف_كونسول_نك_بارس_يكسبر_ارجس` | `netconf_console.ncc.parse_expr_args` | دالة |
| `نيتكونف_كونسول_نك_بارسير_استثناء` | `netconf_console.ncc.ParserException` | دالة |
| `نيتكونف_كونسول_نك_ريبورت_استثناء` | `netconf_console.ncc.report_exception` | دالة |
| `نيتكونف_كونسول_نك_ساف_بارسير` | `netconf_console.ncc.SafeParser` | دالة |
| `نيتكونف_كونسول_نك_ساف_بارسير_خطأ` | `netconf_console.ncc.SafeParser.error` | دالة |
| `نيتكونف_كونسول_نك_كوماند_خيارات_بارسير` | `netconf_console.ncc.command_options_parser` | دالة |
| `نيتكونف_كونسول_نك_كونيكت` | `netconf_console.ncc.connect` | دالة |
| `نيتكونف_كونسول_نك_كونيكت_اند_بروسيس` | `netconf_console.ncc.connect_and_process` | دالة |
| `نيتكونف_كونسول_نك_مين` | `netconf_console.ncc.main` | دالة |
| `نيتكونف_كونسول_نك_وبيراتيون_ارج_اكتيون` | `netconf_console.ncc.OperationArgAction` | دالة |
| `نيتكونف_كونسول_نك_يكسبريسيون_بارسير` | `netconf_console.ncc.expression_parser` | دالة |
| `نيتكونف_كونسول_نك_يكسبريسيون_وبيراتيون` | `netconf_console.ncc.ExpressionOperation` | دالة |
| `نيتكونف_كونسول_نك_يكسبريسيون_وبيراتيون_ينفوك` | `netconf_console.ncc.ExpressionOperation.invoke` | دالة |
| `نيتكونف_كونسول_نك_ينتيراكتيف_بيانات` | `netconf_console.ncc.interactive_data` | دالة |
| `نيتكونف_كونسول_نك_ينتيراكتيف_وبيراتيونس` | `netconf_console.ncc.interactive_operations` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_SSH_سيسيون` | `netconf_console.nctransport.SSHSession` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_SSH_سيسيون_راو_بروسيسينج` | `netconf_console.nctransport.SSHSession.raw_processing` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_ترانسبورت` | `netconf_console.nctransport.TCPTransport` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_ترانسبورت_أغلق` | `netconf_console.nctransport.TCPTransport.close` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_ترانسبورت_هل_اكتيف` | `netconf_console.nctransport.TCPTransport.is_active` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل` | `netconf_console.nctransport.TCPChannel` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_أغلق` | `netconf_console.nctransport.TCPChannel.close` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_ريكف` | `netconf_console.nctransport.TCPChannel.recv` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_سيند` | `netconf_console.nctransport.TCPChannel.send` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_سيند_ريدي` | `netconf_console.nctransport.TCPChannel.send_ready` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_عطّل` | `netconf_console.nctransport.TCPChannel.deactivate` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_فيلينو` | `netconf_console.nctransport.TCPChannel.fileno` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_تشانيل_هل_اكتيف` | `netconf_console.nctransport.TCPChannel.is_active` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_سيسيون` | `netconf_console.nctransport.TCPSession` | دالة |
| `نيتكونف_كونسول_نكترانسبورت_TCP_سيسيون_كونيكت` | `netconf_console.nctransport.TCPSession.connect` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_XRPC` | `netconf_console.operations.XRPC` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_XRPC_ريكويست` | `netconf_console.operations.XRPC.request` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_إنشاء` | `netconf_console.operations.Create` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_إنشاء_سوبسكريبتيون` | `netconf_console.operations.CreateSubscription` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_إنشاء_سوبسكريبتيون_بدء_ليستينير` | `netconf_console.operations.CreateSubscription.start_listener` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_إنشاء_سوبسكريبتيون_ينفوك` | `netconf_console.operations.CreateSubscription.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_إنشاء_موديفي_تارجيت` | `netconf_console.operations.Create.modify_target` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_احذف` | `netconf_console.operations.Delete` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_احذف_موديفي_تارجيت` | `netconf_console.operations.Delete.modify_target` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_اكتيون` | `netconf_console.operations.Action` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_اكتيون_ينفوك` | `netconf_console.operations.Action.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_انسخ_إعداد` | `netconf_console.operations.CopyConfig` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_انسخ_إعداد_ارج_كومبليتيون` | `netconf_console.operations.CopyConfig.arg_completion` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_انسخ_إعداد_ينفوك` | `netconf_console.operations.CopyConfig.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_انسخ_رونينج_إلى_ستارتوب` | `netconf_console.operations.CopyRunningToStartup` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_انسخ_رونينج_إلى_ستارتوب_ينفوك` | `netconf_console.operations.CopyRunningToStartup.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_بيانات_صفّي` | `netconf_console.operations.data_filter` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_تجاهل_تشانجيس` | `netconf_console.operations.DiscardChanges` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_تجاهل_تشانجيس_ينفوك` | `netconf_console.operations.DiscardChanges.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_جلب` | `netconf_console.operations.Get` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_جلب_إعداد` | `netconf_console.operations.GetConfig` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_جلب_إعداد_ربك` | `netconf_console.operations.GetConfigRpc` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_جلب_إعداد_ربك_ريكويست` | `netconf_console.operations.GetConfigRpc.request` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_جلب_ربك` | `netconf_console.operations.GetRpc` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_جلب_ربك_ريكويست` | `netconf_console.operations.GetRpc.request` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_جلب_ستشيما` | `netconf_console.operations.GetSchema` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_جلب_ستشيما_ينفوك` | `netconf_console.operations.GetSchema.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_جلب_وبيراتيون` | `netconf_console.operations.GetOperation` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_جلب_وبيراتيون_ينفوك` | `netconf_console.operations.GetOperation.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_ربك` | `netconf_console.operations.Rpc` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_ربك_ارج_كومبليتيون` | `netconf_console.operations.Rpc.arg_completion` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_ربك_اكتيون` | `netconf_console.operations.RpcAction` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_ربك_اكتيون_ينفوك` | `netconf_console.operations.RpcAction.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_ربك_ينفوك` | `netconf_console.operations.Rpc.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_شغّل_ربك_دري` | `netconf_console.operations.run_rpc_dry` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_ضبط` | `netconf_console.operations.Set` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_ضبط_موديفي_تارجيت` | `netconf_console.operations.Set.modify_target` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_فاليدات` | `netconf_console.operations.Validate` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_فاليدات_ارج_كومبليتيون` | `netconf_console.operations.Validate.arg_completion` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_فاليدات_ربك` | `netconf_console.operations.ValidateRpc` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_فاليدات_ربك_ريكويست` | `netconf_console.operations.ValidateRpc.request` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_فاليدات_ينفوك` | `netconf_console.operations.Validate.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_فيلينام_وبيراتيونس` | `netconf_console.operations.FilenameOperations` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_فيلينام_وبيراتيونس_وبيراتيونس` | `netconf_console.operations.FilenameOperations.operations` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_قفل` | `netconf_console.operations.Lock` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_قفل_ينفوك` | `netconf_console.operations.Lock.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_كسباث_بارسير` | `netconf_console.operations.XpathParser` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_كسباث_بارسير_بويلد_تري` | `netconf_console.operations.XpathParser.build_tree` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_كسباث_بارسير_بويلد_تري_عند` | `netconf_console.operations.XpathParser.build_tree_on` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_كسباث_بارسير_بويلد_محمول` | `netconf_console.operations.XpathParser.build_predicate` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_كسباث_بارسير_بويلد_نود` | `netconf_console.operations.XpathParser.build_node` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_كوميت` | `netconf_console.operations.Commit` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_كوميت_ارج_كومبليتيون` | `netconf_console.operations.Commit.arg_completion` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_كوميت_ينفوك` | `netconf_console.operations.Commit.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_كونسول_ديفيك_هاندلير` | `netconf_console.operations.ConsoleDeviceHandler` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_كونسول_ديفيك_هاندلير_أضف_اديتيونال_وبيراتيونس` | `netconf_console.operations.ConsoleDeviceHandler.add_additional_operations` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_كيل_سيسيون` | `netconf_console.operations.KillSession` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_كيل_سيسيون_ينفوك` | `netconf_console.operations.KillSession.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_مدّد_جلب_نود` | `netconf_console.operations.extend_get_node` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_مسار_يكسبريسيون_استثناء` | `netconf_console.operations.PathExpressionException` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_ملف_ربك` | `netconf_console.operations.FileRpc` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_ملف_ربك_ينفوك` | `netconf_console.operations.FileRpc.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_موديف_وب` | `netconf_console.operations.ModifOp` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_موديف_وب_ينفوك` | `netconf_console.operations.ModifOp.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_نسماب` | `netconf_console.operations.nsmap` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_نوتيفيكاتيون_ليستينير` | `netconf_console.operations.NotificationListener` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_نوتيفيكاتيون_ليستينير_رد_نداء` | `netconf_console.operations.NotificationListener.callback` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_نوتيفيكاتيون_ليستينير_يرباك` | `netconf_console.operations.NotificationListener.errback` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_نوم` | `netconf_console.operations.Sleep` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_نوم_ينفوك` | `netconf_console.operations.Sleep.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_هيلو` | `netconf_console.operations.Hello` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_هيلو_ينفوك` | `netconf_console.operations.Hello.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_وبيراتيون` | `netconf_console.operations.Operation` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_وبيراتيون_ارج_كومبليتيون` | `netconf_console.operations.Operation.arg_completion` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_وبيراتيون_ينفوك` | `netconf_console.operations.Operation.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_ونلوك` | `netconf_console.operations.Unlock` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_ونلوك_ينفوك` | `netconf_console.operations.Unlock.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_يديت_إعداد` | `netconf_console.operations.EditConfig` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_يديت_إعداد_1` | `netconf_console.operations.EditConfig1` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_يديت_إعداد_1_ارج_كومبليتيون` | `netconf_console.operations.EditConfig1.arg_completion` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_يديت_إعداد_1_ينفوك` | `netconf_console.operations.EditConfig1.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_يديت_إعداد_ارج_كومبليتيون` | `netconf_console.operations.EditConfig.arg_completion` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_يديت_إعداد_ينفوك` | `netconf_console.operations.EditConfig.invoke` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_يكسيكوت_ربك` | `netconf_console.operations.ExecuteRpc` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_يكسيكوت_ربك_ريكويست` | `netconf_console.operations.ExecuteRpc.request` | دالة |
| `نيتكونف_كونسول_وبيراتيونس_IETF_NACM_NS` | `netconf_console.operations.IETF_NACM_NS` | ثابت |
| `نيتكونف_كونسول_وبيراتيونس_TAILF_AAA_NS` | `netconf_console.operations.TAILF_AAA_NS` | ثابت |
| `نيتكونف_كونسول_وبيراتيونس_ديفاولتس_NS` | `netconf_console.operations.DEFAULTS_NS` | ثابت |
| `نيتكونف_كونسول_وبيراتيونس_نوتيفيكاتيون_NS` | `netconf_console.operations.NOTIFICATION_NS` | ثابت |
| `نيتكونف_كونسول_وبيراتيونس_يناكتيف_NS` | `netconf_console.operations.INACTIVE_NS` | ثابت |
