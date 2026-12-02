"""مولّد تلقائياً — مكتبة simplemma لـ APL.

اشتقاق الكلمات.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية simplemma، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SIMPLEMMA_FUNCS = {
    "سيمبل_ليما_توكين_سامبلير_أساس_توكين_سامبلير": "simplemma.token_sampler.BaseTokenSampler",
    "سيمبل_ليما_توكين_سامبلير_أساس_توكين_سامبلير_عينة_نص": "simplemma.token_sampler.BaseTokenSampler.sample_text",
    "سيمبل_ليما_توكين_سامبلير_توكين_سامبلير": "simplemma.token_sampler.TokenSampler",
    "سيمبل_ليما_توكين_سامبلير_توكين_سامبلير_عينة_توكينس": "simplemma.token_sampler.TokenSampler.sample_tokens",
    "سيمبل_ليما_توكين_سامبلير_توكين_سامبلير_عينة_نص": "simplemma.token_sampler.TokenSampler.sample_text",
    "سيمبل_ليما_توكين_سامبلير_ريلاكسيد_موست_كومون_توكين_سامبلير": "simplemma.token_sampler.RelaxedMostCommonTokenSampler",
    "سيمبل_ليما_توكين_سامبلير_موست_كومون_توكين_سامبلير": "simplemma.token_sampler.MostCommonTokenSampler",
    "سيمبل_ليما_توكين_سامبلير_موست_كومون_توكين_سامبلير_عينة_توكينس": "simplemma.token_sampler.MostCommonTokenSampler.sample_tokens",
    "سيمبل_ليما_توكينيزير_توكينيزير": "simplemma.tokenizer.Tokenizer",
    "سيمبل_ليما_توكينيزير_توكينيزير_قسّم_نص": "simplemma.tokenizer.Tokenizer.split_text",
    "سيمبل_ليما_توكينيزير_ريجيكس_توكينيزير": "simplemma.tokenizer.RegexTokenizer",
    "سيمبل_ليما_توكينيزير_ريجيكس_توكينيزير_قسّم_نص": "simplemma.tokenizer.RegexTokenizer.split_text",
    "سيمبل_ليما_توكينيزير_سيمبل_توكينيزير": "simplemma.tokenizer.simple_tokenizer",
    "سيمبل_ليما_ستراتيجيس_ابوستروف_باونداري_ابوستروف_باونداري_ستراتيجي": "simplemma.strategies.apostrophe_boundary.ApostropheBoundaryStrategy",
    "سيمبل_ليما_ستراتيجيس_ابوستروف_باونداري_ابوستروف_باونداري_ستراتيجي_جلب_ليما": "simplemma.strategies.apostrophe_boundary.ApostropheBoundaryStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_افتراضي_افتراضي_ستراتيجي": "simplemma.strategies.default.DefaultStrategy",
    "سيمبل_ليما_ستراتيجيس_افتراضي_افتراضي_ستراتيجي_جلب_ليما": "simplemma.strategies.default.DefaultStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_افتراضي_افتراضي_ستراتيجي_يس_ديكتيوناري_ميمبير": "simplemma.strategies.default.DefaultStrategy.is_dictionary_member",
    "سيمبل_ليما_ستراتيجيس_افيكس_ديكومبوسيتيون_افيكس_ديكومبوسيتيون_ستراتيجي": "simplemma.strategies.affix_decomposition.AffixDecompositionStrategy",
    "سيمبل_ليما_ستراتيجيس_افيكس_ديكومبوسيتيون_افيكس_ديكومبوسيتيون_ستراتيجي_جلب_ليما": "simplemma.strategies.affix_decomposition.AffixDecompositionStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_بريفيكس_ديكومبوسيتيون_بريفيكس_ديكومبوسيتيون_ستراتيجي": "simplemma.strategies.prefix_decomposition.PrefixDecompositionStrategy",
    "سيمبل_ليما_ستراتيجيس_بريفيكس_ديكومبوسيتيون_بريفيكس_ديكومبوسيتيون_ستراتيجي_جلب_ليما": "simplemma.strategies.prefix_decomposition.PrefixDecompositionStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_جريدي_ديكتيوناري_لوكوب_جريدي_أدنى_طول": "simplemma.strategies.greedy_dictionary_lookup.greedy_min_length",
    "سيمبل_ليما_ستراتيجيس_جريدي_ديكتيوناري_لوكوب_جريدي_ديكتيوناري_لوكوب_ستراتيجي": "simplemma.strategies.greedy_dictionary_lookup.GreedyDictionaryLookupStrategy",
    "سيمبل_ليما_ستراتيجيس_جريدي_ديكتيوناري_لوكوب_جريدي_ديكتيوناري_لوكوب_ستراتيجي_جلب_ليما": "simplemma.strategies.greedy_dictionary_lookup.GreedyDictionaryLookupStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_بت_ابلي_بت": "simplemma.strategies.defaultrules.pt.apply_pt",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_جينيريك_ابلي_روليس": "simplemma.strategies.defaultrules.generic.apply_rules",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_دي_ابلي_دي": "simplemma.strategies.defaultrules.de.apply_de",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_رو_ابلي_رو": "simplemma.strategies.defaultrules.ro.apply_ro",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_رو_ابلي_رو_2": "simplemma.strategies.defaultrules.ru.apply_ru",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_سف_ابلي_سف": "simplemma.strategies.defaultrules.sv.apply_sv",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_سك_ابلي_سك": "simplemma.strategies.defaultrules.sk.apply_sk",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_سل_ابلي_سل": "simplemma.strategies.defaultrules.sl.apply_sl",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_في_ابلي_في": "simplemma.strategies.defaultrules.fi.apply_fi",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_كا_ابلي_كا": "simplemma.strategies.defaultrules.ka.apply_ka",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_كس_ابلي_كس": "simplemma.strategies.defaultrules.cs.apply_cs",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_لا_ابلي_لا": "simplemma.strategies.defaultrules.la.apply_la",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_لف_ابلي_لف": "simplemma.strategies.defaultrules.lv.apply_lv",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_مس_ابلي_مس": "simplemma.strategies.defaultrules.ms.apply_ms",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_ن_ابلي_ن": "simplemma.strategies.defaultrules.nn.apply_nn",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_نل_ابلي_نل": "simplemma.strategies.defaultrules.nl.apply_nl",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_وك_ابلي_وك": "simplemma.strategies.defaultrules.uk.apply_uk",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_يت_ابلي_يت": "simplemma.strategies.defaultrules.et.apply_et",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_يس_ابلي_يس": "simplemma.strategies.defaultrules.es.apply_es",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_يس_ابلي_يس_2": "simplemma.strategies.defaultrules.is_.apply_is",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_ين_ابلي_ين": "simplemma.strategies.defaultrules.en.apply_en",
    "سيمبل_ليما_ستراتيجيس_ديفاولتروليس_يو_ابلي_يو": "simplemma.strategies.defaultrules.eo.apply_eo",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناري_لوكوب_ديكتيوناري_لوكوب_ستراتيجي": "simplemma.strategies.dictionary_lookup.DictionaryLookupStrategy",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناري_لوكوب_ديكتيوناري_لوكوب_ستراتيجي_جلب_ليما": "simplemma.strategies.dictionary_lookup.DictionaryLookupStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناري_لوكوب_ديكتيوناري_لوكوب_ستراتيجي_يس_ديكتيوناري_ميمبير": "simplemma.strategies.dictionary_lookup.DictionaryLookupStrategy.is_dictionary_member",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناري_لوكوب_ديكتيوناري_لوكوب_ستراتيجي_يكساكت_ليما": "simplemma.strategies.dictionary_lookup.DictionaryLookupStrategy.exact_lemma",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_تدفق_ديكتيوناري_فاكتوري_تدفق_ديكتيوناري_فاكتوري": "simplemma.strategies.dictionaries.stream_dictionary_factory.StreamDictionaryFactory",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_تدفق_ديكتيوناري_فاكتوري_تدفق_طبّق": "simplemma.strategies.dictionaries.stream_dictionary_factory.StreamMap",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_تري_ديكتيوناري_فاكتوري_بايتات_تري": "simplemma.strategies.dictionaries.trie_dictionary_factory.BytesTrie",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_تري_ديكتيوناري_فاكتوري_تري_ديكتيوناري_فاكتوري": "simplemma.strategies.dictionaries.trie_dictionary_factory.TrieDictionaryFactory",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_تري_ديكتيوناري_فاكتوري_تري_وراب_قاموس": "simplemma.strategies.dictionaries.trie_dictionary_factory.TrieWrapDict",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_افتراضي_ديكتيوناري_فاكتوري": "simplemma.strategies.dictionaries.dictionary_factory.DefaultDictionaryFactory",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_ديكتيوناري_فاكتوري": "simplemma.strategies.dictionaries.dictionary_factory.DictionaryFactory",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_ديكتيوناري_فاكتوري_جلب_ديكتيوناري": "simplemma.strategies.dictionaries.dictionary_factory.DictionaryFactory.get_dictionary",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_ديكوديد_نص_مابينج": "simplemma.strategies.dictionaries.dictionary_factory.DecodedStrMapping",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_ديكوديد_نص_مابينج_جلب": "simplemma.strategies.dictionaries.dictionary_factory.DecodedStrMapping.get",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_كاتشينج_ديكتيوناري_فاكتوري": "simplemma.strategies.dictionaries.dictionary_factory.CachingDictionaryFactory",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_كاتشينج_ديكتيوناري_فاكتوري_جلب_ديكتيوناري": "simplemma.strategies.dictionaries.dictionary_factory.CachingDictionaryFactory.get_dictionary",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_مابينج_نص_إلى_بيت_نص": "simplemma.strategies.dictionaries.dictionary_factory.MappingStrToByteString",
    "سيمبل_ليما_ستراتيجيس_روليس_روليس_ستراتيجي": "simplemma.strategies.rules.RulesStrategy",
    "سيمبل_ليما_ستراتيجيس_روليس_روليس_ستراتيجي_جلب_ليما": "simplemma.strategies.rules.RulesStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_فالباك_إلى_لويركاس_إلى_لويركاس_فالباك_ستراتيجي": "simplemma.strategies.fallback.to_lowercase.ToLowercaseFallbackStrategy",
    "سيمبل_ليما_ستراتيجيس_فالباك_إلى_لويركاس_إلى_لويركاس_فالباك_ستراتيجي_جلب_ليما": "simplemma.strategies.fallback.to_lowercase.ToLowercaseFallbackStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_فالباك_ريس_خطأ_ريس_خطأ_فالباك_ستراتيجي": "simplemma.strategies.fallback.raise_error.RaiseErrorFallbackStrategy",
    "سيمبل_ليما_ستراتيجيس_فالباك_ريس_خطأ_ريس_خطأ_فالباك_ستراتيجي_جلب_ليما": "simplemma.strategies.fallback.raise_error.RaiseErrorFallbackStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_فالباك_ليماتيزاتيون_فالباك_ستراتيجي_ليماتيزاتيون_فالباك_ستراتيجي": "simplemma.strategies.fallback.lemmatization_fallback_strategy.LemmatizationFallbackStrategy",
    "سيمبل_ليما_ستراتيجيس_فالباك_ليماتيزاتيون_فالباك_ستراتيجي_ليماتيزاتيون_فالباك_ستراتيجي_جلب_ليما": "simplemma.strategies.fallback.lemmatization_fallback_strategy.LemmatizationFallbackStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_كليتيك_ديكومبوسيتيون_كليتيك_ديكومبوسيتيون_ستراتيجي": "simplemma.strategies.clitic_decomposition.CliticDecompositionStrategy",
    "سيمبل_ليما_ستراتيجيس_كليتيك_ديكومبوسيتيون_كليتيك_ديكومبوسيتيون_ستراتيجي_جلب_ليما": "simplemma.strategies.clitic_decomposition.CliticDecompositionStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_ليماتيزاتيون_ستراتيجي_ليماتيزاتيون_ستراتيجي": "simplemma.strategies.lemmatization_strategy.LemmatizationStrategy",
    "سيمبل_ليما_ستراتيجيس_ليماتيزاتيون_ستراتيجي_ليماتيزاتيون_ستراتيجي_جلب_ليما": "simplemma.strategies.lemmatization_strategy.LemmatizationStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_مورفيم_ديكومبوسيتيون_مورفيم_ديكومبوسيتيون_ستراتيجي": "simplemma.strategies.morpheme_decomposition.MorphemeDecompositionStrategy",
    "سيمبل_ليما_ستراتيجيس_مورفيم_ديكومبوسيتيون_مورفيم_ديكومبوسيتيون_ستراتيجي_جلب_ليما": "simplemma.strategies.morpheme_decomposition.MorphemeDecompositionStrategy.get_lemma",
    "سيمبل_ليما_ستراتيجيس_هيفين_ريموفال_هيفين_ريموفال_ستراتيجي": "simplemma.strategies.hyphen_removal.HyphenRemovalStrategy",
    "سيمبل_ليما_ستراتيجيس_هيفين_ريموفال_هيفين_ريموفال_ستراتيجي_جلب_ليما": "simplemma.strategies.hyphen_removal.HyphenRemovalStrategy.get_lemma",
    "سيمبل_ليما_سينتينسيس_قسّم_سينتينسيس": "simplemma.sentences.split_sentences",
    "سيمبل_ليما_كاسينج_سوبورتس_ميمبيرشيب": "simplemma.casing.SupportsMembership",
    "سيمبل_ليما_كاسينج_سوبورتس_ميمبيرشيب_يس_ديكتيوناري_ميمبير": "simplemma.casing.SupportsMembership.is_dictionary_member",
    "سيمبل_ليما_كاسينج_سينتينك_كاسينج": "simplemma.casing.SentenceCasing",
    "سيمبل_ليما_كاسينج_سينتينك_كاسينج_ابلي": "simplemma.casing.SentenceCasing.apply",
    "سيمبل_ليما_كاسينج_سينتينك_كاسينج_ينيتيال_سورفاك": "simplemma.casing.SentenceCasing.initial_surface",
    "سيمبل_ليما_كاسينج_يس_سينتينك_باونداري": "simplemma.casing.is_sentence_boundary",
    "سيمبل_ليما_كاسينج_يس_كيبابل_الكابس": "simplemma.casing.is_keepable_allcaps",
    "سيمبل_ليما_لانجواج_ديتيكتور_لانجديتيكت": "simplemma.language_detector.langdetect",
    "سيمبل_ليما_لانجواج_ديتيكتور_لانجواج_ديتيكتور": "simplemma.language_detector.LanguageDetector",
    "سيمبل_ليما_لانجواج_ديتيكتور_لانجواج_ديتيكتور_بروبورتيون_ين_تارجيت_لانجواجيس": "simplemma.language_detector.LanguageDetector.proportion_in_target_languages",
    "سيمبل_ليما_لانجواج_ديتيكتور_لانجواج_ديتيكتور_بروبورتيون_ين_يتش_لانجواج": "simplemma.language_detector.LanguageDetector.proportion_in_each_language",
    "سيمبل_ليما_لانجواج_ديتيكتور_لانجواج_ديتيكتور_مين_لانجواج": "simplemma.language_detector.LanguageDetector.main_language",
    "سيمبل_ليما_لانجواج_ديتيكتور_ين_تارجيت_لانجواج": "simplemma.language_detector.in_target_language",
    "سيمبل_ليما_ليماتيزير_ليما_مكرر": "simplemma.lemmatizer.lemma_iterator",
    "سيمبل_ليما_ليماتيزير_ليماتيز": "simplemma.lemmatizer.lemmatize",
    "سيمبل_ليما_ليماتيزير_ليماتيزير": "simplemma.lemmatizer.Lemmatizer",
    "سيمبل_ليما_ليماتيزير_ليماتيزير_جلب_ليماس_ين_نص": "simplemma.lemmatizer.Lemmatizer.get_lemmas_in_text",
    "سيمبل_ليما_ليماتيزير_ليماتيزير_ليماتيز": "simplemma.lemmatizer.Lemmatizer.lemmatize",
    "سيمبل_ليما_ليماتيزير_نص_ليماتيزير": "simplemma.lemmatizer.text_lemmatizer",
    "سيمبل_ليما_ليماتيزير_يس_كنون": "simplemma.lemmatizer.is_known",
    "سيمبل_ليما_وتيلس_ابوستروف_فاريانتس": "simplemma.utils.apostrophe_variants",
    "سيمبل_ليما_وتيلس_ستريب_ارمينيان_ماركس": "simplemma.utils.strip_armenian_marks",
    "سيمبل_ليما_وتيلس_ستريب_دياكريتيكس": "simplemma.utils.strip_diacritics",
    "سيمبل_ليما_وتيلس_فاليدات_لانج_ينبوت": "simplemma.utils.validate_lang_input",
    "سيمبل_ليما_وتيلس_كانونيكاليز_توكين": "simplemma.utils.canonicalize_token",
    "سيمبل_ليما_وتيلس_ليفينشتين_ديست": "simplemma.utils.levenshtein_dist",
    "سيمبل_ليما_وتيلس_نورماليز_ابوستروفيس": "simplemma.utils.normalize_apostrophes",
    "سيمبل_ليما_وتيلس_نورماليز_توكين": "simplemma.utils.normalize_token",
    "سيمبل_ليما_وتيلس_يملك_ابوستروف": "simplemma.utils.has_apostrophe",
    "سيمبل_ليما_وتيلس_يملك_ارمينيان_ماركس": "simplemma.utils.has_armenian_marks",
}

SIMPLEMMA_CONSTS = {
    "سيمبل_ليما_ستراتيجيس_ابوستروف_باونداري_MIN_HEAD_LEN": "simplemma.strategies.apostrophe_boundary.MIN_HEAD_LEN",
    "سيمبل_ليما_ستراتيجيس_افيكس_ديكومبوسيتيون_افيكسلين": "simplemma.strategies.affix_decomposition.AFFIXLEN",
    "سيمبل_ليما_ستراتيجيس_افيكس_ديكومبوسيتيون_ماكسلين": "simplemma.strategies.affix_decomposition.MAXLEN",
    "سيمبل_ليما_ستراتيجيس_افيكس_ديكومبوسيتيون_مينكومبلين": "simplemma.strategies.affix_decomposition.MINCOMPLEN",
    "سيمبل_ليما_ستراتيجيس_ديكتيوناريس_تري_ديكتيوناري_فاكتوري_سيمبليما_فيرسيون": "simplemma.strategies.dictionaries.trie_dictionary_factory.SIMPLEMMA_VERSION",
    "سيمبل_ليما_ستراتيجيس_كليتيك_ديكومبوسيتيون_MAX_كليتيكس": "simplemma.strategies.clitic_decomposition.MAX_CLITICS",
    "سيمبل_ليما_ستراتيجيس_كليتيك_ديكومبوسيتيون_MIN_STEM_LEN": "simplemma.strategies.clitic_decomposition.MIN_STEM_LEN",
    "سيمبل_ليما_ستراتيجيس_كليتيك_ديكومبوسيتيون_بروكليتيك_MIN_STEM_LEN": "simplemma.strategies.clitic_decomposition.PROCLITIC_MIN_STEM_LEN",
    "سيمبل_ليما_ستراتيجيس_مورفيم_ديكومبوسيتيون_MIN_STEM_LEN": "simplemma.strategies.morpheme_decomposition.MIN_STEM_LEN",
    "سيمبل_ليما_كاسينج_سينتينك_بوفير_CAP": "simplemma.casing.SENTENCE_BUFFER_CAP",
    "سيمبل_ليما_كاسينج_شاوتينج_ثريشولد": "simplemma.casing.SHOUTING_THRESHOLD",
}

IMPORT_MODULES = ['simplemma', 'simplemma.casing', 'simplemma.language_detector', 'simplemma.lemmatizer', 'simplemma.sentences', 'simplemma.strategies.affix_decomposition', 'simplemma.strategies.apostrophe_boundary', 'simplemma.strategies.clitic_decomposition', 'simplemma.strategies.default', 'simplemma.strategies.defaultrules.cs', 'simplemma.strategies.defaultrules.de', 'simplemma.strategies.defaultrules.en', 'simplemma.strategies.defaultrules.eo', 'simplemma.strategies.defaultrules.es', 'simplemma.strategies.defaultrules.et', 'simplemma.strategies.defaultrules.fi', 'simplemma.strategies.defaultrules.generic', 'simplemma.strategies.defaultrules.is_', 'simplemma.strategies.defaultrules.ka', 'simplemma.strategies.defaultrules.la', 'simplemma.strategies.defaultrules.lv', 'simplemma.strategies.defaultrules.ms', 'simplemma.strategies.defaultrules.nl', 'simplemma.strategies.defaultrules.nn', 'simplemma.strategies.defaultrules.pt', 'simplemma.strategies.defaultrules.ro', 'simplemma.strategies.defaultrules.ru', 'simplemma.strategies.defaultrules.sk', 'simplemma.strategies.defaultrules.sl', 'simplemma.strategies.defaultrules.sv', 'simplemma.strategies.defaultrules.uk', 'simplemma.strategies.dictionaries.dictionary_factory', 'simplemma.strategies.dictionaries.stream_dictionary_factory', 'simplemma.strategies.dictionaries.trie_dictionary_factory', 'simplemma.strategies.dictionary_lookup', 'simplemma.strategies.fallback.lemmatization_fallback_strategy', 'simplemma.strategies.fallback.raise_error', 'simplemma.strategies.fallback.to_lowercase', 'simplemma.strategies.greedy_dictionary_lookup', 'simplemma.strategies.hyphen_removal', 'simplemma.strategies.lemmatization_strategy', 'simplemma.strategies.morpheme_decomposition', 'simplemma.strategies.prefix_decomposition', 'simplemma.strategies.rules', 'simplemma.token_sampler', 'simplemma.tokenizer', 'simplemma.utils']
IMPORT_CHECK = r"(?<![\w.])(?:simplemma)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SIMPLEMMA_HELP = [
    "# simplemma - اشتقاق الكلمات",
]

_SIMPLEMMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _simplemma_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SIMPLEMMA_CONSTS:
        return SIMPLEMMA_CONSTS[word]
    if word in SIMPLEMMA_FUNCS:
        return SIMPLEMMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SIMPLEMMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SIMPLEMMA_TOKEN.sub(_simplemma_replace, text)
