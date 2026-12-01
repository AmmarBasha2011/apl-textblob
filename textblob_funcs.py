"""مولّد تلقائياً — مكتبة textblob لـ APL.

معالجة النصوص.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية textblob، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXTBLOB_FUNCS = {
    "تكست_بلوب_أساس_أساس_NP_يكستراكتور": "textblob.base.BaseNPExtractor",
    "تكست_بلوب_أساس_أساس_NP_يكستراكتور_يكستراكت": "textblob.base.BaseNPExtractor.extract",
    "تكست_بلوب_أساس_أساس_بارسير": "textblob.base.BaseParser",
    "تكست_بلوب_أساس_أساس_بارسير_بارس": "textblob.base.BaseParser.parse",
    "تكست_بلوب_أساس_أساس_تاجير": "textblob.base.BaseTagger",
    "تكست_بلوب_أساس_أساس_تاجير_تاج": "textblob.base.BaseTagger.tag",
    "تكست_بلوب_أساس_أساس_توكينيزير": "textblob.base.BaseTokenizer",
    "تكست_بلوب_أساس_أساس_توكينيزير_توكينيز": "textblob.base.BaseTokenizer.tokenize",
    "تكست_بلوب_أساس_أساس_توكينيزير_يتوكينيز": "textblob.base.BaseTokenizer.itokenize",
    "تكست_بلوب_أساس_أساس_سينتيمينت_اناليزير": "textblob.base.BaseSentimentAnalyzer",
    "تكست_بلوب_أساس_أساس_سينتيمينت_اناليزير_اناليز": "textblob.base.BaseSentimentAnalyzer.analyze",
    "تكست_بلوب_أساس_أساس_سينتيمينت_اناليزير_ترين": "textblob.base.BaseSentimentAnalyzer.train",
    "تكست_بلوب_بلوب_أساس_بلوب": "textblob.blob.BaseBlob",
    "تكست_بلوب_بلوب_أساس_بلوب_بارس": "textblob.blob.BaseBlob.parse",
    "تكست_بلوب_بلوب_أساس_بلوب_بوس_تاجس": "textblob.blob.BaseBlob.pos_tags",
    "تكست_بلوب_بلوب_أساس_بلوب_بولاريتي": "textblob.blob.BaseBlob.polarity",
    "تكست_بلوب_بلوب_أساس_بلوب_تاجس": "textblob.blob.BaseBlob.tags",
    "تكست_بلوب_بلوب_أساس_بلوب_توكينس": "textblob.blob.BaseBlob.tokens",
    "تكست_بلوب_بلوب_أساس_بلوب_توكينيز": "textblob.blob.BaseBlob.tokenize",
    "تكست_بلوب_بلوب_أساس_بلوب_سوبجيكتيفيتي": "textblob.blob.BaseBlob.subjectivity",
    "تكست_بلوب_بلوب_أساس_بلوب_سينتيمينت": "textblob.blob.BaseBlob.sentiment",
    "تكست_بلوب_بلوب_أساس_بلوب_سينتيمينت_اسيسمينتس": "textblob.blob.BaseBlob.sentiment_assessments",
    "تكست_بلوب_بلوب_أساس_بلوب_قسّم": "textblob.blob.BaseBlob.split",
    "تكست_بلوب_بلوب_أساس_بلوب_كلاسيفي": "textblob.blob.BaseBlob.classify",
    "تكست_بلوب_بلوب_أساس_بلوب_كلمات": "textblob.blob.BaseBlob.words",
    "تكست_بلوب_بلوب_أساس_بلوب_كلمة_كاونتس": "textblob.blob.BaseBlob.word_counts",
    "تكست_بلوب_بلوب_أساس_بلوب_كوريكت": "textblob.blob.BaseBlob.correct",
    "تكست_بلوب_بلوب_أساس_بلوب_ناون_فراسيس": "textblob.blob.BaseBlob.noun_phrases",
    "تكست_بلوب_بلوب_أساس_بلوب_نب_كاونتس": "textblob.blob.BaseBlob.np_counts",
    "تكست_بلوب_بلوب_أساس_بلوب_نجرامس": "textblob.blob.BaseBlob.ngrams",
    "تكست_بلوب_بلوب_بلوبير": "textblob.blob.Blobber",
    "تكست_بلوب_بلوب_سينتينك": "textblob.blob.Sentence",
    "تكست_بلوب_بلوب_كلمة": "textblob.blob.Word",
    "تكست_بلوب_بلوب_كلمة_بلوراليز": "textblob.blob.Word.pluralize",
    "تكست_بلوب_بلوب_كلمة_جلب_سينسيتس": "textblob.blob.Word.get_synsets",
    "تكست_بلوب_بلوب_كلمة_ديفين": "textblob.blob.Word.define",
    "تكست_بلوب_بلوب_كلمة_ديفينيتيونس": "textblob.blob.Word.definitions",
    "تكست_بلوب_بلوب_كلمة_سبيلتشيك": "textblob.blob.Word.spellcheck",
    "تكست_بلوب_بلوب_كلمة_ستيم": "textblob.blob.Word.stem",
    "تكست_بلوب_بلوب_كلمة_سينجولاريز": "textblob.blob.Word.singularize",
    "تكست_بلوب_بلوب_كلمة_سينسيتس": "textblob.blob.Word.synsets",
    "تكست_بلوب_بلوب_كلمة_قائمة": "textblob.blob.WordList",
    "تكست_بلوب_بلوب_كلمة_قائمة_ألحق": "textblob.blob.WordList.append",
    "تكست_بلوب_بلوب_كلمة_قائمة_بلوراليز": "textblob.blob.WordList.pluralize",
    "تكست_بلوب_بلوب_كلمة_قائمة_ستيم": "textblob.blob.WordList.stem",
    "تكست_بلوب_بلوب_كلمة_قائمة_سينجولاريز": "textblob.blob.WordList.singularize",
    "تكست_بلوب_بلوب_كلمة_قائمة_عدد": "textblob.blob.WordList.count",
    "تكست_بلوب_بلوب_كلمة_قائمة_لوير": "textblob.blob.WordList.lower",
    "تكست_بلوب_بلوب_كلمة_قائمة_ليماتيز": "textblob.blob.WordList.lemmatize",
    "تكست_بلوب_بلوب_كلمة_قائمة_مدّد": "textblob.blob.WordList.extend",
    "تكست_بلوب_بلوب_كلمة_قائمة_وبير": "textblob.blob.WordList.upper",
    "تكست_بلوب_بلوب_كلمة_كوريكت": "textblob.blob.Word.correct",
    "تكست_بلوب_بلوب_كلمة_ليما": "textblob.blob.Word.lemma",
    "تكست_بلوب_بلوب_كلمة_ليماتيز": "textblob.blob.Word.lemmatize",
    "تكست_بلوب_بلوب_نص_بلوب": "textblob.blob.TextBlob",
    "تكست_بلوب_بلوب_نص_بلوب_إلى_جسون": "textblob.blob.TextBlob.to_json",
    "تكست_بلوب_بلوب_نص_بلوب_سينتينسيس": "textblob.blob.TextBlob.sentences",
    "تكست_بلوب_بلوب_نص_بلوب_كلمات": "textblob.blob.TextBlob.words",
    "تكست_بلوب_توكينيزيرس_سينتينك_توكينيزير": "textblob.tokenizers.SentenceTokenizer",
    "تكست_بلوب_توكينيزيرس_سينتينك_توكينيزير_توكينيز": "textblob.tokenizers.SentenceTokenizer.tokenize",
    "تكست_بلوب_توكينيزيرس_كلمة_توكينيز": "textblob.tokenizers.word_tokenize",
    "تكست_بلوب_توكينيزيرس_كلمة_توكينيزير": "textblob.tokenizers.WordTokenizer",
    "تكست_بلوب_توكينيزيرس_كلمة_توكينيزير_توكينيز": "textblob.tokenizers.WordTokenizer.tokenize",
    "تكست_بلوب_دونلود_كوربورا_دونلود_كل": "textblob.download_corpora.download_all",
    "تكست_بلوب_دونلود_كوربورا_دونلود_ليت": "textblob.download_corpora.download_lite",
    "تكست_بلوب_دونلود_كوربورا_مين": "textblob.download_corpora.main",
    "تكست_بلوب_ديكوراتورس_ريكويريس_نلتك_كوربوس": "textblob.decorators.requires_nltk_corpus",
    "تكست_بلوب_ديكوراتورس_مخزّن_بروبيرتي": "textblob.decorators.cached_property",
    "تكست_بلوب_فورماتس_CSV": "textblob.formats.CSV",
    "تكست_بلوب_فورماتس_JSON": "textblob.formats.JSON",
    "تكست_بلوب_فورماتس_JSON_إلى_يتيرابل": "textblob.formats.JSON.to_iterable",
    "تكست_بلوب_فورماتس_JSON_ديتيكت": "textblob.formats.JSON.detect",
    "تكست_بلوب_فورماتس_TSV": "textblob.formats.TSV",
    "تكست_بلوب_فورماتس_أساس_فورمات": "textblob.formats.BaseFormat",
    "تكست_بلوب_فورماتس_أساس_فورمات_إلى_يتيرابل": "textblob.formats.BaseFormat.to_iterable",
    "تكست_بلوب_فورماتس_أساس_فورمات_ديتيكت": "textblob.formats.BaseFormat.detect",
    "تكست_بلوب_فورماتس_جلب_ريجيستري": "textblob.formats.get_registry",
    "تكست_بلوب_فورماتس_ديتيكت": "textblob.formats.detect",
    "تكست_بلوب_فورماتس_ديليميتيد_فورمات": "textblob.formats.DelimitedFormat",
    "تكست_بلوب_فورماتس_ديليميتيد_فورمات_إلى_يتيرابل": "textblob.formats.DelimitedFormat.to_iterable",
    "تكست_بلوب_فورماتس_ديليميتيد_فورمات_ديتيكت": "textblob.formats.DelimitedFormat.detect",
    "تكست_بلوب_فورماتس_ريجيستير": "textblob.formats.register",
    "تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير": "textblob.classifiers.NLTKClassifier",
    "تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير_اكوراسي": "textblob.classifiers.NLTKClassifier.accuracy",
    "تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير_ترين": "textblob.classifiers.NLTKClassifier.train",
    "تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير_حدّث": "textblob.classifiers.NLTKClassifier.update",
    "تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير_كلاسيفي": "textblob.classifiers.NLTKClassifier.classify",
    "تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير_كلاسيفير": "textblob.classifiers.NLTKClassifier.classifier",
    "تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير_لابيلس": "textblob.classifiers.NLTKClassifier.labels",
    "تكست_بلوب_كلاسيفيرس_أساس_كلاسيفير": "textblob.classifiers.BaseClassifier",
    "تكست_بلوب_كلاسيفيرس_أساس_كلاسيفير_ترين": "textblob.classifiers.BaseClassifier.train",
    "تكست_بلوب_كلاسيفيرس_أساس_كلاسيفير_كلاسيفي": "textblob.classifiers.BaseClassifier.classify",
    "تكست_بلوب_كلاسيفيرس_أساس_كلاسيفير_كلاسيفير": "textblob.classifiers.BaseClassifier.classifier",
    "تكست_بلوب_كلاسيفيرس_أساس_كلاسيفير_لابيلس": "textblob.classifiers.BaseClassifier.labels",
    "تكست_بلوب_كلاسيفيرس_أساس_كلاسيفير_يكستراكت_فيتوريس": "textblob.classifiers.BaseClassifier.extract_features",
    "تكست_بلوب_كلاسيفيرس_أقصى_ينت_كلاسيفير": "textblob.classifiers.MaxEntClassifier",
    "تكست_بلوب_كلاسيفيرس_أقصى_ينت_كلاسيفير_بروب_كلاسيفي": "textblob.classifiers.MaxEntClassifier.prob_classify",
    "تكست_بلوب_كلاسيفيرس_باسيك_يكستراكتور": "textblob.classifiers.basic_extractor",
    "تكست_بلوب_كلاسيفيرس_بوسيتيف_نيف_بيس_كلاسيفير": "textblob.classifiers.PositiveNaiveBayesClassifier",
    "تكست_بلوب_كلاسيفيرس_بوسيتيف_نيف_بيس_كلاسيفير_ترين": "textblob.classifiers.PositiveNaiveBayesClassifier.train",
    "تكست_بلوب_كلاسيفيرس_بوسيتيف_نيف_بيس_كلاسيفير_حدّث": "textblob.classifiers.PositiveNaiveBayesClassifier.update",
    "تكست_بلوب_كلاسيفيرس_ديسيسيون_تري_كلاسيفير": "textblob.classifiers.DecisionTreeClassifier",
    "تكست_بلوب_كلاسيفيرس_ديسيسيون_تري_كلاسيفير_بريتي_فورمات": "textblob.classifiers.DecisionTreeClassifier.pretty_format",
    "تكست_بلوب_كلاسيفيرس_ديسيسيون_تري_كلاسيفير_برينت": "textblob.classifiers.DecisionTreeClassifier.pprint",
    "تكست_بلوب_كلاسيفيرس_ديسيسيون_تري_كلاسيفير_بسيودوكود": "textblob.classifiers.DecisionTreeClassifier.pseudocode",
    "تكست_بلوب_كلاسيفيرس_نيف_بيس_كلاسيفير": "textblob.classifiers.NaiveBayesClassifier",
    "تكست_بلوب_كلاسيفيرس_نيف_بيس_كلاسيفير_بروب_كلاسيفي": "textblob.classifiers.NaiveBayesClassifier.prob_classify",
    "تكست_بلوب_كلاسيفيرس_نيف_بيس_كلاسيفير_شو_ينفورماتيف_فيتوريس": "textblob.classifiers.NaiveBayesClassifier.show_informative_features",
    "تكست_بلوب_كلاسيفيرس_نيف_بيس_كلاسيفير_ينفورماتيف_فيتوريس": "textblob.classifiers.NaiveBayesClassifier.informative_features",
    "تكست_بلوب_كلاسيفيرس_يحتوي_يكستراكتور": "textblob.classifiers.contains_extractor",
    "تكست_بلوب_ميكسينس_بلوب_كومبارابل_ميكسين": "textblob.mixins.BlobComparableMixin",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين": "textblob.mixins.StringlikeMixin",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_اربط": "textblob.mixins.StringlikeMixin.join",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_تيتل": "textblob.mixins.StringlikeMixin.title",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_جد": "textblob.mixins.StringlikeMixin.find",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_رفيند": "textblob.mixins.StringlikeMixin.rfind",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_ريبلاك": "textblob.mixins.StringlikeMixin.replace",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_رينديكس": "textblob.mixins.StringlikeMixin.rindex",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_ستارتس_ويث": "textblob.mixins.StringlikeMixin.starts_with",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_ستارتسويث": "textblob.mixins.StringlikeMixin.startswith",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_ستريب": "textblob.mixins.StringlikeMixin.strip",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_فهرس": "textblob.mixins.StringlikeMixin.index",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_فورمات": "textblob.mixins.StringlikeMixin.format",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_قسّم": "textblob.mixins.StringlikeMixin.split",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_لوير": "textblob.mixins.StringlikeMixin.lower",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_نهاية_ويث": "textblob.mixins.StringlikeMixin.ends_with",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_وبير": "textblob.mixins.StringlikeMixin.upper",
    "تكست_بلوب_ميكسينس_سترينجليك_ميكسين_يندسويث": "textblob.mixins.StringlikeMixin.endswith",
    "تكست_بلوب_ميكسينس_كومبارابل_ميكسين": "textblob.mixins.ComparableMixin",
    "تكست_بلوب_وتيلس_تري_2_نص": "textblob.utils.tree2str",
    "تكست_بلوب_وتيلس_ستريب_بونك": "textblob.utils.strip_punc",
    "تكست_بلوب_وتيلس_صفّي_ينسيجنيفيكانت": "textblob.utils.filter_insignificant",
    "تكست_بلوب_وتيلس_لويرستريب": "textblob.utils.lowerstrip",
    "تكست_بلوب_وتيلس_هل_فيليليك": "textblob.utils.is_filelike",
    "تكست_بلوب_يكسيبتيونس_ترانسلاتور_خطأ": "textblob.exceptions.TranslatorError",
    "تكست_بلوب_يكسيبتيونس_ديبريكاتيون_خطأ": "textblob.exceptions.DeprecationError",
    "تكست_بلوب_يكسيبتيونس_فورمات_خطأ": "textblob.exceptions.FormatError",
    "تكست_بلوب_يكسيبتيونس_ميسينج_كوربوس_خطأ": "textblob.exceptions.MissingCorpusError",
    "تكست_بلوب_يكسيبتيونس_نص_بلوب_خطأ": "textblob.exceptions.TextBlobError",
    "تكست_بلوب_يكسيبتيونس_نوت_ترانسلاتيد": "textblob.exceptions.NotTranslated",
    "تكست_بلوب_ين_بارس": "textblob.en.parse",
    "تكست_بلوب_ين_بارسيتري": "textblob.en.parsetree",
    "تكست_بلوب_ين_بارسير": "textblob.en.Parser",
    "تكست_بلوب_ين_بارسير_جد_تاجس": "textblob.en.Parser.find_tags",
    "تكست_بلوب_ين_بارسير_جد_ليماتا": "textblob.en.Parser.find_lemmata",
    "تكست_بلوب_ين_بارسيرس_باتيرن_بارسير": "textblob.en.parsers.PatternParser",
    "تكست_بلوب_ين_بارسيرس_باتيرن_بارسير_بارس": "textblob.en.parsers.PatternParser.parse",
    "تكست_بلوب_ين_بوسيتيف": "textblob.en.positive",
    "تكست_بلوب_ين_بولاريتي": "textblob.en.polarity",
    "تكست_بلوب_ين_تاج": "textblob.en.tag",
    "تكست_بلوب_ين_تاجيرس_NLTK_تاجير": "textblob.en.taggers.NLTKTagger",
    "تكست_بلوب_ين_تاجيرس_NLTK_تاجير_تاج": "textblob.en.taggers.NLTKTagger.tag",
    "تكست_بلوب_ين_تاجيرس_باتيرن_تاجير": "textblob.en.taggers.PatternTagger",
    "تكست_بلوب_ين_تاجيرس_باتيرن_تاجير_تاج": "textblob.en.taggers.PatternTagger.tag",
    "تكست_بلوب_ين_توكينيز": "textblob.en.tokenize",
    "تكست_بلوب_ين_جد_ليماتا": "textblob.en.find_lemmata",
    "تكست_بلوب_ين_سوبجيكتيفيتي": "textblob.en.subjectivity",
    "تكست_بلوب_ين_سوجيست": "textblob.en.suggest",
    "تكست_بلوب_ين_سينتيمينت": "textblob.en.Sentiment",
    "تكست_بلوب_ين_سينتيمينت_حمّل": "textblob.en.Sentiment.load",
    "تكست_بلوب_ين_سينتيمينتس_باتيرن_اناليزير": "textblob.en.sentiments.PatternAnalyzer",
    "تكست_بلوب_ين_سينتيمينتس_باتيرن_اناليزير_اناليز": "textblob.en.sentiments.PatternAnalyzer.analyze",
    "تكست_بلوب_ين_سينتيمينتس_نيف_بيس_اناليزير": "textblob.en.sentiments.NaiveBayesAnalyzer",
    "تكست_بلوب_ين_سينتيمينتس_نيف_بيس_اناليزير_اناليز": "textblob.en.sentiments.NaiveBayesAnalyzer.analyze",
    "تكست_بلوب_ين_سينتيمينتس_نيف_بيس_اناليزير_ترين": "textblob.en.sentiments.NaiveBayesAnalyzer.train",
    "تكست_بلوب_ين_قسّم": "textblob.en.split",
    "تكست_بلوب_ين_نب_يكستراكتورس_فاست_NP_يكستراكتور": "textblob.en.np_extractors.FastNPExtractor",
    "تكست_بلوب_ين_نب_يكستراكتورس_فاست_NP_يكستراكتور_ترين": "textblob.en.np_extractors.FastNPExtractor.train",
    "تكست_بلوب_ين_نب_يكستراكتورس_فاست_NP_يكستراكتور_يكستراكت": "textblob.en.np_extractors.FastNPExtractor.extract",
    "تكست_بلوب_ين_نب_يكستراكتورس_كونل_يكستراكتور": "textblob.en.np_extractors.ConllExtractor",
    "تكست_بلوب_ين_نب_يكستراكتورس_كونل_يكستراكتور_يكستراكت": "textblob.en.np_extractors.ConllExtractor.extract",
    "تكست_بلوب_ين_نب_يكستراكتورس_مقطع_بارسير": "textblob.en.np_extractors.ChunkParser",
    "تكست_بلوب_ين_نب_يكستراكتورس_مقطع_بارسير_بارس": "textblob.en.np_extractors.ChunkParser.parse",
    "تكست_بلوب_ين_نب_يكستراكتورس_مقطع_بارسير_ترين": "textblob.en.np_extractors.ChunkParser.train",
    "تكست_بلوب_ين_ينفليكت_بلوراليز": "textblob.en.inflect.pluralize",
    "تكست_بلوب_ين_ينفليكت_سينجولاريز": "textblob.en.inflect.singularize",
}

TEXTBLOB_CONSTS = {
    "تكست_بلوب_أساس_TYPE_تشيكينج": "textblob.base.TYPE_CHECKING",
    "تكست_بلوب_أساس_ديسكريت": "textblob.base.DISCRETE",
    "تكست_بلوب_أساس_كونتينواوس": "textblob.base.CONTINUOUS",
    "تكست_بلوب_ديكوراتورس_TYPE_تشيكينج": "textblob.decorators.TYPE_CHECKING",
    "تكست_بلوب_سينتيمينتس_ديسكريت": "textblob.sentiments.DISCRETE",
    "تكست_بلوب_سينتيمينتس_كونتينواوس": "textblob.sentiments.CONTINUOUS",
    "تكست_بلوب_فورماتس_افتراضي_ينكودينج": "textblob.formats.DEFAULT_ENCODING",
    "تكست_بلوب_وتيلس_TYPE_تشيكينج": "textblob.utils.TYPE_CHECKING",
    "تكست_بلوب_يكسيبتيونس_ميسينج_كوربوس_ميساج": "textblob.exceptions.MISSING_CORPUS_MESSAGE",
    "تكست_بلوب_ين_CHUNK": "textblob.en.CHUNK",
    "تكست_بلوب_ين_PENN": "textblob.en.PENN",
    "تكست_بلوب_ين_PNP": "textblob.en.PNP",
    "تكست_بلوب_ين_POS": "textblob.en.POS",
    "تكست_بلوب_ين_WORD": "textblob.en.WORD",
    "تكست_بلوب_ين_سينتيمينتس_ديسكريت": "textblob.en.sentiments.DISCRETE",
    "تكست_بلوب_ين_سينتيمينتس_كونتينواوس": "textblob.en.sentiments.CONTINUOUS",
    "تكست_بلوب_ين_مودول": "textblob.en.MODULE",
    "تكست_بلوب_ين_ونيفيرسال": "textblob.en.UNIVERSAL",
    "تكست_بلوب_ين_ينفليكت_NOUN": "textblob.en.inflect.NOUN",
    "تكست_بلوب_ين_ينفليكت_TYPE_تشيكينج": "textblob.en.inflect.TYPE_CHECKING",
    "تكست_بلوب_ين_ينفليكت_VERB": "textblob.en.inflect.VERB",
    "تكست_بلوب_ين_ينفليكت_ادجيكتيف": "textblob.en.inflect.ADJECTIVE",
    "تكست_بلوب_ين_ينفليكت_ادفيرب": "textblob.en.inflect.ADVERB",
}

IMPORT_MODULES = ['textblob', 'textblob.base', 'textblob.blob', 'textblob.classifiers', 'textblob.decorators', 'textblob.download_corpora', 'textblob.en', 'textblob.en.inflect', 'textblob.en.np_extractors', 'textblob.en.parsers', 'textblob.en.sentiments', 'textblob.en.taggers', 'textblob.exceptions', 'textblob.formats', 'textblob.mixins', 'textblob.sentiments', 'textblob.tokenizers', 'textblob.utils']
IMPORT_CHECK = r"(?<![\w.])(?:textblob)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXTBLOB_HELP = [
    "# textblob - معالجة النصوص",
]

_TEXTBLOB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _textblob_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXTBLOB_CONSTS:
        return TEXTBLOB_CONSTS[word]
    if word in TEXTBLOB_FUNCS:
        return TEXTBLOB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXTBLOB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXTBLOB_TOKEN.sub(_textblob_replace, text)
