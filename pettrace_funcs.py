"""مولّد تلقائياً — مكتبة pettrace لـ APL.

مكتبة pettrace للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pettrace، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PETTRACE_FUNCS = {
    "بيت_تريس_ارتيفاكت_وبلود_سجل_ريبورت_ارتيفاكتس": "pettrace.artifact_upload.log_report_artifacts",
    "بيت_تريس_ارتيفاكت_وبلود_كومباكت_جسون_وبلودس": "pettrace.artifact_upload.compact_json_uploads",
    "بيت_تريس_بيانات_بينتشمارك_حمّل": "pettrace.data.benchmark.load",
    "بيت_تريس_بيانات_بينتشمارك_داتاسيت": "pettrace.data.benchmark.Dataset",
    "بيت_تريس_بيانات_بينتشمارك_داتاسيت_قسّم": "pettrace.data.benchmark.Dataset.split",
    "بيت_تريس_بيانات_بينتشمارك_فروم_دير": "pettrace.data.benchmark.from_dir",
    "بيت_تريس_بيانات_بينتشمارك_فوتو": "pettrace.data.benchmark.Photo",
    "بيت_تريس_بيانات_ترينينج": "pettrace.data.training",
    "بيت_تريس_بيانات_دوجس_من_ث_ورلد": "pettrace.data.dogs_of_the_world",
    "بيت_تريس_بيانات_ريفينيد_ساورسيس_ترينينج_داتاسيت": "pettrace.data.refined_sources.TrainingDataset",
    "بيت_تريس_بيانات_ريفينيد_ساورسيس_حمّل_ترينينج": "pettrace.data.refined_sources.load_training",
    "بيت_تريس_بيانات_ريفينيد_ساورسيس_حمّل_ريفينيد_ساورك": "pettrace.data.refined_sources.load_refined_source",
    "بيت_تريس_بيانات_ريفينيد_ساورسيس_ريفينيد_ساورك": "pettrace.data.refined_sources.RefinedSource",
    "بيت_تريس_بيانات_ريفينيد_ساورسيس_ريفينيد_ساورك_شاردس": "pettrace.data.refined_sources.RefinedSource.shards",
    "بيت_تريس_بيانات_ريفينيد_ساورسيس_ريفينيد_ساورك_ميتاداتا": "pettrace.data.refined_sources.RefinedSource.metadata",
    "بيت_تريس_بيانات_سنابشوتس_بريباريد_داتاسيت": "pettrace.data.snapshots.PreparedDataset",
    "بيت_تريس_بيانات_سنابشوتس_حمّل_بريباريد": "pettrace.data.snapshots.load_prepared",
    "بيت_تريس_بيانات_سنابشوتس_حمّل_ترينينج": "pettrace.data.snapshots.load_training",
    "بيت_تريس_بيانات_فولوم_ترينينج_فولوم": "pettrace.data.volume.training_volume",
    "بيت_تريس_بيانات_فولوم_داتاسيت_كوفيراج": "pettrace.data.volume.dataset_coverage",
    "بيت_تريس_بيانات_فيريفيكاتيون_شا_256": "pettrace.data.verification.sha256",
    "بيت_تريس_بيانات_فيريفيكاتيون_فيريفيكاتيون_سيسيون": "pettrace.data.verification.verification_session",
    "بيت_تريس_بيانات_لابيليد_كاتس_ين_ث_ويلد": "pettrace.data.labeled_cats_in_the_wild",
    "بيت_تريس_تراكينج_برودوكتيون_كونتيكست": "pettrace.tracking.production_context",
    "بيت_تريس_تراكينج_بوبليش_يفالواتيون": "pettrace.tracking.publish_evaluation",
    "بيت_تريس_تراكينج_تراكينج_شغّل_ورل": "pettrace.tracking.tracking_run_url",
    "بيت_تريس_تراكينج_تراكينج_كونتيكست": "pettrace.tracking.tracking_context",
    "بيت_تريس_تراكينج_تراكينج_كونفيجوريد": "pettrace.tracking.tracking_configured",
    "بيت_تريس_تراكينج_ساف_بروفينانك": "pettrace.tracking.save_provenance",
    "بيت_تريس_تراكينج_ساورك_يدينتيتي": "pettrace.tracking.source_identity",
    "بيت_تريس_ترينينج_تريبليت_إعداد": "pettrace.training.triplet.Config",
    "بيت_تريس_ترينينج_تريبليت_باتش_هارد_تريبليت": "pettrace.training.triplet.batch_hard_triplet",
    "بيت_تريس_ترينينج_تريبليت_بروجيكت": "pettrace.training.triplet.project",
    "بيت_تريس_ترينينج_تريبليت_بك_باتش": "pettrace.training.triplet.pk_batch",
    "بيت_تريس_ترينينج_تريبليت_رأس": "pettrace.training.triplet.Head",
    "بيت_تريس_ترينينج_تريبليت_رأس_فوروارد": "pettrace.training.triplet.Head.forward",
    "بيت_تريس_ترينينج_تريبليت_سيد_كل": "pettrace.training.triplet.seed_all",
    "بيت_تريس_ترينينج_تريبليت_فاست_ير": "pettrace.training.triplet.fast_eer",
    "بيت_تريس_ترينينج_تريبليت_فاليداتيون_سكور": "pettrace.training.triplet.validation_score",
    "بيت_تريس_ترينينج_تريبليت_فيت": "pettrace.training.triplet.fit",
    "بيت_تريس_ترينينج_تريبليت_يكسبورت_ينكودير": "pettrace.training.triplet.export_encoder",
    "بيت_تريس_ترينينج_فيتوريس_فيتور_ذاكرة_مؤقتة": "pettrace.training.features.feature_cache",
    "بيت_تريس_ترينينج_لورا_إعداد": "pettrace.training.lora.Config",
    "بيت_تريس_ترينينج_لورا_بريباريد_بريبروسيسور": "pettrace.training.lora.PreparedPreprocessor",
    "بيت_تريس_ترينينج_لورا_بريباريد_بريبروسيسور_بيكسيلس": "pettrace.training.lora.PreparedPreprocessor.pixels",
    "بيت_تريس_ترينينج_لورا_بريباريد_بريبروسيسور_فاليدات": "pettrace.training.lora.PreparedPreprocessor.validate",
    "بيت_تريس_ترينينج_لورا_بريباريد_بريبروسيسور_يماج": "pettrace.training.lora.PreparedPreprocessor.image",
    "بيت_تريس_ترينينج_لورا_بويلد_ينكودير": "pettrace.training.lora.build_encoder",
    "بيت_تريس_ترينينج_لورا_ترينابل_باراميتيرس": "pettrace.training.lora.trainable_parameters",
    "بيت_تريس_ترينينج_لورا_حمّل_ادابتير": "pettrace.training.lora.load_adapter",
    "بيت_تريس_ترينينج_لورا_حمّل_فروزين_ي_3_رأس": "pettrace.training.lora.load_frozen_e3_head",
    "بيت_تريس_ترينينج_لورا_فيت": "pettrace.training.lora.fit",
    "بيت_تريس_ترينينج_لورا_كونترول_يكويفالينك": "pettrace.training.lora.control_equivalence",
    "بيت_تريس_ترينينج_لورا_لو_RA_لينير": "pettrace.training.lora.LoRALinear",
    "بيت_تريس_ترينينج_لورا_لو_RA_لينير_فوروارد": "pettrace.training.lora.LoRALinear.forward",
    "بيت_تريس_ترينينج_لورا_لو_RA_لينير_ميرج": "pettrace.training.lora.LoRALinear.merge",
    "بيت_تريس_ترينينج_لورا_ميرج_لورا": "pettrace.training.lora.merge_lora",
    "بيت_تريس_ترينينج_لورا_يكسبورت_ينكودير": "pettrace.training.lora.export_encoder",
    "بيت_تريس_ترينينج_لورا_ينجيكت_لورا": "pettrace.training.lora.inject_lora",
    "بيت_تريس_ترينينج_لورا_ينكودير": "pettrace.training.lora.Encoder",
    "بيت_تريس_ترينينج_لورا_ينكودير_فوروارد": "pettrace.training.lora.Encoder.forward",
    "بيت_تريس_كلي_مين": "pettrace.cli.main",
    "بيت_تريس_كلي_يفالوات_مين": "pettrace.cli.evaluate_main",
    "بيت_تريس_موديلس_ارتيفاكتس_حمّل_موديل": "pettrace.models.artifacts.load_model",
    "بيت_تريس_موديلس_ارتيفاكتس_دونلود_موديل": "pettrace.models.artifacts.download_model",
    "بيت_تريس_موديلس_ارتيفاكتس_ريجيستري_فيرسيون": "pettrace.models.artifacts.registry_version",
    "بيت_تريس_موديلس_ارتيفاكتس_ملف_هاشيس": "pettrace.models.artifacts.file_hashes",
    "بيت_تريس_موديلس_ارتيفاكتس_موديل": "pettrace.models.artifacts.Model",
    "بيت_تريس_موديلس_ارتيفاكتس_موديل_دير": "pettrace.models.artifacts.model_dir",
    "بيت_تريس_موديلس_بيبيلين_بيبيلين": "pettrace.models.pipeline.Pipeline",
    "بيت_تريس_موديلس_بيبيلين_بيبيلين_بريبروسيس": "pettrace.models.pipeline.Pipeline.preprocess",
    "بيت_تريس_موديلس_بيبيلين_بيبيلين_يمبيد": "pettrace.models.pipeline.Pipeline.embed",
    "بيت_تريس_موديلس_بيبيلين_ديتيكتور": "pettrace.models.pipeline.Detector",
    "بيت_تريس_موديلس_بيبيلين_ديتيكتور_بوكس": "pettrace.models.pipeline.Detector.box",
    "بيت_تريس_موديلس_بيبيلين_ديتيكتور_كروب": "pettrace.models.pipeline.Detector.crop",
    "بيت_تريس_موديلس_بيبيلين_ديتيكتور_ليتيربوكس": "pettrace.models.pipeline.Detector.letterbox",
    "بيت_تريس_موديلس_جولدين_جولدين_يماجيس": "pettrace.models.golden.golden_images",
    "بيت_تريس_موديلس_جولدين_فينجيربرينت": "pettrace.models.golden.fingerprint",
    "بيت_تريس_موديلس_جولدين_كومبار": "pettrace.models.golden.compare",
    "بيت_تريس_موديلس_كليب_ريفيرينك_جلب_يمبيدينج": "pettrace.models.clip_reference.get_embedding",
    "بيت_تريس_موديلس_كودا_تشيك_كودا_ينفيرونمينت": "pettrace.models.cuda.check_cuda_environment",
    "بيت_تريس_موديلس_كودا_كودا_سيسيون": "pettrace.models.cuda.cuda_session",
    "بيت_تريس_وي_تاسك": "pettrace.ui.task",
    "بيت_تريس_وي_ماركدون_تابل": "pettrace.ui.markdown_table",
    "بيت_تريس_وي_يبوتش_بروجريس": "pettrace.ui.EpochProgress",
    "بيت_تريس_وي_يبوتش_بروجريس_أغلق": "pettrace.ui.EpochProgress.close",
    "بيت_تريس_وي_يبوتش_بروجريس_حدّث": "pettrace.ui.EpochProgress.update",
    "بيت_تريس_يفالواتيون_اتريبوتيس_اتريبوت_ذاكرة_مؤقتة_يدينتيتي": "pettrace.evaluation.attributes.attribute_cache_identity",
    "بيت_تريس_يفالواتيون_اتريبوتيس_اليجن_اتريبوتيس": "pettrace.evaluation.attributes.align_attributes",
    "بيت_تريس_يفالواتيون_اتريبوتيس_بارس_اتريبوتيس": "pettrace.evaluation.attributes.parse_attributes",
    "بيت_تريس_يفالواتيون_اتريبوتيس_حمّل_اتريبوت_ذاكرة_مؤقتة": "pettrace.evaluation.attributes.load_attribute_cache",
    "بيت_تريس_يفالواتيون_اتريبوتيس_ساف_اتريبوت_ذاكرة_مؤقتة": "pettrace.evaluation.attributes.save_attribute_cache",
    "بيت_تريس_يفالواتيون_اتريبوتيس_فاليدات_اتريبوتيس": "pettrace.evaluation.attributes.validate_attributes",
    "بيت_تريس_يفالواتيون_اتريبوتيس_قوين_اتريبوت_يكستراكتور": "pettrace.evaluation.attributes.QwenAttributeExtractor",
    "بيت_تريس_يفالواتيون_اتريبوتيس_قوين_اتريبوت_يكستراكتور_يكستراكت_كثير": "pettrace.evaluation.attributes.QwenAttributeExtractor.extract_many",
    "بيت_تريس_يفالواتيون_اتريبوتيس_يكستراكت_اتريبوت_ذاكرة_مؤقتة": "pettrace.evaluation.attributes.extract_attribute_cache",
    "بيت_تريس_يفالواتيون_اتريبوتيس_يولو_كروب": "pettrace.evaluation.attributes.yolo_crop",
    "بيت_تريس_يفالواتيون_ريرانكينج_اتريبوت_سيميلاريتي": "pettrace.evaluation.reranking.attribute_similarity",
    "بيت_تريس_يفالواتيون_ريرانكينج_جاتيد_توبك_ريرانك": "pettrace.evaluation.reranking.gated_topk_rerank",
    "بيت_تريس_يفالواتيون_ريرانكينج_ريرانك_يفالواتيون": "pettrace.evaluation.reranking.rerank_evaluation",
    "بيت_تريس_يفالواتيون_ريرانكينج_كاليبرات": "pettrace.evaluation.reranking.calibrate",
    "بيت_تريس_يفالواتيون_ريسيرتش_بوبليك_تيست_داتاسيت": "pettrace.evaluation.research.public_test_dataset",
    "بيت_تريس_يفالواتيون_ريسيرتش_بوبليك_قسّم_داتاسيت": "pettrace.evaluation.research.public_split_dataset",
    "بيت_تريس_يفالواتيون_ريسيرتش_ريفينيد_بوبليك_ريسيبت": "pettrace.evaluation.research.refined_public_receipt",
    "بيت_تريس_يفالواتيون_ريسيرتش_ساف_بينتشمارك_كومباريسون": "pettrace.evaluation.research.save_benchmark_comparison",
    "بيت_تريس_يفالواتيون_فيجوريس_بير_انيمال_تابل": "pettrace.evaluation.figures.per_animal_table",
    "بيت_تريس_يفالواتيون_فيجوريس_رانك_1_بير_انيمال": "pettrace.evaluation.figures.rank1_per_animal",
    "بيت_تريس_يفالواتيون_فيجوريس_رانكينج_ميتريكس": "pettrace.evaluation.figures.ranking_metrics",
    "بيت_تريس_يفالواتيون_فيجوريس_ريتريفال_يكسامبليس": "pettrace.evaluation.figures.retrieval_examples",
    "بيت_تريس_يفالواتيون_فيجوريس_ساف": "pettrace.evaluation.figures.save",
    "بيت_تريس_يفالواتيون_فيجوريس_سكور_ديستريبوتيون": "pettrace.evaluation.figures.score_distribution",
    "بيت_تريس_يفالواتيون_فيجوريس_سوماري": "pettrace.evaluation.figures.summary",
    "بيت_تريس_يفالواتيون_فيجوريس_سيميلاريتي_ماتريكس": "pettrace.evaluation.figures.similarity_matrix",
    "بيت_تريس_يفالواتيون_فيجوريس_كمك": "pettrace.evaluation.figures.cmc",
    "بيت_تريس_يفالواتيون_فيجوريس_كومباريسون_فيجور": "pettrace.evaluation.figures.comparison_figure",
    "بيت_تريس_يفالواتيون_فيجوريس_كونفوسيون": "pettrace.evaluation.figures.confusion",
    "بيت_تريس_يفالواتيون_فيجوريس_ميتريكس_تابل": "pettrace.evaluation.figures.metrics_table",
    "بيت_تريس_يفالواتيون_فيجوريس_يدينتيتي_لابيلس": "pettrace.evaluation.figures.identity_labels",
    "بيت_تريس_يفالواتيون_فيجوريس_يكسبلين": "pettrace.evaluation.figures.explain",
    "بيت_تريس_يفالواتيون_كور_ريبورت": "pettrace.evaluation.core.report",
    "بيت_تريس_يفالواتيون_كور_سجل_شغّل": "pettrace.evaluation.core.log_run",
    "بيت_تريس_يفالواتيون_كور_فلات_ميتريكس": "pettrace.evaluation.core.flat_metrics",
    "بيت_تريس_يفالواتيون_كور_يفالوات": "pettrace.evaluation.core.evaluate",
    "بيت_تريس_يفالواتيون_كور_يفالواتيون": "pettrace.evaluation.core.Evaluation",
    "بيت_تريس_يفالواتيون_كور_يمبيد": "pettrace.evaluation.core.embed",
    "بيت_تريس_يفالواتيون_ميتريكس_ريتريفال": "pettrace.evaluation.metrics.retrieval",
    "بيت_تريس_يفالواتيون_ميتريكس_زوج_سكوريس": "pettrace.evaluation.metrics.pair_scores",
    "بيت_تريس_يفالواتيون_ميتريكس_عند_ثريشولد": "pettrace.evaluation.metrics.at_threshold",
    "بيت_تريس_يفالواتيون_ميتريكس_ير": "pettrace.evaluation.metrics.eer",
    "بيت_تريس_يكسبيريمينتس_زيرو_شوت_بوبليش_ريسولتس": "pettrace.experiments.zero_shot.publish_results",
    "بيت_تريس_يكسبيريمينتس_زيرو_شوت_حمّل_بوبليكاتيون_ينبوت": "pettrace.experiments.zero_shot.load_publication_input",
    "بيت_تريس_يكسبيريمينتس_زيرو_شوت_ساف_بوبليكاتيون_ينبوت": "pettrace.experiments.zero_shot.save_publication_input",
    "بيت_تريس_يكسبيريمينتس_ي_1_ريسوم_بوبليكاتيون": "pettrace.experiments.e1.resume_publication",
    "بيت_تريس_يكسبيريمينتس_ي_1_ريكوير_ينفيرونمينت": "pettrace.experiments.e1.require_environment",
    "بيت_تريس_يكسبيريمينتس_ي_1_شغّل": "pettrace.experiments.e1.run",
    "بيت_تريس_يكسبيريمينتس_ي_1_مين": "pettrace.experiments.e1.main",
    "بيت_تريس_يكسبيريمينتس_ي_1_نوتيبوك_ارتيفاكتس": "pettrace.experiments.e1.notebook_artifacts",
    "بيت_تريس_يكسبيريمينتس_ي_2_اوديت_ديتيكتور": "pettrace.experiments.e2.audit_detector",
    "بيت_تريس_يكسبيريمينتس_ي_2_ريسوم_بوبليكاتيون": "pettrace.experiments.e2.resume_publication",
    "بيت_تريس_يكسبيريمينتس_ي_2_شغّل": "pettrace.experiments.e2.run",
    "بيت_تريس_يكسبيريمينتس_ي_2_مين": "pettrace.experiments.e2.main",
    "بيت_تريس_يكسبيريمينتس_ي_3_بوبليش_ريسولتس": "pettrace.experiments.e3.publish_results",
    "بيت_تريس_يكسبيريمينتس_ي_3_حمّل_بوبليشيد": "pettrace.experiments.e3.load_published",
    "بيت_تريس_يكسبيريمينتس_ي_3_حمّل_بينتشماركس": "pettrace.experiments.e3.load_benchmarks",
    "بيت_تريس_يكسبيريمينتس_ي_3_ريجيستير_كانديدات": "pettrace.experiments.e3.register_candidate",
    "بيت_تريس_يكسبيريمينتس_ي_3_سيليكت_فاليداتيون_كانديدات": "pettrace.experiments.e3.select_validation_candidate",
    "بيت_تريس_يكسبيريمينتس_ي_3_فروزين_كونترولس": "pettrace.experiments.e3.frozen_controls",
    "بيت_تريس_يكسبيريمينتس_ي_4_حمّل_كونترول_رأس": "pettrace.experiments.e4.load_control_head",
    "بيت_تريس_يكسبيريمينتس_ي_4_فروزين_كونترول": "pettrace.experiments.e4.frozen_control",
    "بيت_تريس_يكسبيريمينتس_ي_5_ابلي": "pettrace.experiments.e5.apply",
    "بيت_تريس_يكسبيريمينتس_ي_5_اس_يفالواتيون": "pettrace.experiments.e5.as_evaluation",
    "بيت_تريس_يكسبيريمينتس_ي_5_بوبليش_ريسولتس": "pettrace.experiments.e5.publish_results",
    "بيت_تريس_يكسبيريمينتس_ي_5_حمّل_فروزين_ي_4": "pettrace.experiments.e5.load_frozen_e4",
    "بيت_تريس_يكسبيريمينتس_ي_5_ساف_كومباريسون": "pettrace.experiments.e5.save_comparison",
    "بيت_تريس_يكسبيريمينتس_ي_5_سيليكت_كاليبراتيون": "pettrace.experiments.e5.select_calibration",
}

PETTRACE_CONSTS = {
    "بيت_تريس_ارتيفاكت_وبلود_CHUNK_BYTES": "pettrace.artifact_upload.CHUNK_BYTES",
    "بيت_تريس_بيانات_بينتشمارك_REPO": "pettrace.data.benchmark.REPO",
    "بيت_تريس_تراكينج_برودوكتيون_URI": "pettrace.tracking.PRODUCTION_URI",
    "بيت_تريس_تراكينج_بوبليكاتيون_TAG": "pettrace.tracking.PUBLICATION_TAG",
    "بيت_تريس_موديلس_جولدين_MAX_ABS_DIFF": "pettrace.models.golden.MAX_ABS_DIFF",
    "بيت_تريس_موديلس_جولدين_جولدين_SET_فيرسيون": "pettrace.models.golden.GOLDEN_SET_VERSION",
    "بيت_تريس_موديلس_جولدين_كوسين_MIN": "pettrace.models.golden.COSINE_MIN",
    "بيت_تريس_موديلس_كليب_ريفيرينك_MODEL_NAME": "pettrace.models.clip_reference.MODEL_NAME",
    "بيت_تريس_موديلس_كودا_بلوجين_BASE": "pettrace.models.cuda.PLUGIN_BASE",
    "بيت_تريس_موديلس_كودا_بلوجين_فيرسيون": "pettrace.models.cuda.PLUGIN_VERSION",
    "بيت_تريس_يفالواتيون_اتريبوتيس_MODEL_2B": "pettrace.evaluation.attributes.MODEL_2B",
    "بيت_تريس_يفالواتيون_اتريبوتيس_MODEL_4B": "pettrace.evaluation.attributes.MODEL_4B",
    "بيت_تريس_يفالواتيون_اتريبوتيس_برومبت": "pettrace.evaluation.attributes.PROMPT",
    "بيت_تريس_يفالواتيون_اتريبوتيس_برومبت_شا256": "pettrace.evaluation.attributes.PROMPT_SHA256",
    "بيت_تريس_يفالواتيون_اتريبوتيس_ستشيما_فيرسيون": "pettrace.evaluation.attributes.SCHEMA_VERSION",
    "بيت_تريس_يفالواتيون_ريسيرتش_بوبليك_REPO": "pettrace.evaluation.research.PUBLIC_REPO",
    "بيت_تريس_يفالواتيون_ريسيرتش_بوبليك_فيرسيون": "pettrace.evaluation.research.PUBLIC_VERSION",
    "بيت_تريس_يفالواتيون_ريسيرتش_بوبليك_فينجيربرينت": "pettrace.evaluation.research.PUBLIC_FINGERPRINT",
    "بيت_تريس_يفالواتيون_ريسيرتش_بوبليك_كوميت": "pettrace.evaluation.research.PUBLIC_COMMIT",
    "بيت_تريس_يفالواتيون_ريسيرتش_ريفينيد_بوبليك_REPO": "pettrace.evaluation.research.REFINED_PUBLIC_REPO",
    "بيت_تريس_يفالواتيون_ريسيرتش_ريفينيد_بوبليك_فيرسيون": "pettrace.evaluation.research.REFINED_PUBLIC_VERSION",
    "بيت_تريس_يفالواتيون_كور_يكسبيريمينت": "pettrace.evaluation.core.EXPERIMENT",
    "بيت_تريس_يكسبيريمينتس_ي_1_MODEL": "pettrace.experiments.e1.MODEL",
    "بيت_تريس_يكسبيريمينتس_ي_1_برودوكتيون_URI": "pettrace.experiments.e1.PRODUCTION_URI",
    "بيت_تريس_يكسبيريمينتس_ي_1_بريفات_REPO": "pettrace.experiments.e1.PRIVATE_REPO",
    "بيت_تريس_يكسبيريمينتس_ي_1_بريفات_فيرسيون": "pettrace.experiments.e1.PRIVATE_VERSION",
    "بيت_تريس_يكسبيريمينتس_ي_1_بريفات_كوميت": "pettrace.experiments.e1.PRIVATE_COMMIT",
    "بيت_تريس_يكسبيريمينتس_ي_1_ينكودير_شا256": "pettrace.experiments.e1.ENCODER_SHA256",
    "بيت_تريس_يكسبيريمينتس_ي_2_MODEL": "pettrace.experiments.e2.MODEL",
    "بيت_تريس_يكسبيريمينتس_ي_2_باسيلين_MODEL": "pettrace.experiments.e2.BASELINE_MODEL",
    "بيت_تريس_يكسبيريمينتس_ي_2_بريفات_فيرسيون": "pettrace.experiments.e2.PRIVATE_VERSION",
    "بيت_تريس_يكسبيريمينتس_ي_2_بريفات_كوميت": "pettrace.experiments.e2.PRIVATE_COMMIT",
    "بيت_تريس_يكسبيريمينتس_ي_2_ديتيكتور_شا256": "pettrace.experiments.e2.DETECTOR_SHA256",
    "بيت_تريس_يكسبيريمينتس_ي_2_ينكودير_شا256": "pettrace.experiments.e2.ENCODER_SHA256",
    "بيت_تريس_يكسبيريمينتس_ي_4_كونترول_HEAD_شا256": "pettrace.experiments.e4.CONTROL_HEAD_SHA256",
    "بيت_تريس_يكسبيريمينتس_ي_4_كونترول_MODEL_فيرسيون": "pettrace.experiments.e4.CONTROL_MODEL_VERSION",
    "بيت_تريس_يكسبيريمينتس_ي_4_كونترول_SEED": "pettrace.experiments.e4.CONTROL_SEED",
    "بيت_تريس_يكسبيريمينتس_ي_5_كونترول_EPOCH": "pettrace.experiments.e5.CONTROL_EPOCH",
    "بيت_تريس_يكسبيريمينتس_ي_5_كونترول_MODEL_LABEL": "pettrace.experiments.e5.CONTROL_MODEL_LABEL",
    "بيت_تريس_يكسبيريمينتس_ي_5_كونترول_MODEL_فيرسيون": "pettrace.experiments.e5.CONTROL_MODEL_VERSION",
    "بيت_تريس_يكسبيريمينتس_ي_5_كونترول_SEED": "pettrace.experiments.e5.CONTROL_SEED",
    "بيت_تريس_يكسبيريمينتس_ي_5_كونترول_فاليداتيون_MAP": "pettrace.experiments.e5.CONTROL_VALIDATION_MAP",
}

IMPORT_MODULES = ['pettrace', 'pettrace.artifact_upload', 'pettrace.cli', 'pettrace.data', 'pettrace.data.benchmark', 'pettrace.data.refined_sources', 'pettrace.data.snapshots', 'pettrace.data.verification', 'pettrace.data.volume', 'pettrace.evaluation.attributes', 'pettrace.evaluation.core', 'pettrace.evaluation.figures', 'pettrace.evaluation.metrics', 'pettrace.evaluation.reranking', 'pettrace.evaluation.research', 'pettrace.experiments.e1', 'pettrace.experiments.e2', 'pettrace.experiments.e3', 'pettrace.experiments.e4', 'pettrace.experiments.e5', 'pettrace.experiments.zero_shot', 'pettrace.models.artifacts', 'pettrace.models.clip_reference', 'pettrace.models.cuda', 'pettrace.models.golden', 'pettrace.models.pipeline', 'pettrace.tracking', 'pettrace.training.features', 'pettrace.training.lora', 'pettrace.training.triplet', 'pettrace.ui']
IMPORT_CHECK = r"(?<![\w.])(?:pettrace)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PETTRACE_HELP = [
    "# pettrace - مكتبة pettrace للغة APL",
]

_PETTRACE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pettrace_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PETTRACE_CONSTS:
        return PETTRACE_CONSTS[word]
    if word in PETTRACE_FUNCS:
        return PETTRACE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PETTRACE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PETTRACE_TOKEN.sub(_pettrace_replace, text)
