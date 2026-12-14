"""مولّد تلقائياً — مكتبة hccinfhir لـ APL.

مكتبة hccinfhir للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hccinfhir، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HCCINFHIR_FUNCS = {
    "هكسينفهير_داتاموديلس_HCC_ديتيل": "hccinfhir.datamodels.HCCDetail",
    "هكسينفهير_داتاموديلس_HCP_كوفيراج_بيريود": "hccinfhir.datamodels.HCPCoveragePeriod",
    "هكسينفهير_داتاموديلس_HCP_كوفيراج_بيريود_موديل_فرّغ_ويث_داتيس": "hccinfhir.datamodels.HCPCoveragePeriod.model_dump_with_dates",
    "هكسينفهير_داتاموديلس_RAF_نتيجة": "hccinfhir.datamodels.RAFResult",
    "هكسينفهير_داتاموديلس_بيمينت_بيانات": "hccinfhir.datamodels.PaymentData",
    "هكسينفهير_داتاموديلس_بيمينت_ديتيل": "hccinfhir.datamodels.PaymentDetail",
    "هكسينفهير_داتاموديلس_ديموجرافيكس": "hccinfhir.datamodels.Demographics",
    "هكسينفهير_داتاموديلس_ريميتانك_ينتري": "hccinfhir.datamodels.RemittanceEntry",
    "هكسينفهير_داتاموديلس_سيرفيك_ليفيل_بيانات": "hccinfhir.datamodels.ServiceLevelData",
    "هكسينفهير_داتاموديلس_ليد_كونكورينت_ينبوتس": "hccinfhir.datamodels.LeadConcurrentInputs",
    "هكسينفهير_داتاموديلس_ينرولمينت_بيانات": "hccinfhir.datamodels.EnrollmentData",
    "هكسينفهير_داتاموديلس_ينرولمينت_بيانات_موديل_فرّغ_ويث_داتيس": "hccinfhir.datamodels.EnrollmentData.model_dump_with_dates",
    "هكسينفهير_سامبليس_جلب_820_عينة": "hccinfhir.samples.get_820_sample",
    "هكسينفهير_سامبليس_جلب_834_عينة": "hccinfhir.samples.get_834_sample",
    "هكسينفهير_سامبليس_جلب_837_عينة": "hccinfhir.samples.get_837_sample",
    "هكسينفهير_سامبليس_جلب_837_عينة_قائمة": "hccinfhir.samples.get_837_sample_list",
    "هكسينفهير_سامبليس_جلب_يوب_عينة": "hccinfhir.samples.get_eob_sample",
    "هكسينفهير_سامبليس_جلب_يوب_عينة_قائمة": "hccinfhir.samples.get_eob_sample_list",
    "هكسينفهير_سامبليس_عينة_بيانات": "hccinfhir.samples.SampleData",
    "هكسينفهير_سامبليس_عينة_بيانات_جلب_820_عينة": "hccinfhir.samples.SampleData.get_820_sample",
    "هكسينفهير_سامبليس_عينة_بيانات_جلب_834_عينة": "hccinfhir.samples.SampleData.get_834_sample",
    "هكسينفهير_سامبليس_عينة_بيانات_جلب_837_عينة": "hccinfhir.samples.SampleData.get_837_sample",
    "هكسينفهير_سامبليس_عينة_بيانات_جلب_837_عينة_قائمة": "hccinfhir.samples.SampleData.get_837_sample_list",
    "هكسينفهير_سامبليس_عينة_بيانات_جلب_يوب_عينة": "hccinfhir.samples.SampleData.get_eob_sample",
    "هكسينفهير_سامبليس_عينة_بيانات_جلب_يوب_عينة_قائمة": "hccinfhir.samples.SampleData.get_eob_sample_list",
    "هكسينفهير_سامبليس_عينة_بيانات_قائمة_افيلابل_سامبليس": "hccinfhir.samples.SampleData.list_available_samples",
    "هكسينفهير_سامبليس_قائمة_افيلابل_سامبليس": "hccinfhir.samples.list_available_samples",
    "هكسينفهير_صفّي_ابلي_صفّي": "hccinfhir.filter.apply_filter",
    "هكسينفهير_كونستانتس_جلب_كلينيكال_موديل_اسم": "hccinfhir.constants.get_clinical_model_name",
    "هكسينفهير_كونستانتس_طبّق_ميديكار_ستاتوس_إلى_دوال_كود": "hccinfhir.constants.map_medicare_status_to_dual_code",
    "هكسينفهير_كونستانتس_طبّق_يد_كود_إلى_دوال_ستاتوس": "hccinfhir.constants.map_aid_code_to_dual_status",
    "هكسينفهير_كونستانتس_نورماليز_موديل_اسم": "hccinfhir.constants.normalize_model_name",
    "هكسينفهير_كونستانتس_نورماليز_ميديكار_ستاتوس_كود": "hccinfhir.constants.normalize_medicare_status_code",
    "هكسينفهير_كونستانتس_هل_بارتيال_بينيفيت_دوال": "hccinfhir.constants.is_partial_benefit_dual",
    "هكسينفهير_كونستانتس_هل_فول_بينيفيت_دوال": "hccinfhir.constants.is_full_benefit_dual",
    "هكسينفهير_كونستانتس_هل_يسرد_حسب_كريك": "hccinfhir.constants.is_esrd_by_crec",
    "هكسينفهير_كونستانتس_هل_يسرد_حسب_وريك": "hccinfhir.constants.is_esrd_by_orec",
    "هكسينفهير_موديل_دكس_إلى_ك_ابلي_مابينج": "hccinfhir.model_dx_to_cc.apply_mapping",
    "هكسينفهير_موديل_دكس_إلى_ك_جلب_ك": "hccinfhir.model_dx_to_cc.get_cc",
    "هكسينفهير_موديل_ديموجرافيكس_كاتيجوريز_ديموجرافيكس": "hccinfhir.model_demographics.categorize_demographics",
    "هكسينفهير_موديل_كالكولات_كالكولات_راف": "hccinfhir.model_calculate.calculate_raf",
    "هكسينفهير_موديل_كويفيسينتس_ابلي_كويفيسينتس": "hccinfhir.model_coefficients.apply_coefficients",
    "هكسينفهير_موديل_كويفيسينتس_جلب_كويفيسينت_بريفيكس": "hccinfhir.model_coefficients.get_coefficent_prefix",
    "هكسينفهير_موديل_هيرارتشيس_ابلي_هيرارتشيس": "hccinfhir.model_hierarchies.apply_hierarchies",
    "هكسينفهير_موديل_يديتس_ابلي_يديتس": "hccinfhir.model_edits.apply_edits",
    "هكسينفهير_موديل_يديتس_يديت_رول": "hccinfhir.model_edits.EditRule",
    "هكسينفهير_موديل_ينتيراكتيونس_إنشاء_دوال_ينتيراكتيونس": "hccinfhir.model_interactions.create_dual_interactions",
    "هكسينفهير_موديل_ينتيراكتيونس_إنشاء_ديسيس_ينتيراكتيونس": "hccinfhir.model_interactions.create_disease_interactions",
    "هكسينفهير_موديل_ينتيراكتيونس_إنشاء_ديموجرافيك_ينتيراكتيونس": "hccinfhir.model_interactions.create_demographic_interactions",
    "هكسينفهير_موديل_ينتيراكتيونس_إنشاء_هك_كاونتس": "hccinfhir.model_interactions.create_hcc_counts",
    "هكسينفهير_موديل_ينتيراكتيونس_ابلي_ينتيراكتيونس": "hccinfhir.model_interactions.apply_interactions",
    "هكسينفهير_موديل_ينتيراكتيونس_جلب_دياجنوستيك_كاتيجوريس": "hccinfhir.model_interactions.get_diagnostic_categories",
    "هكسينفهير_موديل_ينتيراكتيونس_يملك_أي_هك": "hccinfhir.model_interactions.has_any_hcc",
    "هكسينفهير_هكسينفهير_HCC_ين_FHIR": "hccinfhir.hccinfhir.HCCInFHIR",
    "هكسينفهير_هكسينفهير_HCC_ين_FHIR_شغّل": "hccinfhir.hccinfhir.HCCInFHIR.run",
    "هكسينفهير_هكسينفهير_HCC_ين_FHIR_شغّل_فروم_سيرفيك_بيانات": "hccinfhir.hccinfhir.HCCInFHIR.run_from_service_data",
    "هكسينفهير_هكسينفهير_HCC_ين_FHIR_كالكولات_فروم_دياجنوسيس": "hccinfhir.hccinfhir.HCCInFHIR.calculate_from_diagnosis",
    "هكسينفهير_وتيلس_حمّل_بروك_فيلتيرينج": "hccinfhir.utils.load_proc_filtering",
    "هكسينفهير_وتيلس_حمّل_دكس_إلى_ك_مابينج": "hccinfhir.utils.load_dx_to_cc_mapping",
    "هكسينفهير_وتيلس_حمّل_راك_يثنيسيتي": "hccinfhir.utils.load_race_ethnicity",
    "هكسينفهير_وتيلس_حمّل_كويفيسينتس": "hccinfhir.utils.load_coefficients",
    "هكسينفهير_وتيلس_حمّل_لابيلس": "hccinfhir.utils.load_labels",
    "هكسينفهير_وتيلس_حمّل_هل_تشرونيك": "hccinfhir.utils.load_is_chronic",
    "هكسينفهير_وتيلس_حمّل_هيرارتشيس": "hccinfhir.utils.load_hierarchies",
    "هكسينفهير_وتيلس_حمّل_يديتس": "hccinfhir.utils.load_edits",
    "هكسينفهير_وتيلس_ريسولف_بيانات_ملف": "hccinfhir.utils.resolve_data_file",
    "هكسينفهير_يكستراكتور_820_يكستراكت_بيمينت_820": "hccinfhir.extractor_820.extract_payment_820",
    "هكسينفهير_يكستراكتور_834_HCP_كونتيكست": "hccinfhir.extractor_834.HCPContext",
    "هكسينفهير_يكستراكتور_834_بارس_834_ينرولمينت": "hccinfhir.extractor_834.parse_834_enrollment",
    "هكسينفهير_يكستراكتور_834_بارس_تاريخ": "hccinfhir.extractor_834.parse_date",
    "هكسينفهير_يكستراكتور_834_بارس_راك_كود": "hccinfhir.extractor_834.parse_race_code",
    "هكسينفهير_يكستراكتور_834_بارس_ريف_17": "hccinfhir.extractor_834.parse_ref_17",
    "هكسينفهير_يكستراكتور_834_بارس_ريف_23": "hccinfhir.extractor_834.parse_ref_23",
    "هكسينفهير_يكستراكتور_834_بارس_ريف_3_ه": "hccinfhir.extractor_834.parse_ref_3h",
    "هكسينفهير_يكستراكتور_834_بارس_ريف_6_و": "hccinfhir.extractor_834.parse_ref_6o",
    "هكسينفهير_يكستراكتور_834_بارس_ريف_دكس": "hccinfhir.extractor_834.parse_ref_dx",
    "هكسينفهير_يكستراكتور_834_بارس_يمد": "hccinfhir.extractor_834.parse_yymmdd",
    "هكسينفهير_يكستراكتور_834_جلب_سيجمينت_قيمة": "hccinfhir.extractor_834.get_segment_value",
    "هكسينفهير_يكستراكتور_834_جلب_كومبوسيت_جزء": "hccinfhir.extractor_834.get_composite_part",
    "هكسينفهير_يكستراكتور_834_ديتيرمين_دوال_ستاتوس": "hccinfhir.extractor_834.determine_dual_status",
    "هكسينفهير_يكستراكتور_834_ديريف_ميدي_كال_يليجيبيليتي_ستاتوس": "hccinfhir.extractor_834.derive_medi_cal_eligibility_status",
    "هكسينفهير_يكستراكتور_834_ستريب_ليدينج_زيروس": "hccinfhir.extractor_834.strip_leading_zeros",
    "هكسينفهير_يكستراكتور_834_كالكولات_اج": "hccinfhir.extractor_834.calculate_age",
    "هكسينفهير_يكستراكتور_834_كلاسيفي_دوال_بينيفيت_ليفيل": "hccinfhir.extractor_834.classify_dual_benefit_level",
    "هكسينفهير_يكستراكتور_834_ميديكيد_ستاتوس_سوماري": "hccinfhir.extractor_834.medicaid_status_summary",
    "هكسينفهير_يكستراكتور_834_ميمبير_كونتيكست": "hccinfhir.extractor_834.MemberContext",
    "هكسينفهير_يكستراكتور_834_هل_جديد_ينرولي": "hccinfhir.extractor_834.is_new_enrollee",
    "هكسينفهير_يكستراكتور_834_هل_لوسينج_ميديكيد": "hccinfhir.extractor_834.is_losing_medicaid",
    "هكسينفهير_يكستراكتور_834_هل_ميديكيد_تيرميناتيد": "hccinfhir.extractor_834.is_medicaid_terminated",
    "هكسينفهير_يكستراكتور_834_يحتوي_أي_كيورد": "hccinfhir.extractor_834.contains_any_keyword",
    "هكسينفهير_يكستراكتور_834_يكستراكت_ينرولمينت_834": "hccinfhir.extractor_834.extract_enrollment_834",
    "هكسينفهير_يكستراكتور_834_ينرولمينت_إلى_ديموجرافيكس": "hccinfhir.extractor_834.enrollment_to_demographics",
    "هكسينفهير_يكستراكتور_837_بارس_837_كليم_إلى_سلد": "hccinfhir.extractor_837.parse_837_claim_to_sld",
    "هكسينفهير_يكستراكتور_837_بارس_اماونت": "hccinfhir.extractor_837.parse_amount",
    "هكسينفهير_يكستراكتور_837_بارس_تاريخ": "hccinfhir.extractor_837.parse_date",
    "هكسينفهير_يكستراكتور_837_بارس_دياجنوسيس_كوديس": "hccinfhir.extractor_837.parse_diagnosis_codes",
    "هكسينفهير_يكستراكتور_837_بروسيس_سيرفيك_سطر": "hccinfhir.extractor_837.process_service_line",
    "هكسينفهير_يكستراكتور_837_جلب_سيجمينت_قيمة": "hccinfhir.extractor_837.get_segment_value",
    "هكسينفهير_يكستراكتور_837_قسّم_ينتو_كليمس": "hccinfhir.extractor_837.split_into_claims",
    "هكسينفهير_يكستراكتور_837_كليم_كونتيكست": "hccinfhir.extractor_837.ClaimContext",
    "هكسينفهير_يكستراكتور_837_هيرارتشي_كونتيكست": "hccinfhir.extractor_837.HierarchyContext",
    "هكسينفهير_يكستراكتور_837_يكستراكت_سلد_837": "hccinfhir.extractor_837.extract_sld_837",
    "هكسينفهير_يكستراكتور_فهير_بيريود": "hccinfhir.extractor_fhir.Period",
    "هكسينفهير_يكستراكتور_فهير_بيريود_جلب_سيرفيك_تاريخ": "hccinfhir.extractor_fhir.Period.get_service_date",
    "هكسينفهير_يكستراكتور_فهير_دياجنوسيس": "hccinfhir.extractor_fhir.Diagnosis",
    "هكسينفهير_يكستراكتور_فهير_فاسيليتي": "hccinfhir.extractor_fhir.Facility",
    "هكسينفهير_يكستراكتور_فهير_كار_تيم_ميمبير": "hccinfhir.extractor_fhir.CareTeamMember",
    "هكسينفهير_يكستراكتور_فهير_كوديبل_كونسيبت": "hccinfhir.extractor_fhir.CodeableConcept",
    "هكسينفهير_يكستراكتور_فهير_كوديبل_كونسيبت_جلب_كود": "hccinfhir.extractor_fhir.CodeableConcept.get_code",
    "هكسينفهير_يكستراكتور_فهير_كودينج": "hccinfhir.extractor_fhir.Coding",
    "هكسينفهير_يكستراكتور_فهير_يكسبلاناتيون_من_بينيفيت": "hccinfhir.extractor_fhir.ExplanationOfBenefit",
    "هكسينفهير_يكستراكتور_فهير_يكسبلاناتيون_من_بينيفيت_جلب_بيلينج_نبي": "hccinfhir.extractor_fhir.ExplanationOfBenefit.get_billing_npi",
    "هكسينفهير_يكستراكتور_فهير_يكسبلاناتيون_من_بينيفيت_جلب_دياجنوسيس_كوديس": "hccinfhir.extractor_fhir.ExplanationOfBenefit.get_diagnosis_codes",
    "هكسينفهير_يكستراكتور_فهير_يكسبلاناتيون_من_بينيفيت_جلب_رينديرينج_بروفيدير": "hccinfhir.extractor_fhir.ExplanationOfBenefit.get_rendering_provider",
    "هكسينفهير_يكستراكتور_فهير_يكستراكت_سلد_فهير": "hccinfhir.extractor_fhir.extract_sld_fhir",
    "هكسينفهير_يكستراكتور_فهير_يكستينسيون": "hccinfhir.extractor_fhir.Extension",
    "هكسينفهير_يكستراكتور_فهير_يكستينسيون_ميكسين": "hccinfhir.extractor_fhir.ExtensionMixin",
    "هكسينفهير_يكستراكتور_فهير_يكستينسيون_ميكسين_جلب_يكستينسيون_كود": "hccinfhir.extractor_fhir.ExtensionMixin.get_extension_code",
    "هكسينفهير_يكستراكتور_فهير_يو_B_عنصر": "hccinfhir.extractor_fhir.EoBItem",
    "هكسينفهير_يكستراكتور_يكستراكت_سلد": "hccinfhir.extractor.extract_sld",
    "هكسينفهير_يكستراكتور_يكستراكت_سلد_قائمة": "hccinfhir.extractor.extract_sld_list",
}

HCCINFHIR_CONSTS = {
    "هكسينفهير_كونستانتس_LEAD_بروسبيكتيف_MODEL": "hccinfhir.constants.LEAD_PROSPECTIVE_MODEL",
    "هكسينفهير_كونستانتس_LEAD_كونكورينت_MODEL": "hccinfhir.constants.LEAD_CONCURRENT_MODEL",
    "هكسينفهير_كونستانتس_NON_DUAL_CODE": "hccinfhir.constants.NON_DUAL_CODE",
    "هكسينفهير_كونستانتس_مينتينانك_TYPE_ADD": "hccinfhir.constants.MAINTENANCE_TYPE_ADD",
    "هكسينفهير_كونستانتس_مينتينانك_TYPE_تشانج": "hccinfhir.constants.MAINTENANCE_TYPE_CHANGE",
    "هكسينفهير_كونستانتس_مينتينانك_TYPE_رينستات": "hccinfhir.constants.MAINTENANCE_TYPE_REINSTATE",
    "هكسينفهير_كونستانتس_مينتينانك_TYPE_كانسيل": "hccinfhir.constants.MAINTENANCE_TYPE_CANCEL",
    "هكسينفهير_موديل_كالكولات_LEAD_كونكورينت_MODEL": "hccinfhir.model_calculate.LEAD_CONCURRENT_MODEL",
    "هكسينفهير_موديل_كويفيسينتس_LEAD_كونكورينت_MODEL": "hccinfhir.model_coefficients.LEAD_CONCURRENT_MODEL",
    "هكسينفهير_موديل_ينتيراكتيونس_LEAD_بروسبيكتيف_MODEL": "hccinfhir.model_interactions.LEAD_PROSPECTIVE_MODEL",
    "هكسينفهير_موديل_ينتيراكتيونس_LEAD_كونكورينت_MODEL": "hccinfhir.model_interactions.LEAD_CONCURRENT_MODEL",
    "هكسينفهير_وتيلس_LEAD_بروسبيكتيف_MODEL": "hccinfhir.utils.LEAD_PROSPECTIVE_MODEL",
    "هكسينفهير_وتيلس_LEAD_كونكورينت_MODEL": "hccinfhir.utils.LEAD_CONCURRENT_MODEL",
    "هكسينفهير_يكستراكتور_834_NON_DUAL_CODE": "hccinfhir.extractor_834.NON_DUAL_CODE",
}

IMPORT_MODULES = ['hccinfhir', 'hccinfhir.constants', 'hccinfhir.datamodels', 'hccinfhir.extractor', 'hccinfhir.extractor_820', 'hccinfhir.extractor_834', 'hccinfhir.extractor_837', 'hccinfhir.extractor_fhir', 'hccinfhir.filter', 'hccinfhir.hccinfhir', 'hccinfhir.model_calculate', 'hccinfhir.model_coefficients', 'hccinfhir.model_demographics', 'hccinfhir.model_dx_to_cc', 'hccinfhir.model_edits', 'hccinfhir.model_hierarchies', 'hccinfhir.model_interactions', 'hccinfhir.samples', 'hccinfhir.utils']
IMPORT_CHECK = r"(?<![\w.])(?:hccinfhir)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HCCINFHIR_HELP = [
    "# hccinfhir - مكتبة hccinfhir للغة APL",
]

_HCCINFHIR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hccinfhir_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HCCINFHIR_CONSTS:
        return HCCINFHIR_CONSTS[word]
    if word in HCCINFHIR_FUNCS:
        return HCCINFHIR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HCCINFHIR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HCCINFHIR_TOKEN.sub(_hccinfhir_replace, text)
