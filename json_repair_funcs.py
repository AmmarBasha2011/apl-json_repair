"""مولّد تلقائياً — مكتبة json_repair لـ APL.

مكتبة json_repair للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية json_repair، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JSON_REPAIR_FUNCS = {
    "جسون_ريبير_بارس_اري_بارس_اري": "json_repair.parse_array.parse_array",
    "جسون_ريبير_بارس_رقم_بارس_رقم": "json_repair.parse_number.parse_number",
    "جسون_ريبير_بارس_كومينت_بارس_كومينت": "json_repair.parse_comment.parse_comment",
    "جسون_ريبير_بارس_كومينت_سكيب_كومينت": "json_repair.parse_comment.skip_comment",
    "جسون_ريبير_بارس_نص_بارس_نص": "json_repair.parse_string.parse_string",
    "جسون_ريبير_بارس_نص_نص_بارس_حالة": "json_repair.parse_string.StringParseState",
    "جسون_ريبير_بارس_نص_هيلبيرس_بارس_بولين_ور_نول_بارس_بولين_ور_نول": "json_repair.parse_string_helpers.parse_boolean_or_null.parse_boolean_or_null",
    "جسون_ريبير_بارس_نص_هيلبيرس_بارس_جسون_لم_بلوك_بارس_جسون_لم_بلوك": "json_repair.parse_string_helpers.parse_json_llm_block.parse_json_llm_block",
    "جسون_ريبير_بارس_نص_هيلبيرس_وبجيكت_قيمة_كونتيكست_حدّث_ينلين_كونتينير_ستاك": "json_repair.parse_string_helpers.object_value_context.update_inline_container_stack",
    "جسون_ريبير_بارس_نص_هيلبيرس_وبجيكت_قيمة_كونتيكست_كلاسيفي_وبجيكت_قيمة_فاصلة": "json_repair.parse_string_helpers.object_value_context.classify_object_value_comma",
    "جسون_ريبير_بارس_وبجيكت_بارس_وبجيكت": "json_repair.parse_object.parse_object",
    "جسون_ريبير_بارسير_بارينثيسيزيد_بارينثيسيزيد_هل_يكسبليسيت_صف": "json_repair.parser_parenthesized.parenthesized_is_explicit_tuple",
    "جسون_ريبير_بارسير_بارينثيسيزيد_توب_ليفيل_بارينثيسيزيد_كان_بدء_قيمة": "json_repair.parser_parenthesized.top_level_parenthesized_can_start_value",
    "جسون_ريبير_بارسير_ستشيما_اري_ستشيما_إعداد": "json_repair.parser_schema.ArraySchemaConfig",
    "جسون_ريبير_بارسير_ستشيما_اري_ستشيما_إعداد_2": "json_repair.parser_schema.array_schema_config",
    "جسون_ريبير_بارسير_ستشيما_ريسولف_بارسير_اري_ستشيما": "json_repair.parser_schema.resolve_parser_array_schema",
    "جسون_ريبير_بارسير_ستشيما_ريسولف_بارسير_وبجيكت_ستشيما": "json_repair.parser_schema.resolve_parser_object_schema",
    "جسون_ريبير_بارسير_ستشيما_صف_عنصر_ستشيما": "json_repair.parser_schema.tuple_item_schema",
    "جسون_ريبير_بارسير_ستشيما_وبجيكت_ستشيما_إعداد": "json_repair.parser_schema.ObjectSchemaConfig",
    "جسون_ريبير_بارسير_ستشيما_وبجيكت_ستشيما_إعداد_2": "json_repair.parser_schema.object_schema_config",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير": "json_repair.json_parser.JSONParser",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس": "json_repair.json_parser.JSONParser.parse",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_اري": "json_repair.json_parser.JSONParser.parse_array",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_بارينثيسيزيد": "json_repair.json_parser.JSONParser.parse_parenthesized",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_جسون": "json_repair.json_parser.JSONParser.parse_json",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_رقم": "json_repair.json_parser.JSONParser.parse_number",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_كومينت": "json_repair.json_parser.JSONParser.parse_comment",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_نص": "json_repair.json_parser.JSONParser.parse_string",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_وبجيكت": "json_repair.json_parser.JSONParser.parse_object",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_ويث_ستشيما": "json_repair.json_parser.JSONParser.parse_with_schema",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_بارينثيسيزيد_هل_يكسبليسيت_صف": "json_repair.json_parser.JSONParser.parenthesized_is_explicit_tuple",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_توب_ليفيل_بارينثيسيزيد_كان_بدء_قيمة": "json_repair.json_parser.JSONParser.top_level_parenthesized_can_start_value",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_جلب_حرف_عند": "json_repair.json_parser.JSONParser.get_char_at",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_سكرول_وهيتيسباسيس": "json_repair.json_parser.JSONParser.scroll_whitespaces",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_سكيب_إلى_تشاراكتير": "json_repair.json_parser.JSONParser.skip_to_character",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_سكيب_وهيتيسباسيس": "json_repair.json_parser.JSONParser.skip_whitespaces",
    "جسون_ريبير_جسون_بارسير_JSON_بارسير_سكيب_وهيتيسباك_اند_كومينتس": "json_repair.json_parser.JSONParser.skip_whitespace_and_comments",
    "جسون_ريبير_جسون_ريبير_حمّل": "json_repair.json_repair.load",
    "جسون_ريبير_جسون_ريبير_ريبير_جسون": "json_repair.json_repair.repair_json",
    "جسون_ريبير_جسون_ريبير_فروم_ملف": "json_repair.json_repair.from_file",
    "جسون_ريبير_جسون_ريبير_كلي": "json_repair.json_repair.cli",
    "جسون_ريبير_جسون_ريبير_لودس": "json_repair.json_repair.loads",
    "جسون_ريبير_ستشيما_ريبير_حمّل_ستشيما_موديل": "json_repair.schema_repair.load_schema_model",
    "جسون_ريبير_ستشيما_ريبير_ستشيما_ديفينيتيون_خطأ": "json_repair.schema_repair.SchemaDefinitionError",
    "جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير": "json_repair.schema_repair.SchemaRepairer",
    "جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير_ريبير_قيمة": "json_repair.schema_repair.SchemaRepairer.repair_value",
    "جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير_ريسولف_ستشيما": "json_repair.schema_repair.SchemaRepairer.resolve_schema",
    "جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير_فاليدات": "json_repair.schema_repair.SchemaRepairer.validate",
    "جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير_هل_اري_ستشيما": "json_repair.schema_repair.SchemaRepairer.is_array_schema",
    "جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير_هل_فاليد": "json_repair.schema_repair.SchemaRepairer.is_valid",
    "جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير_هل_وبجيكت_ستشيما": "json_repair.schema_repair.SchemaRepairer.is_object_schema",
    "جسون_ريبير_ستشيما_ريبير_ستشيما_فروم_ينبوت": "json_repair.schema_repair.schema_from_input",
    "جسون_ريبير_ستشيما_ريبير_ستشيما_نوع_خطأ": "json_repair.schema_repair.SchemaTypeError",
    "جسون_ريبير_ستشيما_ريبير_نورماليز_ستشيما_ريبير_نمط": "json_repair.schema_repair.normalize_schema_repair_mode",
    "جسون_ريبير_ستشيما_ريبير_نورماليز_ميسينج_قيم": "json_repair.schema_repair.normalize_missing_values",
    "جسون_ريبير_وتيلس_باتيرن_بروبيرتيس_طابق_باتيرن_بروبيرتيس": "json_repair.utils.pattern_properties.match_pattern_properties",
    "جسون_ريبير_وتيلس_جسون_كونتيكست_جسون_كونتيكست": "json_repair.utils.json_context.JsonContext",
    "جسون_ريبير_وتيلس_جسون_كونتيكست_جسون_كونتيكست_امسح": "json_repair.utils.json_context.JsonContext.clear",
    "جسون_ريبير_وتيلس_جسون_كونتيكست_جسون_كونتيكست_ريسيت": "json_repair.utils.json_context.JsonContext.reset",
    "جسون_ريبير_وتيلس_جسون_كونتيكست_جسون_كونتيكست_ضبط": "json_repair.utils.json_context.JsonContext.set",
    "جسون_ريبير_وتيلس_جسون_كونتيكست_جسون_كونتيكست_ينتير": "json_repair.utils.json_context.JsonContext.enter",
    "جسون_ريبير_وتيلس_جسون_كونتيكست_كونتيكست_قيم": "json_repair.utils.json_context.ContextValues",
    "جسون_ريبير_وتيلس_كونستانتس_ميسينج_قيمة_نوع": "json_repair.utils.constants.MissingValueType",
    "جسون_ريبير_وتيلس_نص_ملف_غلاف_نص_ملف_غلاف": "json_repair.utils.string_file_wrapper.StringFileWrapper",
    "جسون_ريبير_وتيلس_نص_ملف_غلاف_نص_ملف_غلاف_جلب_بوفير": "json_repair.utils.string_file_wrapper.StringFileWrapper.get_buffer",
    "جسون_ريبير_وتيلس_وبجيكت_كومبارير_وبجيكت_كومبارير": "json_repair.utils.object_comparer.ObjectComparer",
    "جسون_ريبير_وتيلس_وبجيكت_كومبارير_وبجيكت_كومبارير_هل_سام_وبجيكت": "json_repair.utils.object_comparer.ObjectComparer.is_same_object",
    "جسون_ريبير_وتيلس_وبجيكت_كومبارير_وبجيكت_كومبارير_هل_ستريكتلي_يمبتي": "json_repair.utils.object_comparer.ObjectComparer.is_strictly_empty",
}

JSON_REPAIR_CONSTS = {
    "جسون_ريبير_بارس_اري_TYPE_تشيكينج": "json_repair.parse_array.TYPE_CHECKING",
    "جسون_ريبير_بارس_رقم_TYPE_تشيكينج": "json_repair.parse_number.TYPE_CHECKING",
    "جسون_ريبير_بارس_كومينت_TYPE_تشيكينج": "json_repair.parse_comment.TYPE_CHECKING",
    "جسون_ريبير_بارس_نص_LOW_SMART_QUOTE_سينتينيل": "json_repair.parse_string.LOW_SMART_QUOTE_SENTINEL",
    "جسون_ريبير_بارس_نص_TYPE_تشيكينج": "json_repair.parse_string.TYPE_CHECKING",
    "جسون_ريبير_بارس_نص_هيلبيرس_بارس_بولين_ور_نول_TYPE_تشيكينج": "json_repair.parse_string_helpers.parse_boolean_or_null.TYPE_CHECKING",
    "جسون_ريبير_بارس_نص_هيلبيرس_بارس_جسون_لم_بلوك_TYPE_تشيكينج": "json_repair.parse_string_helpers.parse_json_llm_block.TYPE_CHECKING",
    "جسون_ريبير_بارس_نص_هيلبيرس_وبجيكت_قيمة_كونتيكست_TYPE_تشيكينج": "json_repair.parse_string_helpers.object_value_context.TYPE_CHECKING",
    "جسون_ريبير_بارس_وبجيكت_TYPE_تشيكينج": "json_repair.parse_object.TYPE_CHECKING",
    "جسون_ريبير_بارسير_بارينثيسيزيد_TYPE_تشيكينج": "json_repair.parser_parenthesized.TYPE_CHECKING",
    "جسون_ريبير_بارسير_ستشيما_TYPE_تشيكينج": "json_repair.parser_schema.TYPE_CHECKING",
    "جسون_ريبير_جسون_بارسير_TYPE_تشيكينج": "json_repair.json_parser.TYPE_CHECKING",
}

IMPORT_MODULES = ['json_repair', 'json_repair.json_parser', 'json_repair.json_repair', 'json_repair.parse_array', 'json_repair.parse_comment', 'json_repair.parse_number', 'json_repair.parse_object', 'json_repair.parse_string', 'json_repair.parse_string_helpers.object_value_context', 'json_repair.parse_string_helpers.parse_boolean_or_null', 'json_repair.parse_string_helpers.parse_json_llm_block', 'json_repair.parser_parenthesized', 'json_repair.parser_schema', 'json_repair.schema_repair', 'json_repair.utils.constants', 'json_repair.utils.json_context', 'json_repair.utils.object_comparer', 'json_repair.utils.pattern_properties', 'json_repair.utils.string_file_wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:json_repair)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JSON_REPAIR_HELP = [
    "# json_repair - مكتبة json_repair للغة APL",
]

_JSON_REPAIR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _json_repair_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JSON_REPAIR_CONSTS:
        return JSON_REPAIR_CONSTS[word]
    if word in JSON_REPAIR_FUNCS:
        return JSON_REPAIR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JSON_REPAIR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JSON_REPAIR_TOKEN.sub(_json_repair_replace, text)
