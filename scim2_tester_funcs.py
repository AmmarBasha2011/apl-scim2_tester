"""مولّد تلقائياً — مكتبة scim2_tester لـ APL.

مكتبة scim2_tester للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية scim2_tester، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SCIM2_TESTER_FUNCS = {
    "سيم_2_تيستير_تشيكير_تشيك_سيرفير": "scim2_tester.checker.check_server",
    "سيم_2_تيستير_تشيكير_تكرار_تشيك_سيرفير": "scim2_tester.checker.iter_check_server",
    "سيم_2_تيستير_تشيكيرس_باتش_أضف_تشيك_أضف_اتريبوت": "scim2_tester.checkers.patch_add.check_add_attribute",
    "سيم_2_تيستير_تشيكيرس_باتش_احذف_تشيك_احذف_اتريبوت": "scim2_tester.checkers.patch_remove.check_remove_attribute",
    "سيم_2_تيستير_تشيكيرس_باتش_احذف_تشيك_احذف_ريكويريد_اتريبوت": "scim2_tester.checkers.patch_remove.check_remove_required_attribute",
    "سيم_2_تيستير_تشيكيرس_باتش_ريبلاك_تشيك_ريبلاك_اتريبوت": "scim2_tester.checkers.patch_replace.check_replace_attribute",
    "سيم_2_تيستير_تشيكيرس_ريساورك_أنواع_اكسيس_ينفاليد_ريساورك_نوع": "scim2_tester.checkers.resource_types.access_invalid_resource_type",
    "سيم_2_تيستير_تشيكيرس_ريساورك_أنواع_ريساورك_أنواع_ستشيما_فاليداتيون": "scim2_tester.checkers.resource_types.resource_types_schema_validation",
    "سيم_2_تيستير_تشيكيرس_ريساورك_أنواع_ريساورك_أنواع_يندبوينت_ميثودس": "scim2_tester.checkers.resource_types.resource_types_endpoint_methods",
    "سيم_2_تيستير_تشيكيرس_ريساورك_أنواع_ريساورك_نوع_حسب_يد_ميثودس": "scim2_tester.checkers.resource_types.resource_type_by_id_methods",
    "سيم_2_تيستير_تشيكيرس_ريساورك_أنواع_كويري_ريساورك_نوع_حسب_يد": "scim2_tester.checkers.resource_types.query_resource_type_by_id",
    "سيم_2_تيستير_تشيكيرس_ريساورك_أنواع_كويري_كل_ريساورك_أنواع": "scim2_tester.checkers.resource_types.query_all_resource_types",
    "سيم_2_تيستير_تشيكيرس_ريساورك_احذف_وبجيكت_ديليتيون": "scim2_tester.checkers.resource_delete.object_deletion",
    "سيم_2_تيستير_تشيكيرس_ريساورك_بوت_وبجيكت_ريبلاسيمينت": "scim2_tester.checkers.resource_put.object_replacement",
    "سيم_2_تيستير_تشيكيرس_ريساورك_بوت_وبجيكت_ريبلاسيمينت_ويث_ينفاليد_سينتاكس": "scim2_tester.checkers.resource_put.object_replacement_with_invalid_syntax",
    "سيم_2_تيستير_تشيكيرس_ريساورك_بوت_وبجيكت_ريبلاسيمينت_ويثاوت_ريكويريد_اتريبوت": "scim2_tester.checkers.resource_put.object_replacement_without_required_attribute",
    "سيم_2_تيستير_تشيكيرس_ريساورك_بوست_وبجيكت_كريتيون": "scim2_tester.checkers.resource_post.object_creation",
    "سيم_2_تيستير_تشيكيرس_ريساورك_بوست_وبجيكت_كريتيون_ويث_ينفاليد_سينتاكس": "scim2_tester.checkers.resource_post.object_creation_with_invalid_syntax",
    "سيم_2_تيستير_تشيكيرس_ريساورك_بوست_وبجيكت_كريتيون_ويثاوت_ريكويريد_اتريبوت": "scim2_tester.checkers.resource_post.object_creation_without_required_attribute",
    "سيم_2_تيستير_تشيكيرس_ريساورك_جلب_وبجيكت_كويري": "scim2_tester.checkers.resource_get.object_query",
    "سيم_2_تيستير_تشيكيرس_ريساورك_جلب_وبجيكت_كويري_ويثاوت_يد": "scim2_tester.checkers.resource_get.object_query_without_id",
    "سيم_2_تيستير_تشيكيرس_ريساورك_ريساورك_نوع_تيستس": "scim2_tester.checkers.resource.resource_type_tests",
    "سيم_2_تيستير_تشيكيرس_ريساورك_كويري_اتريبوتيس_سيرتش_ويث_اتريبوتيس": "scim2_tester.checkers.resource_query_attributes.search_with_attributes",
    "سيم_2_تيستير_تشيكيرس_ريساورك_كويري_اتريبوتيس_سيرتش_ويث_يكسكلوديد_اتريبوتيس": "scim2_tester.checkers.resource_query_attributes.search_with_excluded_attributes",
    "سيم_2_تيستير_تشيكيرس_ريساورك_كويري_اتريبوتيس_وبجيكت_قائمة_ويث_اتريبوتيس": "scim2_tester.checkers.resource_query_attributes.object_list_with_attributes",
    "سيم_2_تيستير_تشيكيرس_ريساورك_كويري_اتريبوتيس_وبجيكت_قائمة_ويث_يكسكلوديد_اتريبوتيس": "scim2_tester.checkers.resource_query_attributes.object_list_with_excluded_attributes",
    "سيم_2_تيستير_تشيكيرس_ريساورك_كويري_اتريبوتيس_وبجيكت_كويري_ويث_اتريبوتيس": "scim2_tester.checkers.resource_query_attributes.object_query_with_attributes",
    "سيم_2_تيستير_تشيكيرس_ريساورك_كويري_اتريبوتيس_وبجيكت_كويري_ويث_يكسكلوديد_اتريبوتيس": "scim2_tester.checkers.resource_query_attributes.object_query_with_excluded_attributes",
    "سيم_2_تيستير_تشيكيرس_ستشيماس_اكسيس_ستشيما_حسب_يد": "scim2_tester.checkers.schemas.access_schema_by_id",
    "سيم_2_تيستير_تشيكيرس_ستشيماس_اكسيس_ينفاليد_ستشيما": "scim2_tester.checkers.schemas.access_invalid_schema",
    "سيم_2_تيستير_تشيكيرس_ستشيماس_ستشيما_حسب_يد_ميثودس": "scim2_tester.checkers.schemas.schema_by_id_methods",
    "سيم_2_تيستير_تشيكيرس_ستشيماس_ستشيماس_يندبوينت_ميثودس": "scim2_tester.checkers.schemas.schemas_endpoint_methods",
    "سيم_2_تيستير_تشيكيرس_ستشيماس_كور_ستشيماس_فاليداتيون": "scim2_tester.checkers.schemas.core_schemas_validation",
    "سيم_2_تيستير_تشيكيرس_ستشيماس_كويري_كل_ستشيماس": "scim2_tester.checkers.schemas.query_all_schemas",
    "سيم_2_تيستير_تشيكيرس_سيرفيك_بروفيدير_إعداد_سيرفيك_بروفيدير_إعداد_يندبوينت": "scim2_tester.checkers.service_provider_config.service_provider_config_endpoint",
    "سيم_2_تيستير_تشيكيرس_سيرفيك_بروفيدير_إعداد_سيرفيك_بروفيدير_إعداد_يندبوينت_ميثودس": "scim2_tester.checkers.service_provider_config.service_provider_config_endpoint_methods",
    "سيم_2_تيستير_تشيكيرس_ميسك_عشوائي_ورل": "scim2_tester.checkers.misc.random_url",
    "سيم_2_تيستير_ديسكوفيري_جلب_ستاندارد_ريساورك_أنواع": "scim2_tester.discovery.get_standard_resource_types",
    "سيم_2_تيستير_ديسكوفيري_جلب_كل_افيلابل_تاجس": "scim2_tester.discovery.get_all_available_tags",
    "سيم_2_تيستير_فيلينج_جلب_عشوائي_يكسامبل_قيمة": "scim2_tester.filling.get_random_example_value",
    "سيم_2_تيستير_فيلينج_جلب_موديل_فروم_ريف_نوع": "scim2_tester.filling.get_model_from_ref_type",
    "سيم_2_تيستير_فيلينج_جينيرات_عشوائي_قيمة": "scim2_tester.filling.generate_random_value",
    "سيم_2_تيستير_فيلينج_فيكس_بريماري_اتريبوتيس": "scim2_tester.filling.fix_primary_attributes",
    "سيم_2_تيستير_فيلينج_فيكس_ريفيرينك_قيم": "scim2_tester.filling.fix_reference_values",
    "سيم_2_تيستير_فيلينج_فيل_ويث_عشوائي_قيم": "scim2_tester.filling.fill_with_random_values",
    "سيم_2_تيستير_وتيلس_SCIM_تيستير_خطأ": "scim2_tester.utils.SCIMTesterError",
    "سيم_2_تيستير_وتيلس_اوتكوم": "scim2_tester.utils.Outcome",
    "سيم_2_تيستير_وتيلس_باراميتريز": "scim2_tester.utils.parametrize",
    "سيم_2_تيستير_وتيلس_تشيك_إعداد": "scim2_tester.utils.CheckConfig",
    "سيم_2_تيستير_وتيلس_تشيك_كونتيكست": "scim2_tester.utils.CheckContext",
    "سيم_2_تيستير_وتيلس_تشيك_كونتيكست_عشوائي_ويد": "scim2_tester.utils.CheckContext.random_uuid",
    "سيم_2_تيستير_وتيلس_تشيك_نتيجة": "scim2_tester.utils.CheckResult",
    "سيم_2_تيستير_وتيلس_تشيك_نتيجة_2": "scim2_tester.utils.check_result",
    "سيم_2_تيستير_وتيلس_تشيكير": "scim2_tester.utils.checker",
    "سيم_2_تيستير_وتيلس_جلب_ريجيستيريد_تاجس": "scim2_tester.utils.get_registered_tags",
    "سيم_2_تيستير_وتيلس_ديسكوفيريد_وبجيكتس": "scim2_tester.utils.discovered_objects",
    "سيم_2_تيستير_وتيلس_ريس_عند_كالير": "scim2_tester.utils.raise_on_caller",
    "سيم_2_تيستير_وتيلس_ريساورك_ماناجير": "scim2_tester.utils.ResourceManager",
    "سيم_2_تيستير_وتيلس_ريساورك_ماناجير_إنشاء_اند_ريجيستير": "scim2_tester.utils.ResourceManager.create_and_register",
    "سيم_2_تيستير_وتيلس_ريساورك_ماناجير_ريجيستير": "scim2_tester.utils.ResourceManager.register",
    "سيم_2_تيستير_وتيلس_ريساورك_ماناجير_كلينوب": "scim2_tester.utils.ResourceManager.cleanup",
    "سيم_2_تيستير_وتيلس_ريساورك_يندبوينت": "scim2_tester.utils.resource_endpoint",
    "سيم_2_تيستير_وتيلس_ستاتوس": "scim2_tester.utils.Status",
    "سيم_2_تيستير_وتيلس_فيلدس_يكواليتي": "scim2_tester.utils.fields_equality",
    "سيم_2_تيستير_وتيلس_كريتيون_نوت_سوبورتيد_خطأ": "scim2_tester.utils.CreationNotSupportedError",
}

SCIM2_TESTER_CONSTS = {
    "سيم_2_تيستير_تشيكيرس_ريساورك_بوت_ينفاليد_JSON": "scim2_tester.checkers.resource_put.INVALID_JSON",
    "سيم_2_تيستير_تشيكيرس_ريساورك_بوست_ينفاليد_JSON": "scim2_tester.checkers.resource_post.INVALID_JSON",
    "سيم_2_تيستير_تشيكيرس_ريساورك_كويري_اتريبوتيس_اتريبوتيس": "scim2_tester.checkers.resource_query_attributes.ATTRIBUTES",
    "سيم_2_تيستير_تشيكيرس_ريساورك_كويري_اتريبوتيس_يكسكلوديد_اتريبوتيس": "scim2_tester.checkers.resource_query_attributes.EXCLUDED_ATTRIBUTES",
    "سيم_2_تيستير_فيلينج_TYPE_تشيكينج": "scim2_tester.filling.TYPE_CHECKING",
}

IMPORT_MODULES = ['scim2_tester', 'scim2_tester.checker', 'scim2_tester.checkers.misc', 'scim2_tester.checkers.patch_add', 'scim2_tester.checkers.patch_remove', 'scim2_tester.checkers.patch_replace', 'scim2_tester.checkers.resource', 'scim2_tester.checkers.resource_delete', 'scim2_tester.checkers.resource_get', 'scim2_tester.checkers.resource_post', 'scim2_tester.checkers.resource_put', 'scim2_tester.checkers.resource_query_attributes', 'scim2_tester.checkers.resource_types', 'scim2_tester.checkers.schemas', 'scim2_tester.checkers.service_provider_config', 'scim2_tester.discovery', 'scim2_tester.filling', 'scim2_tester.utils']
IMPORT_CHECK = r"(?<![\w.])(?:scim2_tester)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SCIM2_TESTER_HELP = [
    "# scim2_tester - مكتبة scim2_tester للغة APL",
]

_SCIM2_TESTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _scim2_tester_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SCIM2_TESTER_CONSTS:
        return SCIM2_TESTER_CONSTS[word]
    if word in SCIM2_TESTER_FUNCS:
        return SCIM2_TESTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SCIM2_TESTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SCIM2_TESTER_TOKEN.sub(_scim2_tester_replace, text)
