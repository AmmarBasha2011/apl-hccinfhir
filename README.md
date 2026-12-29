Last updated: 2026-12-14

# مكتبة hccinfhir للغة APL

مكتبة hccinfhir للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hccinfhir`.

## التثبيت

```
عمار مكتبة تحميل hccinfhir
```

أو من داخل مشروعك:

```apl
استورد hccinfhir
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hccinfhir`، فلازم تكون متسطبة:

```
pip install hccinfhir
```

## الكلمات اللي بتضيفها

**135 عنصراً عربياً** (الدوال: 121، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هكسينفهير_داتاموديلس_HCC_ديتيل` | `hccinfhir.datamodels.HCCDetail` | دالة |
| `هكسينفهير_داتاموديلس_HCP_كوفيراج_بيريود` | `hccinfhir.datamodels.HCPCoveragePeriod` | دالة |
| `هكسينفهير_داتاموديلس_HCP_كوفيراج_بيريود_موديل_فرّغ_ويث_داتيس` | `hccinfhir.datamodels.HCPCoveragePeriod.model_dump_with_dates` | دالة |
| `هكسينفهير_داتاموديلس_RAF_نتيجة` | `hccinfhir.datamodels.RAFResult` | دالة |
| `هكسينفهير_داتاموديلس_بيمينت_بيانات` | `hccinfhir.datamodels.PaymentData` | دالة |
| `هكسينفهير_داتاموديلس_بيمينت_ديتيل` | `hccinfhir.datamodels.PaymentDetail` | دالة |
| `هكسينفهير_داتاموديلس_ديموجرافيكس` | `hccinfhir.datamodels.Demographics` | دالة |
| `هكسينفهير_داتاموديلس_ريميتانك_ينتري` | `hccinfhir.datamodels.RemittanceEntry` | دالة |
| `هكسينفهير_داتاموديلس_سيرفيك_ليفيل_بيانات` | `hccinfhir.datamodels.ServiceLevelData` | دالة |
| `هكسينفهير_داتاموديلس_ليد_كونكورينت_ينبوتس` | `hccinfhir.datamodels.LeadConcurrentInputs` | دالة |
| `هكسينفهير_داتاموديلس_ينرولمينت_بيانات` | `hccinfhir.datamodels.EnrollmentData` | دالة |
| `هكسينفهير_داتاموديلس_ينرولمينت_بيانات_موديل_فرّغ_ويث_داتيس` | `hccinfhir.datamodels.EnrollmentData.model_dump_with_dates` | دالة |
| `هكسينفهير_سامبليس_جلب_820_عينة` | `hccinfhir.samples.get_820_sample` | دالة |
| `هكسينفهير_سامبليس_جلب_834_عينة` | `hccinfhir.samples.get_834_sample` | دالة |
| `هكسينفهير_سامبليس_جلب_837_عينة` | `hccinfhir.samples.get_837_sample` | دالة |
| `هكسينفهير_سامبليس_جلب_837_عينة_قائمة` | `hccinfhir.samples.get_837_sample_list` | دالة |
| `هكسينفهير_سامبليس_جلب_يوب_عينة` | `hccinfhir.samples.get_eob_sample` | دالة |
| `هكسينفهير_سامبليس_جلب_يوب_عينة_قائمة` | `hccinfhir.samples.get_eob_sample_list` | دالة |
| `هكسينفهير_سامبليس_عينة_بيانات` | `hccinfhir.samples.SampleData` | دالة |
| `هكسينفهير_سامبليس_عينة_بيانات_جلب_820_عينة` | `hccinfhir.samples.SampleData.get_820_sample` | دالة |
| `هكسينفهير_سامبليس_عينة_بيانات_جلب_834_عينة` | `hccinfhir.samples.SampleData.get_834_sample` | دالة |
| `هكسينفهير_سامبليس_عينة_بيانات_جلب_837_عينة` | `hccinfhir.samples.SampleData.get_837_sample` | دالة |
| `هكسينفهير_سامبليس_عينة_بيانات_جلب_837_عينة_قائمة` | `hccinfhir.samples.SampleData.get_837_sample_list` | دالة |
| `هكسينفهير_سامبليس_عينة_بيانات_جلب_يوب_عينة` | `hccinfhir.samples.SampleData.get_eob_sample` | دالة |
| `هكسينفهير_سامبليس_عينة_بيانات_جلب_يوب_عينة_قائمة` | `hccinfhir.samples.SampleData.get_eob_sample_list` | دالة |
| `هكسينفهير_سامبليس_عينة_بيانات_قائمة_افيلابل_سامبليس` | `hccinfhir.samples.SampleData.list_available_samples` | دالة |
| `هكسينفهير_سامبليس_قائمة_افيلابل_سامبليس` | `hccinfhir.samples.list_available_samples` | دالة |
| `هكسينفهير_صفّي_ابلي_صفّي` | `hccinfhir.filter.apply_filter` | دالة |
| `هكسينفهير_كونستانتس_جلب_كلينيكال_موديل_اسم` | `hccinfhir.constants.get_clinical_model_name` | دالة |
| `هكسينفهير_كونستانتس_طبّق_ميديكار_ستاتوس_إلى_دوال_كود` | `hccinfhir.constants.map_medicare_status_to_dual_code` | دالة |
| `هكسينفهير_كونستانتس_طبّق_يد_كود_إلى_دوال_ستاتوس` | `hccinfhir.constants.map_aid_code_to_dual_status` | دالة |
| `هكسينفهير_كونستانتس_نورماليز_موديل_اسم` | `hccinfhir.constants.normalize_model_name` | دالة |
| `هكسينفهير_كونستانتس_نورماليز_ميديكار_ستاتوس_كود` | `hccinfhir.constants.normalize_medicare_status_code` | دالة |
| `هكسينفهير_كونستانتس_هل_بارتيال_بينيفيت_دوال` | `hccinfhir.constants.is_partial_benefit_dual` | دالة |
| `هكسينفهير_كونستانتس_هل_فول_بينيفيت_دوال` | `hccinfhir.constants.is_full_benefit_dual` | دالة |
| `هكسينفهير_كونستانتس_هل_يسرد_حسب_كريك` | `hccinfhir.constants.is_esrd_by_crec` | دالة |
| `هكسينفهير_كونستانتس_هل_يسرد_حسب_وريك` | `hccinfhir.constants.is_esrd_by_orec` | دالة |
| `هكسينفهير_موديل_دكس_إلى_ك_ابلي_مابينج` | `hccinfhir.model_dx_to_cc.apply_mapping` | دالة |
| `هكسينفهير_موديل_دكس_إلى_ك_جلب_ك` | `hccinfhir.model_dx_to_cc.get_cc` | دالة |
| `هكسينفهير_موديل_ديموجرافيكس_كاتيجوريز_ديموجرافيكس` | `hccinfhir.model_demographics.categorize_demographics` | دالة |
| `هكسينفهير_موديل_كالكولات_كالكولات_راف` | `hccinfhir.model_calculate.calculate_raf` | دالة |
| `هكسينفهير_موديل_كويفيسينتس_ابلي_كويفيسينتس` | `hccinfhir.model_coefficients.apply_coefficients` | دالة |
| `هكسينفهير_موديل_كويفيسينتس_جلب_كويفيسينت_بريفيكس` | `hccinfhir.model_coefficients.get_coefficent_prefix` | دالة |
| `هكسينفهير_موديل_هيرارتشيس_ابلي_هيرارتشيس` | `hccinfhir.model_hierarchies.apply_hierarchies` | دالة |
| `هكسينفهير_موديل_يديتس_ابلي_يديتس` | `hccinfhir.model_edits.apply_edits` | دالة |
| `هكسينفهير_موديل_يديتس_يديت_رول` | `hccinfhir.model_edits.EditRule` | دالة |
| `هكسينفهير_موديل_ينتيراكتيونس_إنشاء_دوال_ينتيراكتيونس` | `hccinfhir.model_interactions.create_dual_interactions` | دالة |
| `هكسينفهير_موديل_ينتيراكتيونس_إنشاء_ديسيس_ينتيراكتيونس` | `hccinfhir.model_interactions.create_disease_interactions` | دالة |
| `هكسينفهير_موديل_ينتيراكتيونس_إنشاء_ديموجرافيك_ينتيراكتيونس` | `hccinfhir.model_interactions.create_demographic_interactions` | دالة |
| `هكسينفهير_موديل_ينتيراكتيونس_إنشاء_هك_كاونتس` | `hccinfhir.model_interactions.create_hcc_counts` | دالة |
| `هكسينفهير_موديل_ينتيراكتيونس_ابلي_ينتيراكتيونس` | `hccinfhir.model_interactions.apply_interactions` | دالة |
| `هكسينفهير_موديل_ينتيراكتيونس_جلب_دياجنوستيك_كاتيجوريس` | `hccinfhir.model_interactions.get_diagnostic_categories` | دالة |
| `هكسينفهير_موديل_ينتيراكتيونس_يملك_أي_هك` | `hccinfhir.model_interactions.has_any_hcc` | دالة |
| `هكسينفهير_هكسينفهير_HCC_ين_FHIR` | `hccinfhir.hccinfhir.HCCInFHIR` | دالة |
| `هكسينفهير_هكسينفهير_HCC_ين_FHIR_شغّل` | `hccinfhir.hccinfhir.HCCInFHIR.run` | دالة |
| `هكسينفهير_هكسينفهير_HCC_ين_FHIR_شغّل_فروم_سيرفيك_بيانات` | `hccinfhir.hccinfhir.HCCInFHIR.run_from_service_data` | دالة |
| `هكسينفهير_هكسينفهير_HCC_ين_FHIR_كالكولات_فروم_دياجنوسيس` | `hccinfhir.hccinfhir.HCCInFHIR.calculate_from_diagnosis` | دالة |
| `هكسينفهير_وتيلس_حمّل_بروك_فيلتيرينج` | `hccinfhir.utils.load_proc_filtering` | دالة |
| `هكسينفهير_وتيلس_حمّل_دكس_إلى_ك_مابينج` | `hccinfhir.utils.load_dx_to_cc_mapping` | دالة |
| `هكسينفهير_وتيلس_حمّل_راك_يثنيسيتي` | `hccinfhir.utils.load_race_ethnicity` | دالة |
| `هكسينفهير_وتيلس_حمّل_كويفيسينتس` | `hccinfhir.utils.load_coefficients` | دالة |
| `هكسينفهير_وتيلس_حمّل_لابيلس` | `hccinfhir.utils.load_labels` | دالة |
| `هكسينفهير_وتيلس_حمّل_هل_تشرونيك` | `hccinfhir.utils.load_is_chronic` | دالة |
| `هكسينفهير_وتيلس_حمّل_هيرارتشيس` | `hccinfhir.utils.load_hierarchies` | دالة |
| `هكسينفهير_وتيلس_حمّل_يديتس` | `hccinfhir.utils.load_edits` | دالة |
| `هكسينفهير_وتيلس_ريسولف_بيانات_ملف` | `hccinfhir.utils.resolve_data_file` | دالة |
| `هكسينفهير_يكستراكتور_820_يكستراكت_بيمينت_820` | `hccinfhir.extractor_820.extract_payment_820` | دالة |
| `هكسينفهير_يكستراكتور_834_HCP_كونتيكست` | `hccinfhir.extractor_834.HCPContext` | دالة |
| `هكسينفهير_يكستراكتور_834_بارس_834_ينرولمينت` | `hccinfhir.extractor_834.parse_834_enrollment` | دالة |
| `هكسينفهير_يكستراكتور_834_بارس_تاريخ` | `hccinfhir.extractor_834.parse_date` | دالة |
| `هكسينفهير_يكستراكتور_834_بارس_راك_كود` | `hccinfhir.extractor_834.parse_race_code` | دالة |
| `هكسينفهير_يكستراكتور_834_بارس_ريف_17` | `hccinfhir.extractor_834.parse_ref_17` | دالة |
| `هكسينفهير_يكستراكتور_834_بارس_ريف_23` | `hccinfhir.extractor_834.parse_ref_23` | دالة |
| `هكسينفهير_يكستراكتور_834_بارس_ريف_3_ه` | `hccinfhir.extractor_834.parse_ref_3h` | دالة |
| `هكسينفهير_يكستراكتور_834_بارس_ريف_6_و` | `hccinfhir.extractor_834.parse_ref_6o` | دالة |
| `هكسينفهير_يكستراكتور_834_بارس_ريف_دكس` | `hccinfhir.extractor_834.parse_ref_dx` | دالة |
| `هكسينفهير_يكستراكتور_834_بارس_يمد` | `hccinfhir.extractor_834.parse_yymmdd` | دالة |
| `هكسينفهير_يكستراكتور_834_جلب_سيجمينت_قيمة` | `hccinfhir.extractor_834.get_segment_value` | دالة |
| `هكسينفهير_يكستراكتور_834_جلب_كومبوسيت_جزء` | `hccinfhir.extractor_834.get_composite_part` | دالة |
| `هكسينفهير_يكستراكتور_834_ديتيرمين_دوال_ستاتوس` | `hccinfhir.extractor_834.determine_dual_status` | دالة |
| `هكسينفهير_يكستراكتور_834_ديريف_ميدي_كال_يليجيبيليتي_ستاتوس` | `hccinfhir.extractor_834.derive_medi_cal_eligibility_status` | دالة |
| `هكسينفهير_يكستراكتور_834_ستريب_ليدينج_زيروس` | `hccinfhir.extractor_834.strip_leading_zeros` | دالة |
| `هكسينفهير_يكستراكتور_834_كالكولات_اج` | `hccinfhir.extractor_834.calculate_age` | دالة |
| `هكسينفهير_يكستراكتور_834_كلاسيفي_دوال_بينيفيت_ليفيل` | `hccinfhir.extractor_834.classify_dual_benefit_level` | دالة |
| `هكسينفهير_يكستراكتور_834_ميديكيد_ستاتوس_سوماري` | `hccinfhir.extractor_834.medicaid_status_summary` | دالة |
| `هكسينفهير_يكستراكتور_834_ميمبير_كونتيكست` | `hccinfhir.extractor_834.MemberContext` | دالة |
| `هكسينفهير_يكستراكتور_834_هل_جديد_ينرولي` | `hccinfhir.extractor_834.is_new_enrollee` | دالة |
| `هكسينفهير_يكستراكتور_834_هل_لوسينج_ميديكيد` | `hccinfhir.extractor_834.is_losing_medicaid` | دالة |
| `هكسينفهير_يكستراكتور_834_هل_ميديكيد_تيرميناتيد` | `hccinfhir.extractor_834.is_medicaid_terminated` | دالة |
| `هكسينفهير_يكستراكتور_834_يحتوي_أي_كيورد` | `hccinfhir.extractor_834.contains_any_keyword` | دالة |
| `هكسينفهير_يكستراكتور_834_يكستراكت_ينرولمينت_834` | `hccinfhir.extractor_834.extract_enrollment_834` | دالة |
| `هكسينفهير_يكستراكتور_834_ينرولمينت_إلى_ديموجرافيكس` | `hccinfhir.extractor_834.enrollment_to_demographics` | دالة |
| `هكسينفهير_يكستراكتور_837_بارس_837_كليم_إلى_سلد` | `hccinfhir.extractor_837.parse_837_claim_to_sld` | دالة |
| `هكسينفهير_يكستراكتور_837_بارس_اماونت` | `hccinfhir.extractor_837.parse_amount` | دالة |
| `هكسينفهير_يكستراكتور_837_بارس_تاريخ` | `hccinfhir.extractor_837.parse_date` | دالة |
| `هكسينفهير_يكستراكتور_837_بارس_دياجنوسيس_كوديس` | `hccinfhir.extractor_837.parse_diagnosis_codes` | دالة |
| `هكسينفهير_يكستراكتور_837_بروسيس_سيرفيك_سطر` | `hccinfhir.extractor_837.process_service_line` | دالة |
| `هكسينفهير_يكستراكتور_837_جلب_سيجمينت_قيمة` | `hccinfhir.extractor_837.get_segment_value` | دالة |
| `هكسينفهير_يكستراكتور_837_قسّم_ينتو_كليمس` | `hccinfhir.extractor_837.split_into_claims` | دالة |
| `هكسينفهير_يكستراكتور_837_كليم_كونتيكست` | `hccinfhir.extractor_837.ClaimContext` | دالة |
| `هكسينفهير_يكستراكتور_837_هيرارتشي_كونتيكست` | `hccinfhir.extractor_837.HierarchyContext` | دالة |
| `هكسينفهير_يكستراكتور_837_يكستراكت_سلد_837` | `hccinfhir.extractor_837.extract_sld_837` | دالة |
| `هكسينفهير_يكستراكتور_فهير_بيريود` | `hccinfhir.extractor_fhir.Period` | دالة |
| `هكسينفهير_يكستراكتور_فهير_بيريود_جلب_سيرفيك_تاريخ` | `hccinfhir.extractor_fhir.Period.get_service_date` | دالة |
| `هكسينفهير_يكستراكتور_فهير_دياجنوسيس` | `hccinfhir.extractor_fhir.Diagnosis` | دالة |
| `هكسينفهير_يكستراكتور_فهير_فاسيليتي` | `hccinfhir.extractor_fhir.Facility` | دالة |
| `هكسينفهير_يكستراكتور_فهير_كار_تيم_ميمبير` | `hccinfhir.extractor_fhir.CareTeamMember` | دالة |
| `هكسينفهير_يكستراكتور_فهير_كوديبل_كونسيبت` | `hccinfhir.extractor_fhir.CodeableConcept` | دالة |
| `هكسينفهير_يكستراكتور_فهير_كوديبل_كونسيبت_جلب_كود` | `hccinfhir.extractor_fhir.CodeableConcept.get_code` | دالة |
| `هكسينفهير_يكستراكتور_فهير_كودينج` | `hccinfhir.extractor_fhir.Coding` | دالة |
| `هكسينفهير_يكستراكتور_فهير_يكسبلاناتيون_من_بينيفيت` | `hccinfhir.extractor_fhir.ExplanationOfBenefit` | دالة |
| `هكسينفهير_يكستراكتور_فهير_يكسبلاناتيون_من_بينيفيت_جلب_بيلينج_نبي` | `hccinfhir.extractor_fhir.ExplanationOfBenefit.get_billing_npi` | دالة |
| `هكسينفهير_يكستراكتور_فهير_يكسبلاناتيون_من_بينيفيت_جلب_دياجنوسيس_كوديس` | `hccinfhir.extractor_fhir.ExplanationOfBenefit.get_diagnosis_codes` | دالة |
| `هكسينفهير_يكستراكتور_فهير_يكسبلاناتيون_من_بينيفيت_جلب_رينديرينج_بروفيدير` | `hccinfhir.extractor_fhir.ExplanationOfBenefit.get_rendering_provider` | دالة |
| `هكسينفهير_يكستراكتور_فهير_يكستراكت_سلد_فهير` | `hccinfhir.extractor_fhir.extract_sld_fhir` | دالة |
| `هكسينفهير_يكستراكتور_فهير_يكستينسيون` | `hccinfhir.extractor_fhir.Extension` | دالة |
| `هكسينفهير_يكستراكتور_فهير_يكستينسيون_ميكسين` | `hccinfhir.extractor_fhir.ExtensionMixin` | دالة |
| `هكسينفهير_يكستراكتور_فهير_يكستينسيون_ميكسين_جلب_يكستينسيون_كود` | `hccinfhir.extractor_fhir.ExtensionMixin.get_extension_code` | دالة |
| `هكسينفهير_يكستراكتور_فهير_يو_B_عنصر` | `hccinfhir.extractor_fhir.EoBItem` | دالة |
| `هكسينفهير_يكستراكتور_يكستراكت_سلد` | `hccinfhir.extractor.extract_sld` | دالة |
| `هكسينفهير_يكستراكتور_يكستراكت_سلد_قائمة` | `hccinfhir.extractor.extract_sld_list` | دالة |
| `هكسينفهير_كونستانتس_LEAD_بروسبيكتيف_MODEL` | `hccinfhir.constants.LEAD_PROSPECTIVE_MODEL` | ثابت |
| `هكسينفهير_كونستانتس_LEAD_كونكورينت_MODEL` | `hccinfhir.constants.LEAD_CONCURRENT_MODEL` | ثابت |
| `هكسينفهير_كونستانتس_NON_DUAL_CODE` | `hccinfhir.constants.NON_DUAL_CODE` | ثابت |
| `هكسينفهير_كونستانتس_مينتينانك_TYPE_ADD` | `hccinfhir.constants.MAINTENANCE_TYPE_ADD` | ثابت |
| `هكسينفهير_كونستانتس_مينتينانك_TYPE_تشانج` | `hccinfhir.constants.MAINTENANCE_TYPE_CHANGE` | ثابت |
| `هكسينفهير_كونستانتس_مينتينانك_TYPE_رينستات` | `hccinfhir.constants.MAINTENANCE_TYPE_REINSTATE` | ثابت |
| `هكسينفهير_كونستانتس_مينتينانك_TYPE_كانسيل` | `hccinfhir.constants.MAINTENANCE_TYPE_CANCEL` | ثابت |
| `هكسينفهير_موديل_كالكولات_LEAD_كونكورينت_MODEL` | `hccinfhir.model_calculate.LEAD_CONCURRENT_MODEL` | ثابت |
| `هكسينفهير_موديل_كويفيسينتس_LEAD_كونكورينت_MODEL` | `hccinfhir.model_coefficients.LEAD_CONCURRENT_MODEL` | ثابت |
| `هكسينفهير_موديل_ينتيراكتيونس_LEAD_بروسبيكتيف_MODEL` | `hccinfhir.model_interactions.LEAD_PROSPECTIVE_MODEL` | ثابت |
| `هكسينفهير_موديل_ينتيراكتيونس_LEAD_كونكورينت_MODEL` | `hccinfhir.model_interactions.LEAD_CONCURRENT_MODEL` | ثابت |
| `هكسينفهير_وتيلس_LEAD_بروسبيكتيف_MODEL` | `hccinfhir.utils.LEAD_PROSPECTIVE_MODEL` | ثابت |
| `هكسينفهير_وتيلس_LEAD_كونكورينت_MODEL` | `hccinfhir.utils.LEAD_CONCURRENT_MODEL` | ثابت |
| `هكسينفهير_يكستراكتور_834_NON_DUAL_CODE` | `hccinfhir.extractor_834.NON_DUAL_CODE` | ثابت |
