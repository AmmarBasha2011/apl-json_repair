Last updated: 2026-12-10

# مكتبة json_repair للغة APL

مكتبة json_repair للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `json_repair`.

## التثبيت

```
عمار مكتبة تحميل json_repair
```

أو من داخل مشروعك:

```apl
استورد json_repair
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `json_repair`، فلازم تكون متسطبة:

```
pip install json_repair
```

## الكلمات اللي بتضيفها

**80 عنصراً عربياً** (الدوال: 68، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جسون_ريبير_بارس_اري_بارس_اري` | `json_repair.parse_array.parse_array` | دالة |
| `جسون_ريبير_بارس_رقم_بارس_رقم` | `json_repair.parse_number.parse_number` | دالة |
| `جسون_ريبير_بارس_كومينت_بارس_كومينت` | `json_repair.parse_comment.parse_comment` | دالة |
| `جسون_ريبير_بارس_كومينت_سكيب_كومينت` | `json_repair.parse_comment.skip_comment` | دالة |
| `جسون_ريبير_بارس_نص_بارس_نص` | `json_repair.parse_string.parse_string` | دالة |
| `جسون_ريبير_بارس_نص_نص_بارس_حالة` | `json_repair.parse_string.StringParseState` | دالة |
| `جسون_ريبير_بارس_نص_هيلبيرس_بارس_بولين_ور_نول_بارس_بولين_ور_نول` | `json_repair.parse_string_helpers.parse_boolean_or_null.parse_boolean_or_null` | دالة |
| `جسون_ريبير_بارس_نص_هيلبيرس_بارس_جسون_لم_بلوك_بارس_جسون_لم_بلوك` | `json_repair.parse_string_helpers.parse_json_llm_block.parse_json_llm_block` | دالة |
| `جسون_ريبير_بارس_نص_هيلبيرس_وبجيكت_قيمة_كونتيكست_حدّث_ينلين_كونتينير_ستاك` | `json_repair.parse_string_helpers.object_value_context.update_inline_container_stack` | دالة |
| `جسون_ريبير_بارس_نص_هيلبيرس_وبجيكت_قيمة_كونتيكست_كلاسيفي_وبجيكت_قيمة_فاصلة` | `json_repair.parse_string_helpers.object_value_context.classify_object_value_comma` | دالة |
| `جسون_ريبير_بارس_وبجيكت_بارس_وبجيكت` | `json_repair.parse_object.parse_object` | دالة |
| `جسون_ريبير_بارسير_بارينثيسيزيد_بارينثيسيزيد_هل_يكسبليسيت_صف` | `json_repair.parser_parenthesized.parenthesized_is_explicit_tuple` | دالة |
| `جسون_ريبير_بارسير_بارينثيسيزيد_توب_ليفيل_بارينثيسيزيد_كان_بدء_قيمة` | `json_repair.parser_parenthesized.top_level_parenthesized_can_start_value` | دالة |
| `جسون_ريبير_بارسير_ستشيما_اري_ستشيما_إعداد` | `json_repair.parser_schema.ArraySchemaConfig` | دالة |
| `جسون_ريبير_بارسير_ستشيما_اري_ستشيما_إعداد_2` | `json_repair.parser_schema.array_schema_config` | دالة |
| `جسون_ريبير_بارسير_ستشيما_ريسولف_بارسير_اري_ستشيما` | `json_repair.parser_schema.resolve_parser_array_schema` | دالة |
| `جسون_ريبير_بارسير_ستشيما_ريسولف_بارسير_وبجيكت_ستشيما` | `json_repair.parser_schema.resolve_parser_object_schema` | دالة |
| `جسون_ريبير_بارسير_ستشيما_صف_عنصر_ستشيما` | `json_repair.parser_schema.tuple_item_schema` | دالة |
| `جسون_ريبير_بارسير_ستشيما_وبجيكت_ستشيما_إعداد` | `json_repair.parser_schema.ObjectSchemaConfig` | دالة |
| `جسون_ريبير_بارسير_ستشيما_وبجيكت_ستشيما_إعداد_2` | `json_repair.parser_schema.object_schema_config` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير` | `json_repair.json_parser.JSONParser` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس` | `json_repair.json_parser.JSONParser.parse` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_اري` | `json_repair.json_parser.JSONParser.parse_array` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_بارينثيسيزيد` | `json_repair.json_parser.JSONParser.parse_parenthesized` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_جسون` | `json_repair.json_parser.JSONParser.parse_json` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_رقم` | `json_repair.json_parser.JSONParser.parse_number` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_كومينت` | `json_repair.json_parser.JSONParser.parse_comment` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_نص` | `json_repair.json_parser.JSONParser.parse_string` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_وبجيكت` | `json_repair.json_parser.JSONParser.parse_object` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_بارس_ويث_ستشيما` | `json_repair.json_parser.JSONParser.parse_with_schema` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_بارينثيسيزيد_هل_يكسبليسيت_صف` | `json_repair.json_parser.JSONParser.parenthesized_is_explicit_tuple` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_توب_ليفيل_بارينثيسيزيد_كان_بدء_قيمة` | `json_repair.json_parser.JSONParser.top_level_parenthesized_can_start_value` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_جلب_حرف_عند` | `json_repair.json_parser.JSONParser.get_char_at` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_سكرول_وهيتيسباسيس` | `json_repair.json_parser.JSONParser.scroll_whitespaces` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_سكيب_إلى_تشاراكتير` | `json_repair.json_parser.JSONParser.skip_to_character` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_سكيب_وهيتيسباسيس` | `json_repair.json_parser.JSONParser.skip_whitespaces` | دالة |
| `جسون_ريبير_جسون_بارسير_JSON_بارسير_سكيب_وهيتيسباك_اند_كومينتس` | `json_repair.json_parser.JSONParser.skip_whitespace_and_comments` | دالة |
| `جسون_ريبير_جسون_ريبير_حمّل` | `json_repair.json_repair.load` | دالة |
| `جسون_ريبير_جسون_ريبير_ريبير_جسون` | `json_repair.json_repair.repair_json` | دالة |
| `جسون_ريبير_جسون_ريبير_فروم_ملف` | `json_repair.json_repair.from_file` | دالة |
| `جسون_ريبير_جسون_ريبير_كلي` | `json_repair.json_repair.cli` | دالة |
| `جسون_ريبير_جسون_ريبير_لودس` | `json_repair.json_repair.loads` | دالة |
| `جسون_ريبير_ستشيما_ريبير_حمّل_ستشيما_موديل` | `json_repair.schema_repair.load_schema_model` | دالة |
| `جسون_ريبير_ستشيما_ريبير_ستشيما_ديفينيتيون_خطأ` | `json_repair.schema_repair.SchemaDefinitionError` | دالة |
| `جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير` | `json_repair.schema_repair.SchemaRepairer` | دالة |
| `جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير_ريبير_قيمة` | `json_repair.schema_repair.SchemaRepairer.repair_value` | دالة |
| `جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير_ريسولف_ستشيما` | `json_repair.schema_repair.SchemaRepairer.resolve_schema` | دالة |
| `جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير_فاليدات` | `json_repair.schema_repair.SchemaRepairer.validate` | دالة |
| `جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير_هل_اري_ستشيما` | `json_repair.schema_repair.SchemaRepairer.is_array_schema` | دالة |
| `جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير_هل_فاليد` | `json_repair.schema_repair.SchemaRepairer.is_valid` | دالة |
| `جسون_ريبير_ستشيما_ريبير_ستشيما_ريبيرير_هل_وبجيكت_ستشيما` | `json_repair.schema_repair.SchemaRepairer.is_object_schema` | دالة |
| `جسون_ريبير_ستشيما_ريبير_ستشيما_فروم_ينبوت` | `json_repair.schema_repair.schema_from_input` | دالة |
| `جسون_ريبير_ستشيما_ريبير_ستشيما_نوع_خطأ` | `json_repair.schema_repair.SchemaTypeError` | دالة |
| `جسون_ريبير_ستشيما_ريبير_نورماليز_ستشيما_ريبير_نمط` | `json_repair.schema_repair.normalize_schema_repair_mode` | دالة |
| `جسون_ريبير_ستشيما_ريبير_نورماليز_ميسينج_قيم` | `json_repair.schema_repair.normalize_missing_values` | دالة |
| `جسون_ريبير_وتيلس_باتيرن_بروبيرتيس_طابق_باتيرن_بروبيرتيس` | `json_repair.utils.pattern_properties.match_pattern_properties` | دالة |
| `جسون_ريبير_وتيلس_جسون_كونتيكست_جسون_كونتيكست` | `json_repair.utils.json_context.JsonContext` | دالة |
| `جسون_ريبير_وتيلس_جسون_كونتيكست_جسون_كونتيكست_امسح` | `json_repair.utils.json_context.JsonContext.clear` | دالة |
| `جسون_ريبير_وتيلس_جسون_كونتيكست_جسون_كونتيكست_ريسيت` | `json_repair.utils.json_context.JsonContext.reset` | دالة |
| `جسون_ريبير_وتيلس_جسون_كونتيكست_جسون_كونتيكست_ضبط` | `json_repair.utils.json_context.JsonContext.set` | دالة |
| `جسون_ريبير_وتيلس_جسون_كونتيكست_جسون_كونتيكست_ينتير` | `json_repair.utils.json_context.JsonContext.enter` | دالة |
| `جسون_ريبير_وتيلس_جسون_كونتيكست_كونتيكست_قيم` | `json_repair.utils.json_context.ContextValues` | دالة |
| `جسون_ريبير_وتيلس_كونستانتس_ميسينج_قيمة_نوع` | `json_repair.utils.constants.MissingValueType` | دالة |
| `جسون_ريبير_وتيلس_نص_ملف_غلاف_نص_ملف_غلاف` | `json_repair.utils.string_file_wrapper.StringFileWrapper` | دالة |
| `جسون_ريبير_وتيلس_نص_ملف_غلاف_نص_ملف_غلاف_جلب_بوفير` | `json_repair.utils.string_file_wrapper.StringFileWrapper.get_buffer` | دالة |
| `جسون_ريبير_وتيلس_وبجيكت_كومبارير_وبجيكت_كومبارير` | `json_repair.utils.object_comparer.ObjectComparer` | دالة |
| `جسون_ريبير_وتيلس_وبجيكت_كومبارير_وبجيكت_كومبارير_هل_سام_وبجيكت` | `json_repair.utils.object_comparer.ObjectComparer.is_same_object` | دالة |
| `جسون_ريبير_وتيلس_وبجيكت_كومبارير_وبجيكت_كومبارير_هل_ستريكتلي_يمبتي` | `json_repair.utils.object_comparer.ObjectComparer.is_strictly_empty` | دالة |
| `جسون_ريبير_بارس_اري_TYPE_تشيكينج` | `json_repair.parse_array.TYPE_CHECKING` | ثابت |
| `جسون_ريبير_بارس_رقم_TYPE_تشيكينج` | `json_repair.parse_number.TYPE_CHECKING` | ثابت |
| `جسون_ريبير_بارس_كومينت_TYPE_تشيكينج` | `json_repair.parse_comment.TYPE_CHECKING` | ثابت |
| `جسون_ريبير_بارس_نص_LOW_SMART_QUOTE_سينتينيل` | `json_repair.parse_string.LOW_SMART_QUOTE_SENTINEL` | ثابت |
| `جسون_ريبير_بارس_نص_TYPE_تشيكينج` | `json_repair.parse_string.TYPE_CHECKING` | ثابت |
| `جسون_ريبير_بارس_نص_هيلبيرس_بارس_بولين_ور_نول_TYPE_تشيكينج` | `json_repair.parse_string_helpers.parse_boolean_or_null.TYPE_CHECKING` | ثابت |
| `جسون_ريبير_بارس_نص_هيلبيرس_بارس_جسون_لم_بلوك_TYPE_تشيكينج` | `json_repair.parse_string_helpers.parse_json_llm_block.TYPE_CHECKING` | ثابت |
| `جسون_ريبير_بارس_نص_هيلبيرس_وبجيكت_قيمة_كونتيكست_TYPE_تشيكينج` | `json_repair.parse_string_helpers.object_value_context.TYPE_CHECKING` | ثابت |
| `جسون_ريبير_بارس_وبجيكت_TYPE_تشيكينج` | `json_repair.parse_object.TYPE_CHECKING` | ثابت |
| `جسون_ريبير_بارسير_بارينثيسيزيد_TYPE_تشيكينج` | `json_repair.parser_parenthesized.TYPE_CHECKING` | ثابت |
| `جسون_ريبير_بارسير_ستشيما_TYPE_تشيكينج` | `json_repair.parser_schema.TYPE_CHECKING` | ثابت |
| `جسون_ريبير_جسون_بارسير_TYPE_تشيكينج` | `json_repair.json_parser.TYPE_CHECKING` | ثابت |
