# مكتبة mailmerge للغة APL

مكتبة mailmerge للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mailmerge`.

## التثبيت

```
عمار مكتبة تحميل mailmerge
```

أو من داخل مشروعك:

```apl
استورد mailmerge
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mailmerge`، فلازم تكون متسطبة:

```
pip install docx-mailmerge2
```

## الكلمات اللي بتضيفها

**92 عنصراً عربياً** (الدوال: 87، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميلميرج_جزء_جديد_جزء` | `mailmerge.part.NewPart` | دالة |
| `ميلميرج_جزء_جزء` | `mailmerge.part.Part` | دالة |
| `ميلميرج_جزء_جزء_بارس` | `mailmerge.part.Part.parse` | دالة |
| `ميلميرج_جزء_ميرج_دوكومينت` | `mailmerge.part.MergeDocument` | دالة |
| `ميلميرج_جزء_ميرج_دوكومينت_بريبار` | `mailmerge.part.MergeDocument.prepare` | دالة |
| `ميلميرج_جزء_ميرج_دوكومينت_ريبلاك_ريلاتيون_ريفيرينك` | `mailmerge.part.MergeDocument.replace_relation_reference` | دالة |
| `ميلميرج_جزء_ميرج_دوكومينت_فينيش` | `mailmerge.part.MergeDocument.finish` | دالة |
| `ميلميرج_جزء_ميرج_دوكومينت_ميرج` | `mailmerge.part.MergeDocument.merge` | دالة |
| `ميلميرج_جزء_ميرج_هيدير_فوتير_دوكومينت` | `mailmerge.part.MergeHeaderFooterDocument` | دالة |
| `ميلميرج_جزء_ميرج_هيدير_فوتير_دوكومينت_بريبار` | `mailmerge.part.MergeHeaderFooterDocument.prepare` | دالة |
| `ميلميرج_جزء_ميرج_هيدير_فوتير_دوكومينت_فينيش` | `mailmerge.part.MergeHeaderFooterDocument.finish` | دالة |
| `ميلميرج_جزء_ميرج_هيدير_فوتير_دوكومينت_ميرج` | `mailmerge.part.MergeHeaderFooterDocument.merge` | دالة |
| `ميلميرج_ريلس_ريلاتيونس_دوكومينت` | `mailmerge.rels.RelationsDocument` | دالة |
| `ميلميرج_ريلس_ريلاتيونس_دوكومينت_جلب_ريلاتيون_يليم` | `mailmerge.rels.RelationsDocument.get_relation_elem` | دالة |
| `ميلميرج_ريلس_ريلاتيونس_دوكومينت_جلب_كل` | `mailmerge.rels.RelationsDocument.get_all` | دالة |
| `ميلميرج_ريلس_ريلاتيونس_دوكومينت_ريبلاك_ريلاتيون` | `mailmerge.rels.RelationsDocument.replace_relation` | دالة |
| `ميلميرج_فريد_مان_فريد_يدس_ماناجير` | `mailmerge.unique_man.UniqueIdsManager` | دالة |
| `ميلميرج_فريد_مان_فريد_يدس_ماناجير_ريجيستير_يد` | `mailmerge.unique_man.UniqueIdsManager.register_id` | دالة |
| `ميلميرج_فريد_مان_فريد_يدس_ماناجير_ريجيستير_يد_نص` | `mailmerge.unique_man.UniqueIdsManager.register_id_str` | دالة |
| `ميلميرج_فيلد_أساس_ميرج_فيلد` | `mailmerge.field.BaseMergeField` | دالة |
| `ميلميرج_فيلد_أساس_ميرج_فيلد_أدرج_ينتو_تري` | `mailmerge.field.BaseMergeField.insert_into_tree` | دالة |
| `ميلميرج_فيلد_أساس_ميرج_فيلد_جلب_فيلد_ويث_فيليد_يليمينتس` | `mailmerge.field.BaseMergeField.get_field_with_filled_elements` | دالة |
| `ميلميرج_فيلد_أساس_ميرج_فيلد_جلب_فيلد_ويثاوت_فيليد_يليمينتس` | `mailmerge.field.BaseMergeField.get_field_without_filled_elements` | دالة |
| `ميلميرج_فيلد_أساس_ميرج_فيلد_جلب_يليمينتس_إلى_ريبلاك` | `mailmerge.field.BaseMergeField.get_elements_to_replace` | دالة |
| `ميلميرج_فيلد_أساس_ميرج_فيلد_ريسيت` | `mailmerge.field.BaseMergeField.reset` | دالة |
| `ميلميرج_فيلد_أساس_ميرج_فيلد_فيل_بيانات` | `mailmerge.field.BaseMergeField.fill_data` | دالة |
| `ميلميرج_فيلد_أساس_ميرج_فيلد_فيل_قيمة` | `mailmerge.field.BaseMergeField.fill_value` | دالة |
| `ميلميرج_فيلد_أساس_ميرج_فيلد_كرر_سوبيليمينتس` | `mailmerge.field.BaseMergeField.iterate_subelements` | دالة |
| `ميلميرج_فيلد_أساس_ميرج_فيلد_يملك_قيمة_ين_رو` | `mailmerge.field.BaseMergeField.has_value_in_row` | دالة |
| `ميلميرج_فيلد_التالي_ريكورد` | `mailmerge.field.NextRecord` | دالة |
| `ميلميرج_فيلد_التالي_فيلد` | `mailmerge.field.NextField` | دالة |
| `ميلميرج_فيلد_التالي_فيلد_فيل_بيانات` | `mailmerge.field.NextField.fill_data` | دالة |
| `ميلميرج_فيلد_سكيب_ريكورد` | `mailmerge.field.SkipRecord` | دالة |
| `ميلميرج_فيلد_سيمبل_ميرج_فيلد` | `mailmerge.field.SimpleMergeField` | دالة |
| `ميلميرج_فيلد_سيمبل_ميرج_فيلد_جلب_فيلد_ويث_فيليد_يليمينتس` | `mailmerge.field.SimpleMergeField.get_field_with_filled_elements` | دالة |
| `ميلميرج_فيلد_ميرج_فيلد` | `mailmerge.field.MergeField` | دالة |
| `ميلميرج_كونديتيونال_فيلد_التالي_يف_فيلد` | `mailmerge.conditional_field.NextIfField` | دالة |
| `ميلميرج_كونديتيونال_فيلد_التالي_يف_فيلد_ريتورن_صحيح` | `mailmerge.conditional_field.NextIfField.return_true` | دالة |
| `ميلميرج_كونديتيونال_فيلد_سكيب_يف_فيلد` | `mailmerge.conditional_field.SkipIfField` | دالة |
| `ميلميرج_كونديتيونال_فيلد_سكيب_يف_فيلد_ريتورن_صحيح` | `mailmerge.conditional_field.SkipIfField.return_true` | دالة |
| `ميلميرج_كونديتيونال_فيلد_كونديتيونال_فيلد` | `mailmerge.conditional_field.ConditionalField` | دالة |
| `ميلميرج_كونديتيونال_فيلد_كونديتيونال_فيلد_تشيك_شرط` | `mailmerge.conditional_field.ConditionalField.check_condition` | دالة |
| `ميلميرج_كونديتيونال_فيلد_كونديتيونال_فيلد_تشيك_وبيراتور` | `mailmerge.conditional_field.ConditionalField.check_operator` | دالة |
| `ميلميرج_كونديتيونال_فيلد_كونديتيونال_فيلد_ريتورن_خطأ` | `mailmerge.conditional_field.ConditionalField.return_false` | دالة |
| `ميلميرج_كونديتيونال_فيلد_كونديتيونال_فيلد_ريتورن_صحيح` | `mailmerge.conditional_field.ConditionalField.return_true` | دالة |
| `ميلميرج_كونديتيونال_فيلد_كونديتيونال_فيلد_فيل_بيانات` | `mailmerge.conditional_field.ConditionalField.fill_data` | دالة |
| `ميلميرج_كونديتيونال_فيلد_مي_ني` | `mailmerge.conditional_field.my_ne` | دالة |
| `ميلميرج_كونديتيونال_فيلد_مي_يق` | `mailmerge.conditional_field.my_eq` | دالة |
| `ميلميرج_كونديتيونال_فيلد_يف_فيلد` | `mailmerge.conditional_field.IfField` | دالة |
| `ميلميرج_كونديتيونال_فيلد_يف_فيلد_ريتورن_خطأ` | `mailmerge.conditional_field.IfField.return_false` | دالة |
| `ميلميرج_كونديتيونال_فيلد_يف_فيلد_ريتورن_صحيح` | `mailmerge.conditional_field.IfField.return_true` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات` | `mailmerge.mergedata.MergeData` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_التالي_رو` | `mailmerge.mergedata.MergeData.next_row` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_بدء_ميرج` | `mailmerge.mergedata.MergeData.start_merge` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_جلب_جديد_يليمينت_يد` | `mailmerge.mergedata.MergeData.get_new_element_id` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_جلب_فيلد_وبج` | `mailmerge.mergedata.MergeData.get_field_obj` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_جلب_فيلد_وبجيكت` | `mailmerge.mergedata.MergeData.get_field_object` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_جلب_ينستر_نص` | `mailmerge.mergedata.MergeData.get_instr_text` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_ريبلاك` | `mailmerge.mergedata.MergeData.replace` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_ريبلاك_تابل_روس` | `mailmerge.mergedata.MergeData.replace_table_rows` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_ريبلاك_فيلد` | `mailmerge.mergedata.MergeData.replace_field` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_ريبلاك_ين_بودي` | `mailmerge.mergedata.MergeData.replace_in_body` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_فيكس_يد` | `mailmerge.mergedata.MergeData.fix_id` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_فيكس_يدس` | `mailmerge.mergedata.MergeData.fix_ids` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_مارك_فيلد_اس_نيستيد` | `mailmerge.mergedata.MergeData.mark_field_as_nested` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_ماك_بيانات_فيلد` | `mailmerge.mergedata.MergeData.make_data_field` | دالة |
| `ميلميرج_ميرجيداتا_ميرج_بيانات_هل_أول` | `mailmerge.mergedata.MergeData.is_first` | دالة |
| `ميلميرج_ميرجيوبتيونس_خيار_اوتو_حدّث_فيلدس` | `mailmerge.mergeoptions.OptionAutoUpdateFields` | دالة |
| `ميلميرج_ميرجيوبتيونس_خيار_كيب_فيلدس` | `mailmerge.mergeoptions.OptionKeepFields` | دالة |
| `ميلميرج_ميرجيوبتيونس_ميل_ميرج_خيارات` | `mailmerge.mergeoptions.MailMergeOptions` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج` | `mailmerge.mailmerge.MailMerge` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_أغلق` | `mailmerge.mailmerge.MailMerge.close` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_اكتب` | `mailmerge.mailmerge.MailMerge.write` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_جلب_ريلاتيونس` | `mailmerge.mailmerge.MailMerge.get_relations` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_جلب_سيتينجس` | `mailmerge.mailmerge.MailMerge.get_settings` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_جلب_كونتينت_أنواع` | `mailmerge.mailmerge.MailMerge.get_content_types` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_جلب_ميرج_فيلدس` | `mailmerge.mailmerge.MailMerge.get_merge_fields` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_دوكس` | `mailmerge.mailmerge.MailMergeDocx` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_دوكس_أغلق` | `mailmerge.mailmerge.MailMergeDocx.close` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_دوكس_اكتب` | `mailmerge.mailmerge.MailMergeDocx.write` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_دوكس_جلب_أجزاء` | `mailmerge.mailmerge.MailMergeDocx.get_parts` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_دوكس_جلب_ريلاتيونس_جزء` | `mailmerge.mailmerge.MailMergeDocx.get_relations_part` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_دوكس_فيل_أجزاء` | `mailmerge.mailmerge.MailMergeDocx.fill_parts` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_ميرج` | `mailmerge.mailmerge.MailMerge.merge` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_ميرج_باجيس` | `mailmerge.mailmerge.MailMerge.merge_pages` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_ميرج_تيمبلاتيس` | `mailmerge.mailmerge.MailMerge.merge_templates` | دالة |
| `ميلميرج_ميلميرج_ميل_ميرج_ميرج_روس` | `mailmerge.mailmerge.MailMerge.merge_rows` | دالة |
| `ميلميرج_جزء_MAKE_TESTS_HAPPY` | `mailmerge.part.MAKE_TESTS_HAPPY` | ثابت |
| `ميلميرج_فيلد_MAKE_TESTS_HAPPY` | `mailmerge.field.MAKE_TESTS_HAPPY` | ثابت |
| `ميلميرج_فيلد_داتيفورمات_RE` | `mailmerge.field.DATEFORMAT_RE` | ثابت |
| `ميلميرج_كونستانتس_MAKE_TESTS_HAPPY` | `mailmerge.constants.MAKE_TESTS_HAPPY` | ثابت |
| `ميلميرج_ميلميرج_ZIP_ديفلاتيد` | `mailmerge.mailmerge.ZIP_DEFLATED` | ثابت |
