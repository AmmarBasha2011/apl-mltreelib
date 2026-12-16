"""مولّد تلقائياً — مكتبة mltreelib لـ APL.

مكتبة mltreelib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mltreelib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MLTREELIB_FUNCS = {
    "ملتريليب_انومالي_انومالي_تري": "mltreelib.anomaly.AnomalyTree",
    "ملتريليب_انومالي_انومالي_موديل": "mltreelib.anomaly.AnomalyModel",
    "ملتريليب_انومالي_انومالي_موديل_إعداد": "mltreelib.anomaly.AnomalyModel.config",
    "ملتريليب_انومالي_انومالي_موديل_إلى_جسون": "mltreelib.anomaly.AnomalyModel.to_json",
    "ملتريليب_انومالي_انومالي_موديل_بريديكت": "mltreelib.anomaly.AnomalyModel.predict",
    "ملتريليب_انومالي_انومالي_موديل_بريديكت_دينسيتي": "mltreelib.anomaly.AnomalyModel.predict_density",
    "ملتريليب_انومالي_انومالي_موديل_حدّث_فيدباك": "mltreelib.anomaly.AnomalyModel.update_feedback",
    "ملتريليب_انومالي_انومالي_موديل_سكور_سامبليس": "mltreelib.anomaly.AnomalyModel.score_samples",
    "ملتريليب_انومالي_انومالي_موديل_سوربريس_سكور": "mltreelib.anomaly.AnomalyModel.surprise_score",
    "ملتريليب_انومالي_انومالي_موديل_سوماري": "mltreelib.anomaly.AnomalyModel.summary",
    "ملتريليب_انومالي_انومالي_موديل_فروم_جسون": "mltreelib.anomaly.AnomalyModel.from_json",
    "ملتريليب_انومالي_انومالي_موديل_فيت": "mltreelib.anomaly.AnomalyModel.fit",
    "ملتريليب_انومالي_انومالي_موديل_فيدباك": "mltreelib.anomaly.AnomalyModel.feedback",
    "ملتريليب_انومالي_انومالي_موديل_كونديتيونال_بروب": "mltreelib.anomaly.AnomalyModel.conditional_prob",
    "ملتريليب_انومالي_انومالي_نتيجة": "mltreelib.anomaly.AnomalyResult",
    "ملتريليب_بلوتس_بلوت_بر": "mltreelib.plots.plot_pr",
    "ملتريليب_بلوتس_بلوت_بريكدون": "mltreelib.plots.plot_breakdown",
    "ملتريليب_بلوتس_بلوت_بسي": "mltreelib.plots.plot_psi",
    "ملتريليب_بلوتس_بلوت_داوبل_ليفت": "mltreelib.plots.plot_double_lift",
    "ملتريليب_بلوتس_بلوت_ديسيل": "mltreelib.plots.plot_decile",
    "ملتريليب_بلوتس_بلوت_ديكومبوسيتيون": "mltreelib.plots.plot_decomposition",
    "ملتريليب_بلوتس_بلوت_روك": "mltreelib.plots.plot_roc",
    "ملتريليب_بلوتس_بلوت_ريسبونس": "mltreelib.plots.plot_response",
    "ملتريليب_بلوتس_بلوت_ريسيدوالس": "mltreelib.plots.plot_residuals",
    "ملتريليب_بلوتس_بلوت_فاريانك_شاريس": "mltreelib.plots.plot_variance_shares",
    "ملتريليب_بلوتس_بلوت_قيني": "mltreelib.plots.plot_qini",
    "ملتريليب_بلوتس_بلوت_كاليبراتيون": "mltreelib.plots.plot_calibration",
    "ملتريليب_بلوتس_بلوت_كس": "mltreelib.plots.plot_ks",
    "ملتريليب_بلوتس_بلوت_كومولاتيف_جين": "mltreelib.plots.plot_cumulative_gain",
    "ملتريليب_بلوتس_بلوت_كونفوسيون_ماتريكس": "mltreelib.plots.plot_confusion_matrix",
    "ملتريليب_بلوتس_بلوت_ليفت": "mltreelib.plots.plot_lift",
    "ملتريليب_بلوتس_بلوت_وبليفت_ديسيليس": "mltreelib.plots.plot_uplift_deciles",
    "ملتريليب_بلوتس_بلوت_يمبورتانك": "mltreelib.plots.plot_importance",
    "ملتريليب_بيانات_اسوك_فيف": "mltreelib.data.assoc.vif",
    "ملتريليب_بيانات_اسوك_كراميرس_ف_ماتريكس": "mltreelib.data.assoc.cramers_v_matrix",
    "ملتريليب_بيانات_اسوك_كوريلاتيون_صفّي": "mltreelib.data.assoc.correlation_filter",
    "ملتريليب_بيانات_اسوك_كوريلاتيون_ماتريكس": "mltreelib.data.assoc.correlation_matrix",
    "ملتريليب_بيانات_اسوك_ليكاج_هينتس": "mltreelib.data.assoc.leakage_hints",
    "ملتريليب_بيانات_اكسيس_سورفيفال_كسي": "mltreelib.data.access.survival_xy",
    "ملتريليب_بيانات_اكسيس_سيليكت_روس": "mltreelib.data.access.select_rows",
    "ملتريليب_بيانات_اكسيس_كسي": "mltreelib.data.access.xy",
    "ملتريليب_بيانات_اكسيس_وبليفت_كسي": "mltreelib.data.access.uplift_xy",
    "ملتريليب_بيانات_بروفيل_اوتلير_أعلام": "mltreelib.data.profile.outlier_flags",
    "ملتريليب_بيانات_بروفيل_دوبليكات_روس": "mltreelib.data.profile.duplicate_rows",
    "ملتريليب_بيانات_بروفيل_دوبليكات_كولومنس": "mltreelib.data.profile.duplicate_columns",
    "ملتريليب_بيانات_بروفيل_ديسكريب": "mltreelib.data.profile.describe",
    "ملتريليب_بيانات_بروفيل_ستشيما_فاليدات": "mltreelib.data.profile.schema_validate",
    "ملتريليب_بيانات_بروفيل_ستشيما_كابتور": "mltreelib.data.profile.schema_capture",
    "ملتريليب_بيانات_بروفيل_كلاس_بالانك": "mltreelib.data.profile.class_balance",
    "ملتريليب_بيانات_بروفيل_كونستانت_كولومنس": "mltreelib.data.profile.constant_columns",
    "ملتريليب_بيانات_بروفيل_ميسينج_بروفيل": "mltreelib.data.profile.missing_profile",
    "ملتريليب_بيانات_بروفيل_ميسينج_فس_تارجيت": "mltreelib.data.profile.missing_vs_target",
    "ملتريليب_بيانات_بروفيل_نير_زيرو_فاريانك": "mltreelib.data.profile.near_zero_variance",
    "ملتريليب_بيانات_بروفيل_ينفير_أنواع": "mltreelib.data.profile.infer_types",
    "ملتريليب_بيانات_بينينج_بين_يدجيس": "mltreelib.data.binning.bin_edges",
    "ملتريليب_بيانات_بينينج_بينير": "mltreelib.data.binning.binner",
    "ملتريليب_بيانات_بينينج_يف_بينس": "mltreelib.data.binning.iv_bins",
    "ملتريليب_بيانات_بينينج_يف_ليفيلس": "mltreelib.data.binning.iv_levels",
    "ملتريليب_بيانات_بينينج_ينفورماتيون_قيمة_تابل": "mltreelib.data.binning.information_value_table",
    "ملتريليب_بيانات_داتاسيت_داتاسيت": "mltreelib.data.dataset.Dataset",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_اسوسياتيونس": "mltreelib.data.dataset.Dataset.associations",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_بريديكت_ارجس": "mltreelib.data.dataset.Dataset.predict_args",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_تشيكس": "mltreelib.data.dataset.Dataset.checks",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_حمّل": "mltreelib.data.dataset.Dataset.load",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_خذ": "mltreelib.data.dataset.Dataset.take",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_ديسكريب": "mltreelib.data.dataset.Dataset.describe",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_ستشيما": "mltreelib.data.dataset.Dataset.schema",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_سوماري": "mltreelib.data.dataset.Dataset.summary",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_فيت_ارجس": "mltreelib.data.dataset.Dataset.fit_args",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_قسّم": "mltreelib.data.dataset.Dataset.split",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_كفولد": "mltreelib.data.dataset.Dataset.kfold",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_ميسينج": "mltreelib.data.dataset.Dataset.missing",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_ميسينج_فس_تارجيت": "mltreelib.data.dataset.Dataset.missing_vs_target",
    "ملتريليب_بيانات_داتاسيت_داتاسيت_يف": "mltreelib.data.dataset.Dataset.iv",
    "ملتريليب_بيانات_سكالينج_بوكسكوكس_لامبدا": "mltreelib.data.scaling.boxcox_lambda",
    "ملتريليب_بيانات_سكالينج_سجل_1_ب": "mltreelib.data.scaling.log1p",
    "ملتريليب_بيانات_سكالينج_فيتور_ترانسفورمير": "mltreelib.data.scaling.FeatureTransformer",
    "ملتريليب_بيانات_سكالينج_فيتور_ترانسفورمير_ترانسفورم": "mltreelib.data.scaling.FeatureTransformer.transform",
    "ملتريليب_بيانات_سكالينج_فيتور_ترانسفورمير_فيت": "mltreelib.data.scaling.FeatureTransformer.fit",
    "ملتريليب_بيانات_سكالينج_فيتور_ترانسفورمير_فيت_ترانسفورم": "mltreelib.data.scaling.FeatureTransformer.fit_transform",
    "ملتريليب_بيانات_سكالينج_فيتور_ترانسفورمير_ينفيرس_ترانسفورم": "mltreelib.data.scaling.FeatureTransformer.inverse_transform",
    "ملتريليب_بيانات_سكالينج_مجمّع_فيتور_ترانسفورمير": "mltreelib.data.scaling.GroupedFeatureTransformer",
    "ملتريليب_بيانات_سكالينج_مجمّع_فيتور_ترانسفورمير_ترانسفورم": "mltreelib.data.scaling.GroupedFeatureTransformer.transform",
    "ملتريليب_بيانات_سكالينج_مجمّع_فيتور_ترانسفورمير_فيت": "mltreelib.data.scaling.GroupedFeatureTransformer.fit",
    "ملتريليب_بيانات_سكالينج_مجمّع_فيتور_ترانسفورمير_فيت_ترانسفورم": "mltreelib.data.scaling.GroupedFeatureTransformer.fit_transform",
    "ملتريليب_بيانات_سكالينج_مجمّع_فيتور_ترانسفورمير_ينفيرس_ترانسفورم": "mltreelib.data.scaling.GroupedFeatureTransformer.inverse_transform",
    "ملتريليب_بيانات_سكالينج_يوجوهنسون_لامبدا": "mltreelib.data.scaling.yeojohnson_lambda",
    "ملتريليب_بيانات_قسّم_ترين_تيست_قسّم": "mltreelib.data.split.train_test_split",
    "ملتريليب_بيانات_قسّم_ترين_فال_تيست_قسّم": "mltreelib.data.split.train_val_test_split",
    "ملتريليب_بيانات_قسّم_خذ": "mltreelib.data.split.take",
    "ملتريليب_بيانات_قسّم_ريبيتيد_كفولد": "mltreelib.data.split.repeated_kfold",
    "ملتريليب_بيانات_قسّم_كفولد": "mltreelib.data.split.kfold",
    "ملتريليب_داتاسيتس_حمّل_داتاسيت": "mltreelib.datasets.load_dataset",
    "ملتريليب_داتاسيتس_حمّل_سورفيفال_داتاسيت": "mltreelib.datasets.load_survival_dataset",
    "ملتريليب_داتاسيتس_حمّل_وبليفت_داتاسيت": "mltreelib.datasets.load_uplift_dataset",
    "ملتريليب_داتاسيتس_حمّل_ونلين_ريتيل_ي": "mltreelib.datasets.load_online_retail_ii",
    "ملتريليب_داتاسيتس_داتاسيت_مسار": "mltreelib.datasets.dataset_path",
    "ملتريليب_داتاسيتس_داتاسيت_ميتاداتا": "mltreelib.datasets.dataset_metadata",
    "ملتريليب_داتاسيتس_دونلود_داتاسيت": "mltreelib.datasets.download_dataset",
    "ملتريليب_داتاسيتس_قائمة_افيلابل_داتاسيتس": "mltreelib.datasets.list_available_datasets",
    "ملتريليب_داتاسيتس_قائمة_داتاسيتس": "mltreelib.datasets.list_datasets",
    "ملتريليب_داتاسيتس_هل_وفلين": "mltreelib.datasets.is_offline",
    "ملتريليب_روليس_رول_لادير": "mltreelib.rules.rule_ladder",
    "ملتريليب_روليس_رول_موديل": "mltreelib.rules.RuleModel",
    "ملتريليب_روليس_رول_موديل_إعداد": "mltreelib.rules.RuleModel.config",
    "ملتريليب_روليس_رول_موديل_إلى_بايتات": "mltreelib.rules.RuleModel.to_bytes",
    "ملتريليب_روليس_رول_موديل_إلى_جسون": "mltreelib.rules.RuleModel.to_json",
    "ملتريليب_روليس_رول_موديل_بريديكت": "mltreelib.rules.RuleModel.predict",
    "ملتريليب_روليس_رول_موديل_حمّل": "mltreelib.rules.RuleModel.load",
    "ملتريليب_روليس_رول_موديل_رول_ميتريكس": "mltreelib.rules.RuleModel.rule_metrics",
    "ملتريليب_روليس_رول_موديل_ساف": "mltreelib.rules.RuleModel.save",
    "ملتريليب_روليس_رول_موديل_فروم_بايتات": "mltreelib.rules.RuleModel.from_bytes",
    "ملتريليب_روليس_رول_موديل_فروم_جسون": "mltreelib.rules.RuleModel.from_json",
    "ملتريليب_روليس_رول_موديل_فيت": "mltreelib.rules.RuleModel.fit",
    "ملتريليب_روليس_رول_نتيجة": "mltreelib.rules.RuleResult",
    "ملتريليب_روليس_رول_يكسبلاناتيون": "mltreelib.rules.RuleExplanation",
    "ملتريليب_روليس_رول_يكسبلاناتيون_فيديليتي_عند": "mltreelib.rules.RuleExplanation.fidelity_on",
    "ملتريليب_روليس_يكسبلين_روليس": "mltreelib.rules.explain_rules",
    "ملتريليب_ريبورت_بويلد_ريبورت": "mltreelib.report.build_report",
    "ملتريليب_ريبورت_موديل_ريبورت": "mltreelib.report.ModelReport",
    "ملتريليب_ريبورت_موديل_ريبورت_إلى_جسون": "mltreelib.report.ModelReport.to_json",
    "ملتريليب_ريبورت_موديل_ريبورت_إلى_قاموس": "mltreelib.report.ModelReport.to_dict",
    "ملتريليب_ريبورت_موديل_ريبورت_إلى_ماركدون": "mltreelib.report.ModelReport.to_markdown",
    "ملتريليب_ريبورت_موديل_ريبورت_إلى_نص": "mltreelib.report.ModelReport.to_text",
    "ملتريليب_ريبورت_موديل_ريبورت_فروم_جسون": "mltreelib.report.ModelReport.from_json",
    "ملتريليب_ريبورت_موديل_ريبورت_فروم_قاموس": "mltreelib.report.ModelReport.from_dict",
    "ملتريليب_كاليبراتيون_يسوتونيك_كاليبراتور": "mltreelib.calibration.IsotonicCalibrator",
    "ملتريليب_كاليبراتيون_يسوتونيك_كاليبراتور_بريديكت": "mltreelib.calibration.IsotonicCalibrator.predict",
    "ملتريليب_كاليبراتيون_يسوتونيك_كاليبراتور_فيت": "mltreelib.calibration.IsotonicCalibrator.fit",
    "ملتريليب_كلوستير_كلوستير_تري": "mltreelib.cluster.ClusterTree",
    "ملتريليب_كلوستير_كلوستير_موديل": "mltreelib.cluster.ClusterModel",
    "ملتريليب_كلوستير_كلوستير_موديل_إعداد": "mltreelib.cluster.ClusterModel.config",
    "ملتريليب_كلوستير_كلوستير_موديل_بريديكت": "mltreelib.cluster.ClusterModel.predict",
    "ملتريليب_كلوستير_كلوستير_موديل_روليس": "mltreelib.cluster.ClusterModel.rules",
    "ملتريليب_كلوستير_كلوستير_موديل_سوماري": "mltreelib.cluster.ClusterModel.summary",
    "ملتريليب_كلوستير_كلوستير_موديل_فيت": "mltreelib.cluster.ClusterModel.fit",
    "ملتريليب_كلوستير_كلوستير_موديل_فيت_بريديكت": "mltreelib.cluster.ClusterModel.fit_predict",
    "ملتريليب_كلوستير_كلوستير_نتيجة": "mltreelib.cluster.ClusterResult",
    "ملتريليب_كومبونينتس_كومبونينت_موديل": "mltreelib.components.ComponentModel",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_إعداد": "mltreelib.components.ComponentModel.config",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_إلى_بايتات": "mltreelib.components.ComponentModel.to_bytes",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_إلى_جسون": "mltreelib.components.ComponentModel.to_json",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_ترانسفورم": "mltreelib.components.ComponentModel.transform",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_حمّل": "mltreelib.components.ComponentModel.load",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_ريكونستروكت": "mltreelib.components.ComponentModel.reconstruct",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_ساف": "mltreelib.components.ComponentModel.save",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_ستشميد_ليمان": "mltreelib.components.ComponentModel.schmid_leiman",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_سكور_سامبليس": "mltreelib.components.ComponentModel.score_samples",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_فروم_بايتات": "mltreelib.components.ComponentModel.from_bytes",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_فروم_جسون": "mltreelib.components.ComponentModel.from_json",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_فيت": "mltreelib.components.ComponentModel.fit",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_فيت_ترانسفورم": "mltreelib.components.ComponentModel.fit_transform",
    "ملتريليب_كومبونينتس_كومبونينت_موديل_ينفيرس_ترانسفورم": "mltreelib.components.ComponentModel.inverse_transform",
    "ملتريليب_كومبونينتس_كومبونينت_نتيجة": "mltreelib.components.ComponentResult",
    "ملتريليب_موديلس_ديستريبوتيونس_إلى_كوانتيليس": "mltreelib.models.distributions_to_quantiles",
    "ملتريليب_موديلس_هيستوجرامس_إلى_كوانتيليس": "mltreelib.models.histograms_to_quantiles",
    "ملتريليب_ميتريكس_ريبورت_سورفيفال_ثريشولد": "mltreelib.metrics_report.survival_threshold",
    "ملتريليب_ميتريكس_ريبورت_ميتريكس_ريبورت": "mltreelib.metrics_report.MetricsReport",
    "ملتريليب_ميتريكس_ريبورت_ميتريكس_ريبورت_2": "mltreelib.metrics_report.metrics_report",
    "ملتريليب_ميتريكس_ريبورت_ميتريكس_ريبورت_إلى_جسون": "mltreelib.metrics_report.MetricsReport.to_json",
    "ملتريليب_ميتريكس_ريبورت_ميتريكس_ريبورت_إلى_قاموس": "mltreelib.metrics_report.MetricsReport.to_dict",
    "ملتريليب_ميتريكس_ريبورت_ميتريكس_ريبورت_إلى_ماركدون": "mltreelib.metrics_report.MetricsReport.to_markdown",
    "ملتريليب_ميتريكس_ريبورت_ميتريكس_ريبورت_إلى_نص": "mltreelib.metrics_report.MetricsReport.to_text",
    "ملتريليب_ميتريكس_ريبورت_وبليفت_ثريشولد": "mltreelib.metrics_report.uplift_threshold",
}

MLTREELIB_CONSTS = {
    "ملتريليب_TYPE_تشيكينج": "mltreelib.TYPE_CHECKING",
    "ملتريليب_بيانات_قسّم_ROUND_HALF_UP": "mltreelib.data.split.ROUND_HALF_UP",
    "ملتريليب_داتاسيتس_ونلين_ريتيل_II_URL": "mltreelib.datasets.ONLINE_RETAIL_II_URL",
    "ملتريليب_داتاسيتس_ونلين_ريتيل_II_شا256": "mltreelib.datasets.ONLINE_RETAIL_II_SHA256",
}

IMPORT_MODULES = ['mltreelib', 'mltreelib.anomaly', 'mltreelib.calibration', 'mltreelib.cluster', 'mltreelib.components', 'mltreelib.data.access', 'mltreelib.data.assoc', 'mltreelib.data.binning', 'mltreelib.data.dataset', 'mltreelib.data.profile', 'mltreelib.data.scaling', 'mltreelib.data.split', 'mltreelib.datasets', 'mltreelib.metrics_report', 'mltreelib.models', 'mltreelib.plots', 'mltreelib.report', 'mltreelib.rules']
IMPORT_CHECK = r"(?<![\w.])(?:mltreelib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MLTREELIB_HELP = [
    "# mltreelib - مكتبة mltreelib للغة APL",
]

_MLTREELIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mltreelib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MLTREELIB_CONSTS:
        return MLTREELIB_CONSTS[word]
    if word in MLTREELIB_FUNCS:
        return MLTREELIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MLTREELIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MLTREELIB_TOKEN.sub(_mltreelib_replace, text)
