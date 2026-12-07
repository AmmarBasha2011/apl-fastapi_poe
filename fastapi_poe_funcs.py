"""مولّد تلقائياً — مكتبة fastapi_poe لـ APL.

مكتبة fastapi_poe للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fastapi_poe، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FASTAPI_POE_FUNCS = {
    "فاستابي_بوي_أساس_بوي_بوت": "fastapi_poe.base.PoeBot",
    "فاستابي_بوي_أساس_بوي_بوت_أدرج_اتاتشمينت_ميساجيس": "fastapi_poe.base.PoeBot.insert_attachment_messages",
    "فاستابي_بوي_أساس_بوي_بوت_اوثوريز_كوست": "fastapi_poe.base.PoeBot.authorize_cost",
    "فاستابي_بوي_أساس_بوي_بوت_بوست_ميساج_اتاتشمينت": "fastapi_poe.base.PoeBot.post_message_attachment",
    "فاستابي_بوي_أساس_بوي_بوت_بيانات_يفينت": "fastapi_poe.base.PoeBot.data_event",
    "فاستابي_بوي_أساس_بوي_بوت_جلب_ريسبونس": "fastapi_poe.base.PoeBot.get_response",
    "فاستابي_بوي_أساس_بوي_بوت_جلب_ريسبونس_ويث_كونتيكست": "fastapi_poe.base.PoeBot.get_response_with_context",
    "فاستابي_بوي_أساس_بوي_بوت_جلب_سيتينجس": "fastapi_poe.base.PoeBot.get_settings",
    "فاستابي_بوي_أساس_بوي_بوت_جلب_سيتينجس_ويث_كونتيكست": "fastapi_poe.base.PoeBot.get_settings_with_context",
    "فاستابي_بوي_أساس_بوي_بوت_خطأ_يفينت": "fastapi_poe.base.PoeBot.error_event",
    "فاستابي_بوي_أساس_بوي_بوت_دون_يفينت": "fastapi_poe.base.PoeBot.done_event",
    "فاستابي_بوي_أساس_بوي_بوت_ريبلاك_ريسبونس_يفينت": "fastapi_poe.base.PoeBot.replace_response_event",
    "فاستابي_بوي_أساس_بوي_بوت_سوجيستيد_ريبلي_يفينت": "fastapi_poe.base.PoeBot.suggested_reply_event",
    "فاستابي_بوي_أساس_بوي_بوت_عند_خطأ": "fastapi_poe.base.PoeBot.on_error",
    "فاستابي_بوي_أساس_بوي_بوت_عند_خطأ_ويث_كونتيكست": "fastapi_poe.base.PoeBot.on_error_with_context",
    "فاستابي_بوي_أساس_بوي_بوت_عند_ريكتيون_ويث_كونتيكست": "fastapi_poe.base.PoeBot.on_reaction_with_context",
    "فاستابي_بوي_أساس_بوي_بوت_عند_فيدباك": "fastapi_poe.base.PoeBot.on_feedback",
    "فاستابي_بوي_أساس_بوي_بوت_عند_فيدباك_ويث_كونتيكست": "fastapi_poe.base.PoeBot.on_feedback_with_context",
    "فاستابي_بوي_أساس_بوي_بوت_كابتور_كوست": "fastapi_poe.base.PoeBot.capture_cost",
    "فاستابي_بوي_أساس_بوي_بوت_كونكات_اتاتشمينت_كونتينت_إلى_ميساج_بودي": "fastapi_poe.base.PoeBot.concat_attachment_content_to_message_body",
    "فاستابي_بوي_أساس_بوي_بوت_ماك_برومبت_اوثور_رول_التيرناتيد": "fastapi_poe.base.PoeBot.make_prompt_author_role_alternated",
    "فاستابي_بوي_أساس_بوي_بوت_ملف_يفينت": "fastapi_poe.base.PoeBot.file_event",
    "فاستابي_بوي_أساس_بوي_بوت_ميتا_يفينت": "fastapi_poe.base.PoeBot.meta_event",
    "فاستابي_بوي_أساس_بوي_بوت_نص_يفينت": "fastapi_poe.base.PoeBot.text_event",
    "فاستابي_بوي_أساس_بوي_بوت_هاندل_ريبورت_خطأ": "fastapi_poe.base.PoeBot.handle_report_error",
    "فاستابي_بوي_أساس_بوي_بوت_هاندل_ريبورت_ريكتيون": "fastapi_poe.base.PoeBot.handle_report_reaction",
    "فاستابي_بوي_أساس_بوي_بوت_هاندل_ريبورت_فيدباك": "fastapi_poe.base.PoeBot.handle_report_feedback",
    "فاستابي_بوي_أساس_بوي_بوت_هاندل_سيتينجس": "fastapi_poe.base.PoeBot.handle_settings",
    "فاستابي_بوي_أساس_بوي_بوت_هاندل_كويري": "fastapi_poe.base.PoeBot.handle_query",
    "فاستابي_بوي_أساس_تسجيل_ميدليوار": "fastapi_poe.base.LoggingMiddleware",
    "فاستابي_بوي_أساس_تسجيل_ميدليوار_ديسباتش": "fastapi_poe.base.LoggingMiddleware.dispatch",
    "فاستابي_بوي_أساس_تسجيل_ميدليوار_ضبط_بودي": "fastapi_poe.base.LoggingMiddleware.set_body",
    "فاستابي_بوي_أساس_جلب_فيلينام_فروم_ورل": "fastapi_poe.base.get_filename_from_url",
    "فاستابي_بوي_أساس_جينيرات_ينلين_ريف": "fastapi_poe.base.generate_inline_ref",
    "فاستابي_بوي_أساس_شغّل": "fastapi_poe.base.run",
    "فاستابي_بوي_أساس_كوست_ريكويست_خطأ": "fastapi_poe.base.CostRequestError",
    "فاستابي_بوي_أساس_ماك_اب": "fastapi_poe.base.make_app",
    "فاستابي_بوي_أساس_هتب_استثناء_هاندلير": "fastapi_poe.base.http_exception_handler",
    "فاستابي_بوي_أساس_ينسوفيسينت_فوند_خطأ": "fastapi_poe.base.InsufficientFundError",
    "فاستابي_بوي_أساس_ينفاليد_باراميتير_خطأ": "fastapi_poe.base.InvalidParameterError",
    "فاستابي_بوي_أنواع_أساس_ريكويست": "fastapi_poe.types.BaseRequest",
    "فاستابي_بوي_أنواع_أسقط_دون": "fastapi_poe.types.DropDown",
    "فاستابي_بوي_أنواع_اتاتشمينت": "fastapi_poe.types.Attachment",
    "فاستابي_بوي_أنواع_اتاتشمينت_هتب_ريسبونس": "fastapi_poe.types.AttachmentHttpResponse",
    "فاستابي_بوي_أنواع_اتاتشمينت_وبلود_ريسبونس": "fastapi_poe.types.AttachmentUploadResponse",
    "فاستابي_بوي_أنواع_اتاتشمينت_وبلود_ريسبونس_فروم_قاموس": "fastapi_poe.types.AttachmentUploadResponse.from_dict",
    "فاستابي_بوي_أنواع_اسبيكت_راتيو": "fastapi_poe.types.AspectRatio",
    "فاستابي_بوي_أنواع_اسبيكت_راتيو_خيار": "fastapi_poe.types.AspectRatioOption",
    "فاستابي_بوي_أنواع_باراميتير_قيمة": "fastapi_poe.types.ParameterValue",
    "فاستابي_بوي_أنواع_باراميتير_كونترولس": "fastapi_poe.types.ParameterControls",
    "فاستابي_بوي_أنواع_باراميتيرس_ديفينيتيون": "fastapi_poe.types.ParametersDefinition",
    "فاستابي_بوي_أنواع_بارتيال_ريسبونس": "fastapi_poe.types.PartialResponse",
    "فاستابي_بوي_أنواع_بارتيال_ريسبونس_فروم_قاموس": "fastapi_poe.types.PartialResponse.from_dict",
    "فاستابي_بوي_أنواع_بروتوكول_ميساج": "fastapi_poe.types.ProtocolMessage",
    "فاستابي_بوي_أنواع_بيانات_ريسبونس": "fastapi_poe.types.DataResponse",
    "فاستابي_بوي_أنواع_تاب": "fastapi_poe.types.Tab",
    "فاستابي_بوي_أنواع_توجل_سويتش": "fastapi_poe.types.ToggleSwitch",
    "فاستابي_بوي_أنواع_تول_استدعاء_ديفينيتيون": "fastapi_poe.types.ToolCallDefinition",
    "فاستابي_بوي_أنواع_تول_استدعاء_ديفينيتيون_فرق": "fastapi_poe.types.ToolCallDefinitionDelta",
    "فاستابي_بوي_أنواع_تول_ديفينيتيون": "fastapi_poe.types.ToolDefinition",
    "فاستابي_بوي_أنواع_تول_نتيجة_ديفينيتيون": "fastapi_poe.types.ToolResultDefinition",
    "فاستابي_بوي_أنواع_خطأ_ريسبونس": "fastapi_poe.types.ErrorResponse",
    "فاستابي_بوي_أنواع_خطأ_ريسبونس_فروم_قاموس": "fastapi_poe.types.ErrorResponse.from_dict",
    "فاستابي_بوي_أنواع_ديفيدير": "fastapi_poe.types.Divider",
    "فاستابي_بوي_أنواع_ريبورت_خطأ_ريكويست": "fastapi_poe.types.ReportErrorRequest",
    "فاستابي_بوي_أنواع_ريبورت_ريكتيون_ريكويست": "fastapi_poe.types.ReportReactionRequest",
    "فاستابي_بوي_أنواع_ريبورت_فيدباك_ريكويست": "fastapi_poe.types.ReportFeedbackRequest",
    "فاستابي_بوي_أنواع_ريكويست_كونتيكست": "fastapi_poe.types.RequestContext",
    "فاستابي_بوي_أنواع_سليدير": "fastapi_poe.types.Slider",
    "فاستابي_بوي_أنواع_سيتينجس_ريسبونس": "fastapi_poe.types.SettingsResponse",
    "فاستابي_بوي_أنواع_سيتينجس_ريكويست": "fastapi_poe.types.SettingsRequest",
    "فاستابي_بوي_أنواع_سيكتيون": "fastapi_poe.types.Section",
    "فاستابي_بوي_أنواع_سيندير": "fastapi_poe.types.Sender",
    "فاستابي_بوي_أنواع_فونكتيون_استدعاء_ديفينيتيون": "fastapi_poe.types.FunctionCallDefinition",
    "فاستابي_بوي_أنواع_فونكتيون_استدعاء_ديفينيتيون_فرق": "fastapi_poe.types.FunctionCallDefinitionDelta",
    "فاستابي_بوي_أنواع_فونكتيون_ديفينيتيون": "fastapi_poe.types.FunctionDefinition",
    "فاستابي_بوي_أنواع_قيمة_اسم_زوج": "fastapi_poe.types.ValueNamePair",
    "فاستابي_بوي_أنواع_كوست_عنصر": "fastapi_poe.types.CostItem",
    "فاستابي_بوي_أنواع_كوست_عنصر_فاليدات_اماونت_هل_صحيح": "fastapi_poe.types.CostItem.validate_amount_is_int",
    "فاستابي_بوي_أنواع_كوستوم_استدعاء_ديفينيتيون": "fastapi_poe.types.CustomCallDefinition",
    "فاستابي_بوي_أنواع_كوستوم_تول_ديفينيتيون": "fastapi_poe.types.CustomToolDefinition",
    "فاستابي_بوي_أنواع_كومباراتور_شرط": "fastapi_poe.types.ComparatorCondition",
    "فاستابي_بوي_أنواع_كونديتيونالي_ريندير_كونترولس": "fastapi_poe.types.ConditionallyRenderControls",
    "فاستابي_بوي_أنواع_كويري_ريكويست": "fastapi_poe.types.QueryRequest",
    "فاستابي_بوي_أنواع_كويري_ريكويست_فروم_قاموس": "fastapi_poe.types.QueryRequest.from_dict",
    "فاستابي_بوي_أنواع_ليتيرال_قيمة": "fastapi_poe.types.LiteralValue",
    "فاستابي_بوي_أنواع_ميتا_ريسبونس": "fastapi_poe.types.MetaResponse",
    "فاستابي_بوي_أنواع_ميساج_ريكتيون": "fastapi_poe.types.MessageReaction",
    "فاستابي_بوي_أنواع_ميساج_فيدباك": "fastapi_poe.types.MessageFeedback",
    "فاستابي_بوي_أنواع_نص_اري": "fastapi_poe.types.TextArea",
    "فاستابي_بوي_أنواع_نص_فيلد": "fastapi_poe.types.TextField",
    "فاستابي_بوي_أنواع_وسير": "fastapi_poe.types.User",
    "فاستابي_بوي_تزامن_وتيلس_شغّل_تزامن": "fastapi_poe.sync_utils.run_sync",
    "فاستابي_بوي_كلينت_اتاتشمينت_وبلود_خطأ": "fastapi_poe.client.AttachmentUploadError",
    "فاستابي_بوي_كلينت_بوت_خطأ": "fastapi_poe.client.BotError",
    "فاستابي_بوي_كلينت_بوت_خطأ_نو_إعادة_محاولة": "fastapi_poe.client.BotErrorNoRetry",
    "فاستابي_بوي_كلينت_تدفق_ريكويست": "fastapi_poe.client.stream_request",
    "فاستابي_بوي_كلينت_تدفق_ريكويست_أساس": "fastapi_poe.client.stream_request_base",
    "فاستابي_بوي_كلينت_تزامن_بوت_سيتينجس": "fastapi_poe.client.sync_bot_settings",
    "فاستابي_بوي_كلينت_جلب_بوت_ريسبونس": "fastapi_poe.client.get_bot_response",
    "فاستابي_بوي_كلينت_جلب_بوت_ريسبونس_تزامن": "fastapi_poe.client.get_bot_response_sync",
    "فاستابي_بوي_كلينت_جلب_فينال_ريسبونس": "fastapi_poe.client.get_final_response",
    "فاستابي_بوي_كلينت_وبلود_ملف": "fastapi_poe.client.upload_file",
    "فاستابي_بوي_كلينت_وبلود_ملف_تزامن": "fastapi_poe.client.upload_file_sync",
    "فاستابي_بوي_كلينت_ينفاليد_بوت_سيتينجس": "fastapi_poe.client.InvalidBotSettings",
}

FASTAPI_POE_CONSTS = {
    "فاستابي_بوي_أساس_IMAGE_فيسيون_اتاتشمينت_تيمبلات": "fastapi_poe.base.IMAGE_VISION_ATTACHMENT_TEMPLATE",
    "فاستابي_بوي_أساس_POE_API_ويبسيرفير_BASE_URL": "fastapi_poe.base.POE_API_WEBSERVER_BASE_URL",
    "فاستابي_بوي_أساس_TEXT_اتاتشمينت_تيمبلات": "fastapi_poe.base.TEXT_ATTACHMENT_TEMPLATE",
    "فاستابي_بوي_أساس_URL_اتاتشمينت_تيمبلات": "fastapi_poe.base.URL_ATTACHMENT_TEMPLATE",
    "فاستابي_بوي_أساس_بروتوكول_فيرسيون": "fastapi_poe.base.PROTOCOL_VERSION",
    "فاستابي_بوي_تيمبلاتيس_IMAGE_فيسيون_اتاتشمينت_تيمبلات": "fastapi_poe.templates.IMAGE_VISION_ATTACHMENT_TEMPLATE",
    "فاستابي_بوي_تيمبلاتيس_TEXT_اتاتشمينت_تيمبلات": "fastapi_poe.templates.TEXT_ATTACHMENT_TEMPLATE",
    "فاستابي_بوي_تيمبلاتيس_URL_اتاتشمينت_تيمبلات": "fastapi_poe.templates.URL_ATTACHMENT_TEMPLATE",
    "فاستابي_بوي_كلينت_MAX_EVENT_COUNT": "fastapi_poe.client.MAX_EVENT_COUNT",
    "فاستابي_بوي_كلينت_بروتوكول_فيرسيون": "fastapi_poe.client.PROTOCOL_VERSION",
    "فاستابي_بوي_كلينت_ميساج_طول_LIMIT": "fastapi_poe.client.MESSAGE_LENGTH_LIMIT",
    "فاستابي_بوي_كلينت_يدينتيفير_طول": "fastapi_poe.client.IDENTIFIER_LENGTH",
}

IMPORT_MODULES = ['fastapi_poe', 'fastapi_poe.base', 'fastapi_poe.client', 'fastapi_poe.sync_utils', 'fastapi_poe.templates', 'fastapi_poe.types']
IMPORT_CHECK = r"(?<![\w.])(?:fastapi_poe)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FASTAPI_POE_HELP = [
    "# fastapi_poe - مكتبة fastapi_poe للغة APL",
]

_FASTAPI_POE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fastapi_poe_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FASTAPI_POE_CONSTS:
        return FASTAPI_POE_CONSTS[word]
    if word in FASTAPI_POE_FUNCS:
        return FASTAPI_POE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FASTAPI_POE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FASTAPI_POE_TOKEN.sub(_fastapi_poe_replace, text)
