"""مولّد تلقائياً — مكتبة mailmerge لـ APL.

مكتبة mailmerge للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mailmerge، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAILMERGE_FUNCS = {
    "ميلميرج_جزء_جديد_جزء": "mailmerge.part.NewPart",
    "ميلميرج_جزء_جزء": "mailmerge.part.Part",
    "ميلميرج_جزء_جزء_بارس": "mailmerge.part.Part.parse",
    "ميلميرج_جزء_ميرج_دوكومينت": "mailmerge.part.MergeDocument",
    "ميلميرج_جزء_ميرج_دوكومينت_بريبار": "mailmerge.part.MergeDocument.prepare",
    "ميلميرج_جزء_ميرج_دوكومينت_ريبلاك_ريلاتيون_ريفيرينك": "mailmerge.part.MergeDocument.replace_relation_reference",
    "ميلميرج_جزء_ميرج_دوكومينت_فينيش": "mailmerge.part.MergeDocument.finish",
    "ميلميرج_جزء_ميرج_دوكومينت_ميرج": "mailmerge.part.MergeDocument.merge",
    "ميلميرج_جزء_ميرج_هيدير_فوتير_دوكومينت": "mailmerge.part.MergeHeaderFooterDocument",
    "ميلميرج_جزء_ميرج_هيدير_فوتير_دوكومينت_بريبار": "mailmerge.part.MergeHeaderFooterDocument.prepare",
    "ميلميرج_جزء_ميرج_هيدير_فوتير_دوكومينت_فينيش": "mailmerge.part.MergeHeaderFooterDocument.finish",
    "ميلميرج_جزء_ميرج_هيدير_فوتير_دوكومينت_ميرج": "mailmerge.part.MergeHeaderFooterDocument.merge",
    "ميلميرج_ريلس_ريلاتيونس_دوكومينت": "mailmerge.rels.RelationsDocument",
    "ميلميرج_ريلس_ريلاتيونس_دوكومينت_جلب_ريلاتيون_يليم": "mailmerge.rels.RelationsDocument.get_relation_elem",
    "ميلميرج_ريلس_ريلاتيونس_دوكومينت_جلب_كل": "mailmerge.rels.RelationsDocument.get_all",
    "ميلميرج_ريلس_ريلاتيونس_دوكومينت_ريبلاك_ريلاتيون": "mailmerge.rels.RelationsDocument.replace_relation",
    "ميلميرج_فريد_مان_فريد_يدس_ماناجير": "mailmerge.unique_man.UniqueIdsManager",
    "ميلميرج_فريد_مان_فريد_يدس_ماناجير_ريجيستير_يد": "mailmerge.unique_man.UniqueIdsManager.register_id",
    "ميلميرج_فريد_مان_فريد_يدس_ماناجير_ريجيستير_يد_نص": "mailmerge.unique_man.UniqueIdsManager.register_id_str",
    "ميلميرج_فيلد_أساس_ميرج_فيلد": "mailmerge.field.BaseMergeField",
    "ميلميرج_فيلد_أساس_ميرج_فيلد_أدرج_ينتو_تري": "mailmerge.field.BaseMergeField.insert_into_tree",
    "ميلميرج_فيلد_أساس_ميرج_فيلد_جلب_فيلد_ويث_فيليد_يليمينتس": "mailmerge.field.BaseMergeField.get_field_with_filled_elements",
    "ميلميرج_فيلد_أساس_ميرج_فيلد_جلب_فيلد_ويثاوت_فيليد_يليمينتس": "mailmerge.field.BaseMergeField.get_field_without_filled_elements",
    "ميلميرج_فيلد_أساس_ميرج_فيلد_جلب_يليمينتس_إلى_ريبلاك": "mailmerge.field.BaseMergeField.get_elements_to_replace",
    "ميلميرج_فيلد_أساس_ميرج_فيلد_ريسيت": "mailmerge.field.BaseMergeField.reset",
    "ميلميرج_فيلد_أساس_ميرج_فيلد_فيل_بيانات": "mailmerge.field.BaseMergeField.fill_data",
    "ميلميرج_فيلد_أساس_ميرج_فيلد_فيل_قيمة": "mailmerge.field.BaseMergeField.fill_value",
    "ميلميرج_فيلد_أساس_ميرج_فيلد_كرر_سوبيليمينتس": "mailmerge.field.BaseMergeField.iterate_subelements",
    "ميلميرج_فيلد_أساس_ميرج_فيلد_يملك_قيمة_ين_رو": "mailmerge.field.BaseMergeField.has_value_in_row",
    "ميلميرج_فيلد_التالي_ريكورد": "mailmerge.field.NextRecord",
    "ميلميرج_فيلد_التالي_فيلد": "mailmerge.field.NextField",
    "ميلميرج_فيلد_التالي_فيلد_فيل_بيانات": "mailmerge.field.NextField.fill_data",
    "ميلميرج_فيلد_سكيب_ريكورد": "mailmerge.field.SkipRecord",
    "ميلميرج_فيلد_سيمبل_ميرج_فيلد": "mailmerge.field.SimpleMergeField",
    "ميلميرج_فيلد_سيمبل_ميرج_فيلد_جلب_فيلد_ويث_فيليد_يليمينتس": "mailmerge.field.SimpleMergeField.get_field_with_filled_elements",
    "ميلميرج_فيلد_ميرج_فيلد": "mailmerge.field.MergeField",
    "ميلميرج_كونديتيونال_فيلد_التالي_يف_فيلد": "mailmerge.conditional_field.NextIfField",
    "ميلميرج_كونديتيونال_فيلد_التالي_يف_فيلد_ريتورن_صحيح": "mailmerge.conditional_field.NextIfField.return_true",
    "ميلميرج_كونديتيونال_فيلد_سكيب_يف_فيلد": "mailmerge.conditional_field.SkipIfField",
    "ميلميرج_كونديتيونال_فيلد_سكيب_يف_فيلد_ريتورن_صحيح": "mailmerge.conditional_field.SkipIfField.return_true",
    "ميلميرج_كونديتيونال_فيلد_كونديتيونال_فيلد": "mailmerge.conditional_field.ConditionalField",
    "ميلميرج_كونديتيونال_فيلد_كونديتيونال_فيلد_تشيك_شرط": "mailmerge.conditional_field.ConditionalField.check_condition",
    "ميلميرج_كونديتيونال_فيلد_كونديتيونال_فيلد_تشيك_وبيراتور": "mailmerge.conditional_field.ConditionalField.check_operator",
    "ميلميرج_كونديتيونال_فيلد_كونديتيونال_فيلد_ريتورن_خطأ": "mailmerge.conditional_field.ConditionalField.return_false",
    "ميلميرج_كونديتيونال_فيلد_كونديتيونال_فيلد_ريتورن_صحيح": "mailmerge.conditional_field.ConditionalField.return_true",
    "ميلميرج_كونديتيونال_فيلد_كونديتيونال_فيلد_فيل_بيانات": "mailmerge.conditional_field.ConditionalField.fill_data",
    "ميلميرج_كونديتيونال_فيلد_مي_ني": "mailmerge.conditional_field.my_ne",
    "ميلميرج_كونديتيونال_فيلد_مي_يق": "mailmerge.conditional_field.my_eq",
    "ميلميرج_كونديتيونال_فيلد_يف_فيلد": "mailmerge.conditional_field.IfField",
    "ميلميرج_كونديتيونال_فيلد_يف_فيلد_ريتورن_خطأ": "mailmerge.conditional_field.IfField.return_false",
    "ميلميرج_كونديتيونال_فيلد_يف_فيلد_ريتورن_صحيح": "mailmerge.conditional_field.IfField.return_true",
    "ميلميرج_ميرجيداتا_ميرج_بيانات": "mailmerge.mergedata.MergeData",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_التالي_رو": "mailmerge.mergedata.MergeData.next_row",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_بدء_ميرج": "mailmerge.mergedata.MergeData.start_merge",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_جلب_جديد_يليمينت_يد": "mailmerge.mergedata.MergeData.get_new_element_id",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_جلب_فيلد_وبج": "mailmerge.mergedata.MergeData.get_field_obj",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_جلب_فيلد_وبجيكت": "mailmerge.mergedata.MergeData.get_field_object",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_جلب_ينستر_نص": "mailmerge.mergedata.MergeData.get_instr_text",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_ريبلاك": "mailmerge.mergedata.MergeData.replace",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_ريبلاك_تابل_روس": "mailmerge.mergedata.MergeData.replace_table_rows",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_ريبلاك_فيلد": "mailmerge.mergedata.MergeData.replace_field",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_ريبلاك_ين_بودي": "mailmerge.mergedata.MergeData.replace_in_body",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_فيكس_يد": "mailmerge.mergedata.MergeData.fix_id",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_فيكس_يدس": "mailmerge.mergedata.MergeData.fix_ids",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_مارك_فيلد_اس_نيستيد": "mailmerge.mergedata.MergeData.mark_field_as_nested",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_ماك_بيانات_فيلد": "mailmerge.mergedata.MergeData.make_data_field",
    "ميلميرج_ميرجيداتا_ميرج_بيانات_هل_أول": "mailmerge.mergedata.MergeData.is_first",
    "ميلميرج_ميرجيوبتيونس_خيار_اوتو_حدّث_فيلدس": "mailmerge.mergeoptions.OptionAutoUpdateFields",
    "ميلميرج_ميرجيوبتيونس_خيار_كيب_فيلدس": "mailmerge.mergeoptions.OptionKeepFields",
    "ميلميرج_ميرجيوبتيونس_ميل_ميرج_خيارات": "mailmerge.mergeoptions.MailMergeOptions",
    "ميلميرج_ميلميرج_ميل_ميرج": "mailmerge.mailmerge.MailMerge",
    "ميلميرج_ميلميرج_ميل_ميرج_أغلق": "mailmerge.mailmerge.MailMerge.close",
    "ميلميرج_ميلميرج_ميل_ميرج_اكتب": "mailmerge.mailmerge.MailMerge.write",
    "ميلميرج_ميلميرج_ميل_ميرج_جلب_ريلاتيونس": "mailmerge.mailmerge.MailMerge.get_relations",
    "ميلميرج_ميلميرج_ميل_ميرج_جلب_سيتينجس": "mailmerge.mailmerge.MailMerge.get_settings",
    "ميلميرج_ميلميرج_ميل_ميرج_جلب_كونتينت_أنواع": "mailmerge.mailmerge.MailMerge.get_content_types",
    "ميلميرج_ميلميرج_ميل_ميرج_جلب_ميرج_فيلدس": "mailmerge.mailmerge.MailMerge.get_merge_fields",
    "ميلميرج_ميلميرج_ميل_ميرج_دوكس": "mailmerge.mailmerge.MailMergeDocx",
    "ميلميرج_ميلميرج_ميل_ميرج_دوكس_أغلق": "mailmerge.mailmerge.MailMergeDocx.close",
    "ميلميرج_ميلميرج_ميل_ميرج_دوكس_اكتب": "mailmerge.mailmerge.MailMergeDocx.write",
    "ميلميرج_ميلميرج_ميل_ميرج_دوكس_جلب_أجزاء": "mailmerge.mailmerge.MailMergeDocx.get_parts",
    "ميلميرج_ميلميرج_ميل_ميرج_دوكس_جلب_ريلاتيونس_جزء": "mailmerge.mailmerge.MailMergeDocx.get_relations_part",
    "ميلميرج_ميلميرج_ميل_ميرج_دوكس_فيل_أجزاء": "mailmerge.mailmerge.MailMergeDocx.fill_parts",
    "ميلميرج_ميلميرج_ميل_ميرج_ميرج": "mailmerge.mailmerge.MailMerge.merge",
    "ميلميرج_ميلميرج_ميل_ميرج_ميرج_باجيس": "mailmerge.mailmerge.MailMerge.merge_pages",
    "ميلميرج_ميلميرج_ميل_ميرج_ميرج_تيمبلاتيس": "mailmerge.mailmerge.MailMerge.merge_templates",
    "ميلميرج_ميلميرج_ميل_ميرج_ميرج_روس": "mailmerge.mailmerge.MailMerge.merge_rows",
}

MAILMERGE_CONSTS = {
    "ميلميرج_جزء_MAKE_TESTS_HAPPY": "mailmerge.part.MAKE_TESTS_HAPPY",
    "ميلميرج_فيلد_MAKE_TESTS_HAPPY": "mailmerge.field.MAKE_TESTS_HAPPY",
    "ميلميرج_فيلد_داتيفورمات_RE": "mailmerge.field.DATEFORMAT_RE",
    "ميلميرج_كونستانتس_MAKE_TESTS_HAPPY": "mailmerge.constants.MAKE_TESTS_HAPPY",
    "ميلميرج_ميلميرج_ZIP_ديفلاتيد": "mailmerge.mailmerge.ZIP_DEFLATED",
}

IMPORT_MODULES = ['mailmerge', 'mailmerge.conditional_field', 'mailmerge.constants', 'mailmerge.field', 'mailmerge.mailmerge', 'mailmerge.mergedata', 'mailmerge.mergeoptions', 'mailmerge.part', 'mailmerge.rels', 'mailmerge.unique_man']
IMPORT_CHECK = r"(?<![\w.])(?:mailmerge)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAILMERGE_HELP = [
    "# mailmerge - مكتبة mailmerge للغة APL",
]

_MAILMERGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mailmerge_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAILMERGE_CONSTS:
        return MAILMERGE_CONSTS[word]
    if word in MAILMERGE_FUNCS:
        return MAILMERGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAILMERGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAILMERGE_TOKEN.sub(_mailmerge_replace, text)
