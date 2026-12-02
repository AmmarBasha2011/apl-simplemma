# مكتبة simplemma للغة APL

اشتقاق الكلمات. كلمات عربية للغة APL تلف حزمة Python الحقيقية `simplemma`.

## التثبيت

```
عمار مكتبة تحميل simplemma
```

أو من داخل مشروعك:

```apl
استورد simplemma
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `simplemma`، فلازم تكون متسطبة:

```
pip install simplemma
```

## الكلمات اللي بتضيفها

**122 عنصراً عربياً** (الدوال: 111، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيمبل_ليما_توكين_سامبلير_أساس_توكين_سامبلير` | `simplemma.token_sampler.BaseTokenSampler` | دالة |
| `سيمبل_ليما_توكين_سامبلير_أساس_توكين_سامبلير_عينة_نص` | `simplemma.token_sampler.BaseTokenSampler.sample_text` | دالة |
| `سيمبل_ليما_توكين_سامبلير_توكين_سامبلير` | `simplemma.token_sampler.TokenSampler` | دالة |
| `سيمبل_ليما_توكين_سامبلير_توكين_سامبلير_عينة_توكينس` | `simplemma.token_sampler.TokenSampler.sample_tokens` | دالة |
| `سيمبل_ليما_توكين_سامبلير_توكين_سامبلير_عينة_نص` | `simplemma.token_sampler.TokenSampler.sample_text` | دالة |
| `سيمبل_ليما_توكين_سامبلير_ريلاكسيد_موست_كومون_توكين_سامبلير` | `simplemma.token_sampler.RelaxedMostCommonTokenSampler` | دالة |
| `سيمبل_ليما_توكين_سامبلير_موست_كومون_توكين_سامبلير` | `simplemma.token_sampler.MostCommonTokenSampler` | دالة |
| `سيمبل_ليما_توكين_سامبلير_موست_كومون_توكين_سامبلير_عينة_توكينس` | `simplemma.token_sampler.MostCommonTokenSampler.sample_tokens` | دالة |
| `سيمبل_ليما_توكينيزير_توكينيزير` | `simplemma.tokenizer.Tokenizer` | دالة |
| `سيمبل_ليما_توكينيزير_توكينيزير_قسّم_نص` | `simplemma.tokenizer.Tokenizer.split_text` | دالة |
| `سيمبل_ليما_توكينيزير_ريجيكس_توكينيزير` | `simplemma.tokenizer.RegexTokenizer` | دالة |
| `سيمبل_ليما_توكينيزير_ريجيكس_توكينيزير_قسّم_نص` | `simplemma.tokenizer.RegexTokenizer.split_text` | دالة |
| `سيمبل_ليما_توكينيزير_سيمبل_توكينيزير` | `simplemma.tokenizer.simple_tokenizer` | دالة |
| `سيمبل_ليما_ستراتيجيس_ابوستروف_باونداري_ابوستروف_باونداري_ستراتيجي` | `simplemma.strategies.apostrophe_boundary.ApostropheBoundaryStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_ابوستروف_باونداري_ابوستروف_باونداري_ستراتيجي_جلب_ليما` | `simplemma.strategies.apostrophe_boundary.ApostropheBoundaryStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_افتراضي_افتراضي_ستراتيجي` | `simplemma.strategies.default.DefaultStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_افتراضي_افتراضي_ستراتيجي_جلب_ليما` | `simplemma.strategies.default.DefaultStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_افتراضي_افتراضي_ستراتيجي_يس_ديكتيوناري_ميمبير` | `simplemma.strategies.default.DefaultStrategy.is_dictionary_member` | دالة |
| `سيمبل_ليما_ستراتيجيس_افيكس_ديكومبوسيتيون_افيكس_ديكومبوسيتيون_ستراتيجي` | `simplemma.strategies.affix_decomposition.AffixDecompositionStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_افيكس_ديكومبوسيتيون_افيكس_ديكومبوسيتيون_ستراتيجي_جلب_ليما` | `simplemma.strategies.affix_decomposition.AffixDecompositionStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_بريفيكس_ديكومبوسيتيون_بريفيكس_ديكومبوسيتيون_ستراتيجي` | `simplemma.strategies.prefix_decomposition.PrefixDecompositionStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_بريفيكس_ديكومبوسيتيون_بريفيكس_ديكومبوسيتيون_ستراتيجي_جلب_ليما` | `simplemma.strategies.prefix_decomposition.PrefixDecompositionStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_جريدي_ديكتيوناري_لوكوب_جريدي_أدنى_طول` | `simplemma.strategies.greedy_dictionary_lookup.greedy_min_length` | دالة |
| `سيمبل_ليما_ستراتيجيس_جريدي_ديكتيوناري_لوكوب_جريدي_ديكتيوناري_لوكوب_ستراتيجي` | `simplemma.strategies.greedy_dictionary_lookup.GreedyDictionaryLookupStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_جريدي_ديكتيوناري_لوكوب_جريدي_ديكتيوناري_لوكوب_ستراتيجي_جلب_ليما` | `simplemma.strategies.greedy_dictionary_lookup.GreedyDictionaryLookupStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_بت_ابلي_بت` | `simplemma.strategies.defaultrules.pt.apply_pt` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_جينيريك_ابلي_روليس` | `simplemma.strategies.defaultrules.generic.apply_rules` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_دي_ابلي_دي` | `simplemma.strategies.defaultrules.de.apply_de` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_رو_ابلي_رو` | `simplemma.strategies.defaultrules.ro.apply_ro` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_رو_ابلي_رو_2` | `simplemma.strategies.defaultrules.ru.apply_ru` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_سف_ابلي_سف` | `simplemma.strategies.defaultrules.sv.apply_sv` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_سك_ابلي_سك` | `simplemma.strategies.defaultrules.sk.apply_sk` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_سل_ابلي_سل` | `simplemma.strategies.defaultrules.sl.apply_sl` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_في_ابلي_في` | `simplemma.strategies.defaultrules.fi.apply_fi` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_كا_ابلي_كا` | `simplemma.strategies.defaultrules.ka.apply_ka` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_كس_ابلي_كس` | `simplemma.strategies.defaultrules.cs.apply_cs` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_لا_ابلي_لا` | `simplemma.strategies.defaultrules.la.apply_la` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_لف_ابلي_لف` | `simplemma.strategies.defaultrules.lv.apply_lv` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_مس_ابلي_مس` | `simplemma.strategies.defaultrules.ms.apply_ms` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_ن_ابلي_ن` | `simplemma.strategies.defaultrules.nn.apply_nn` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_نل_ابلي_نل` | `simplemma.strategies.defaultrules.nl.apply_nl` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_وك_ابلي_وك` | `simplemma.strategies.defaultrules.uk.apply_uk` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_يت_ابلي_يت` | `simplemma.strategies.defaultrules.et.apply_et` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_يس_ابلي_يس` | `simplemma.strategies.defaultrules.es.apply_es` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_يس_ابلي_يس_2` | `simplemma.strategies.defaultrules.is_.apply_is` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_ين_ابلي_ين` | `simplemma.strategies.defaultrules.en.apply_en` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديفاولتروليس_يو_ابلي_يو` | `simplemma.strategies.defaultrules.eo.apply_eo` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناري_لوكوب_ديكتيوناري_لوكوب_ستراتيجي` | `simplemma.strategies.dictionary_lookup.DictionaryLookupStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناري_لوكوب_ديكتيوناري_لوكوب_ستراتيجي_جلب_ليما` | `simplemma.strategies.dictionary_lookup.DictionaryLookupStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناري_لوكوب_ديكتيوناري_لوكوب_ستراتيجي_يس_ديكتيوناري_ميمبير` | `simplemma.strategies.dictionary_lookup.DictionaryLookupStrategy.is_dictionary_member` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناري_لوكوب_ديكتيوناري_لوكوب_ستراتيجي_يكساكت_ليما` | `simplemma.strategies.dictionary_lookup.DictionaryLookupStrategy.exact_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_تدفق_ديكتيوناري_فاكتوري_تدفق_ديكتيوناري_فاكتوري` | `simplemma.strategies.dictionaries.stream_dictionary_factory.StreamDictionaryFactory` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_تدفق_ديكتيوناري_فاكتوري_تدفق_طبّق` | `simplemma.strategies.dictionaries.stream_dictionary_factory.StreamMap` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_تري_ديكتيوناري_فاكتوري_بايتات_تري` | `simplemma.strategies.dictionaries.trie_dictionary_factory.BytesTrie` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_تري_ديكتيوناري_فاكتوري_تري_ديكتيوناري_فاكتوري` | `simplemma.strategies.dictionaries.trie_dictionary_factory.TrieDictionaryFactory` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_تري_ديكتيوناري_فاكتوري_تري_وراب_قاموس` | `simplemma.strategies.dictionaries.trie_dictionary_factory.TrieWrapDict` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_افتراضي_ديكتيوناري_فاكتوري` | `simplemma.strategies.dictionaries.dictionary_factory.DefaultDictionaryFactory` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_ديكتيوناري_فاكتوري` | `simplemma.strategies.dictionaries.dictionary_factory.DictionaryFactory` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_ديكتيوناري_فاكتوري_جلب_ديكتيوناري` | `simplemma.strategies.dictionaries.dictionary_factory.DictionaryFactory.get_dictionary` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_ديكوديد_نص_مابينج` | `simplemma.strategies.dictionaries.dictionary_factory.DecodedStrMapping` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_ديكوديد_نص_مابينج_جلب` | `simplemma.strategies.dictionaries.dictionary_factory.DecodedStrMapping.get` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_كاتشينج_ديكتيوناري_فاكتوري` | `simplemma.strategies.dictionaries.dictionary_factory.CachingDictionaryFactory` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_كاتشينج_ديكتيوناري_فاكتوري_جلب_ديكتيوناري` | `simplemma.strategies.dictionaries.dictionary_factory.CachingDictionaryFactory.get_dictionary` | دالة |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_ديكتيوناري_فاكتوري_مابينج_نص_إلى_بيت_نص` | `simplemma.strategies.dictionaries.dictionary_factory.MappingStrToByteString` | دالة |
| `سيمبل_ليما_ستراتيجيس_روليس_روليس_ستراتيجي` | `simplemma.strategies.rules.RulesStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_روليس_روليس_ستراتيجي_جلب_ليما` | `simplemma.strategies.rules.RulesStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_فالباك_إلى_لويركاس_إلى_لويركاس_فالباك_ستراتيجي` | `simplemma.strategies.fallback.to_lowercase.ToLowercaseFallbackStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_فالباك_إلى_لويركاس_إلى_لويركاس_فالباك_ستراتيجي_جلب_ليما` | `simplemma.strategies.fallback.to_lowercase.ToLowercaseFallbackStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_فالباك_ريس_خطأ_ريس_خطأ_فالباك_ستراتيجي` | `simplemma.strategies.fallback.raise_error.RaiseErrorFallbackStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_فالباك_ريس_خطأ_ريس_خطأ_فالباك_ستراتيجي_جلب_ليما` | `simplemma.strategies.fallback.raise_error.RaiseErrorFallbackStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_فالباك_ليماتيزاتيون_فالباك_ستراتيجي_ليماتيزاتيون_فالباك_ستراتيجي` | `simplemma.strategies.fallback.lemmatization_fallback_strategy.LemmatizationFallbackStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_فالباك_ليماتيزاتيون_فالباك_ستراتيجي_ليماتيزاتيون_فالباك_ستراتيجي_جلب_ليما` | `simplemma.strategies.fallback.lemmatization_fallback_strategy.LemmatizationFallbackStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_كليتيك_ديكومبوسيتيون_كليتيك_ديكومبوسيتيون_ستراتيجي` | `simplemma.strategies.clitic_decomposition.CliticDecompositionStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_كليتيك_ديكومبوسيتيون_كليتيك_ديكومبوسيتيون_ستراتيجي_جلب_ليما` | `simplemma.strategies.clitic_decomposition.CliticDecompositionStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_ليماتيزاتيون_ستراتيجي_ليماتيزاتيون_ستراتيجي` | `simplemma.strategies.lemmatization_strategy.LemmatizationStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_ليماتيزاتيون_ستراتيجي_ليماتيزاتيون_ستراتيجي_جلب_ليما` | `simplemma.strategies.lemmatization_strategy.LemmatizationStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_مورفيم_ديكومبوسيتيون_مورفيم_ديكومبوسيتيون_ستراتيجي` | `simplemma.strategies.morpheme_decomposition.MorphemeDecompositionStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_مورفيم_ديكومبوسيتيون_مورفيم_ديكومبوسيتيون_ستراتيجي_جلب_ليما` | `simplemma.strategies.morpheme_decomposition.MorphemeDecompositionStrategy.get_lemma` | دالة |
| `سيمبل_ليما_ستراتيجيس_هيفين_ريموفال_هيفين_ريموفال_ستراتيجي` | `simplemma.strategies.hyphen_removal.HyphenRemovalStrategy` | دالة |
| `سيمبل_ليما_ستراتيجيس_هيفين_ريموفال_هيفين_ريموفال_ستراتيجي_جلب_ليما` | `simplemma.strategies.hyphen_removal.HyphenRemovalStrategy.get_lemma` | دالة |
| `سيمبل_ليما_سينتينسيس_قسّم_سينتينسيس` | `simplemma.sentences.split_sentences` | دالة |
| `سيمبل_ليما_كاسينج_سوبورتس_ميمبيرشيب` | `simplemma.casing.SupportsMembership` | دالة |
| `سيمبل_ليما_كاسينج_سوبورتس_ميمبيرشيب_يس_ديكتيوناري_ميمبير` | `simplemma.casing.SupportsMembership.is_dictionary_member` | دالة |
| `سيمبل_ليما_كاسينج_سينتينك_كاسينج` | `simplemma.casing.SentenceCasing` | دالة |
| `سيمبل_ليما_كاسينج_سينتينك_كاسينج_ابلي` | `simplemma.casing.SentenceCasing.apply` | دالة |
| `سيمبل_ليما_كاسينج_سينتينك_كاسينج_ينيتيال_سورفاك` | `simplemma.casing.SentenceCasing.initial_surface` | دالة |
| `سيمبل_ليما_كاسينج_يس_سينتينك_باونداري` | `simplemma.casing.is_sentence_boundary` | دالة |
| `سيمبل_ليما_كاسينج_يس_كيبابل_الكابس` | `simplemma.casing.is_keepable_allcaps` | دالة |
| `سيمبل_ليما_لانجواج_ديتيكتور_لانجديتيكت` | `simplemma.language_detector.langdetect` | دالة |
| `سيمبل_ليما_لانجواج_ديتيكتور_لانجواج_ديتيكتور` | `simplemma.language_detector.LanguageDetector` | دالة |
| `سيمبل_ليما_لانجواج_ديتيكتور_لانجواج_ديتيكتور_بروبورتيون_ين_تارجيت_لانجواجيس` | `simplemma.language_detector.LanguageDetector.proportion_in_target_languages` | دالة |
| `سيمبل_ليما_لانجواج_ديتيكتور_لانجواج_ديتيكتور_بروبورتيون_ين_يتش_لانجواج` | `simplemma.language_detector.LanguageDetector.proportion_in_each_language` | دالة |
| `سيمبل_ليما_لانجواج_ديتيكتور_لانجواج_ديتيكتور_مين_لانجواج` | `simplemma.language_detector.LanguageDetector.main_language` | دالة |
| `سيمبل_ليما_لانجواج_ديتيكتور_ين_تارجيت_لانجواج` | `simplemma.language_detector.in_target_language` | دالة |
| `سيمبل_ليما_ليماتيزير_ليما_مكرر` | `simplemma.lemmatizer.lemma_iterator` | دالة |
| `سيمبل_ليما_ليماتيزير_ليماتيز` | `simplemma.lemmatizer.lemmatize` | دالة |
| `سيمبل_ليما_ليماتيزير_ليماتيزير` | `simplemma.lemmatizer.Lemmatizer` | دالة |
| `سيمبل_ليما_ليماتيزير_ليماتيزير_جلب_ليماس_ين_نص` | `simplemma.lemmatizer.Lemmatizer.get_lemmas_in_text` | دالة |
| `سيمبل_ليما_ليماتيزير_ليماتيزير_ليماتيز` | `simplemma.lemmatizer.Lemmatizer.lemmatize` | دالة |
| `سيمبل_ليما_ليماتيزير_نص_ليماتيزير` | `simplemma.lemmatizer.text_lemmatizer` | دالة |
| `سيمبل_ليما_ليماتيزير_يس_كنون` | `simplemma.lemmatizer.is_known` | دالة |
| `سيمبل_ليما_وتيلس_ابوستروف_فاريانتس` | `simplemma.utils.apostrophe_variants` | دالة |
| `سيمبل_ليما_وتيلس_ستريب_ارمينيان_ماركس` | `simplemma.utils.strip_armenian_marks` | دالة |
| `سيمبل_ليما_وتيلس_ستريب_دياكريتيكس` | `simplemma.utils.strip_diacritics` | دالة |
| `سيمبل_ليما_وتيلس_فاليدات_لانج_ينبوت` | `simplemma.utils.validate_lang_input` | دالة |
| `سيمبل_ليما_وتيلس_كانونيكاليز_توكين` | `simplemma.utils.canonicalize_token` | دالة |
| `سيمبل_ليما_وتيلس_ليفينشتين_ديست` | `simplemma.utils.levenshtein_dist` | دالة |
| `سيمبل_ليما_وتيلس_نورماليز_ابوستروفيس` | `simplemma.utils.normalize_apostrophes` | دالة |
| `سيمبل_ليما_وتيلس_نورماليز_توكين` | `simplemma.utils.normalize_token` | دالة |
| `سيمبل_ليما_وتيلس_يملك_ابوستروف` | `simplemma.utils.has_apostrophe` | دالة |
| `سيمبل_ليما_وتيلس_يملك_ارمينيان_ماركس` | `simplemma.utils.has_armenian_marks` | دالة |
| `سيمبل_ليما_ستراتيجيس_ابوستروف_باونداري_MIN_HEAD_LEN` | `simplemma.strategies.apostrophe_boundary.MIN_HEAD_LEN` | ثابت |
| `سيمبل_ليما_ستراتيجيس_افيكس_ديكومبوسيتيون_افيكسلين` | `simplemma.strategies.affix_decomposition.AFFIXLEN` | ثابت |
| `سيمبل_ليما_ستراتيجيس_افيكس_ديكومبوسيتيون_ماكسلين` | `simplemma.strategies.affix_decomposition.MAXLEN` | ثابت |
| `سيمبل_ليما_ستراتيجيس_افيكس_ديكومبوسيتيون_مينكومبلين` | `simplemma.strategies.affix_decomposition.MINCOMPLEN` | ثابت |
| `سيمبل_ليما_ستراتيجيس_ديكتيوناريس_تري_ديكتيوناري_فاكتوري_سيمبليما_فيرسيون` | `simplemma.strategies.dictionaries.trie_dictionary_factory.SIMPLEMMA_VERSION` | ثابت |
| `سيمبل_ليما_ستراتيجيس_كليتيك_ديكومبوسيتيون_MAX_كليتيكس` | `simplemma.strategies.clitic_decomposition.MAX_CLITICS` | ثابت |
| `سيمبل_ليما_ستراتيجيس_كليتيك_ديكومبوسيتيون_MIN_STEM_LEN` | `simplemma.strategies.clitic_decomposition.MIN_STEM_LEN` | ثابت |
| `سيمبل_ليما_ستراتيجيس_كليتيك_ديكومبوسيتيون_بروكليتيك_MIN_STEM_LEN` | `simplemma.strategies.clitic_decomposition.PROCLITIC_MIN_STEM_LEN` | ثابت |
| `سيمبل_ليما_ستراتيجيس_مورفيم_ديكومبوسيتيون_MIN_STEM_LEN` | `simplemma.strategies.morpheme_decomposition.MIN_STEM_LEN` | ثابت |
| `سيمبل_ليما_كاسينج_سينتينك_بوفير_CAP` | `simplemma.casing.SENTENCE_BUFFER_CAP` | ثابت |
| `سيمبل_ليما_كاسينج_شاوتينج_ثريشولد` | `simplemma.casing.SHOUTING_THRESHOLD` | ثابت |
