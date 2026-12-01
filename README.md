# مكتبة textblob للغة APL

معالجة النصوص. كلمات عربية للغة APL تلف حزمة Python الحقيقية `textblob`.

## التثبيت

```
عمار مكتبة تحميل textblob
```

أو من داخل مشروعك:

```apl
استورد textblob
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `textblob`، فلازم تكون متسطبة:

```
pip install textblob
```

## الكلمات اللي بتضيفها

**199 عنصراً عربياً** (الدوال: 176، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تكست_بلوب_أساس_أساس_NP_يكستراكتور` | `textblob.base.BaseNPExtractor` | دالة |
| `تكست_بلوب_أساس_أساس_NP_يكستراكتور_يكستراكت` | `textblob.base.BaseNPExtractor.extract` | دالة |
| `تكست_بلوب_أساس_أساس_بارسير` | `textblob.base.BaseParser` | دالة |
| `تكست_بلوب_أساس_أساس_بارسير_بارس` | `textblob.base.BaseParser.parse` | دالة |
| `تكست_بلوب_أساس_أساس_تاجير` | `textblob.base.BaseTagger` | دالة |
| `تكست_بلوب_أساس_أساس_تاجير_تاج` | `textblob.base.BaseTagger.tag` | دالة |
| `تكست_بلوب_أساس_أساس_توكينيزير` | `textblob.base.BaseTokenizer` | دالة |
| `تكست_بلوب_أساس_أساس_توكينيزير_توكينيز` | `textblob.base.BaseTokenizer.tokenize` | دالة |
| `تكست_بلوب_أساس_أساس_توكينيزير_يتوكينيز` | `textblob.base.BaseTokenizer.itokenize` | دالة |
| `تكست_بلوب_أساس_أساس_سينتيمينت_اناليزير` | `textblob.base.BaseSentimentAnalyzer` | دالة |
| `تكست_بلوب_أساس_أساس_سينتيمينت_اناليزير_اناليز` | `textblob.base.BaseSentimentAnalyzer.analyze` | دالة |
| `تكست_بلوب_أساس_أساس_سينتيمينت_اناليزير_ترين` | `textblob.base.BaseSentimentAnalyzer.train` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب` | `textblob.blob.BaseBlob` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_بارس` | `textblob.blob.BaseBlob.parse` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_بوس_تاجس` | `textblob.blob.BaseBlob.pos_tags` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_بولاريتي` | `textblob.blob.BaseBlob.polarity` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_تاجس` | `textblob.blob.BaseBlob.tags` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_توكينس` | `textblob.blob.BaseBlob.tokens` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_توكينيز` | `textblob.blob.BaseBlob.tokenize` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_سوبجيكتيفيتي` | `textblob.blob.BaseBlob.subjectivity` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_سينتيمينت` | `textblob.blob.BaseBlob.sentiment` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_سينتيمينت_اسيسمينتس` | `textblob.blob.BaseBlob.sentiment_assessments` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_قسّم` | `textblob.blob.BaseBlob.split` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_كلاسيفي` | `textblob.blob.BaseBlob.classify` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_كلمات` | `textblob.blob.BaseBlob.words` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_كلمة_كاونتس` | `textblob.blob.BaseBlob.word_counts` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_كوريكت` | `textblob.blob.BaseBlob.correct` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_ناون_فراسيس` | `textblob.blob.BaseBlob.noun_phrases` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_نب_كاونتس` | `textblob.blob.BaseBlob.np_counts` | دالة |
| `تكست_بلوب_بلوب_أساس_بلوب_نجرامس` | `textblob.blob.BaseBlob.ngrams` | دالة |
| `تكست_بلوب_بلوب_بلوبير` | `textblob.blob.Blobber` | دالة |
| `تكست_بلوب_بلوب_سينتينك` | `textblob.blob.Sentence` | دالة |
| `تكست_بلوب_بلوب_كلمة` | `textblob.blob.Word` | دالة |
| `تكست_بلوب_بلوب_كلمة_بلوراليز` | `textblob.blob.Word.pluralize` | دالة |
| `تكست_بلوب_بلوب_كلمة_جلب_سينسيتس` | `textblob.blob.Word.get_synsets` | دالة |
| `تكست_بلوب_بلوب_كلمة_ديفين` | `textblob.blob.Word.define` | دالة |
| `تكست_بلوب_بلوب_كلمة_ديفينيتيونس` | `textblob.blob.Word.definitions` | دالة |
| `تكست_بلوب_بلوب_كلمة_سبيلتشيك` | `textblob.blob.Word.spellcheck` | دالة |
| `تكست_بلوب_بلوب_كلمة_ستيم` | `textblob.blob.Word.stem` | دالة |
| `تكست_بلوب_بلوب_كلمة_سينجولاريز` | `textblob.blob.Word.singularize` | دالة |
| `تكست_بلوب_بلوب_كلمة_سينسيتس` | `textblob.blob.Word.synsets` | دالة |
| `تكست_بلوب_بلوب_كلمة_قائمة` | `textblob.blob.WordList` | دالة |
| `تكست_بلوب_بلوب_كلمة_قائمة_ألحق` | `textblob.blob.WordList.append` | دالة |
| `تكست_بلوب_بلوب_كلمة_قائمة_بلوراليز` | `textblob.blob.WordList.pluralize` | دالة |
| `تكست_بلوب_بلوب_كلمة_قائمة_ستيم` | `textblob.blob.WordList.stem` | دالة |
| `تكست_بلوب_بلوب_كلمة_قائمة_سينجولاريز` | `textblob.blob.WordList.singularize` | دالة |
| `تكست_بلوب_بلوب_كلمة_قائمة_عدد` | `textblob.blob.WordList.count` | دالة |
| `تكست_بلوب_بلوب_كلمة_قائمة_لوير` | `textblob.blob.WordList.lower` | دالة |
| `تكست_بلوب_بلوب_كلمة_قائمة_ليماتيز` | `textblob.blob.WordList.lemmatize` | دالة |
| `تكست_بلوب_بلوب_كلمة_قائمة_مدّد` | `textblob.blob.WordList.extend` | دالة |
| `تكست_بلوب_بلوب_كلمة_قائمة_وبير` | `textblob.blob.WordList.upper` | دالة |
| `تكست_بلوب_بلوب_كلمة_كوريكت` | `textblob.blob.Word.correct` | دالة |
| `تكست_بلوب_بلوب_كلمة_ليما` | `textblob.blob.Word.lemma` | دالة |
| `تكست_بلوب_بلوب_كلمة_ليماتيز` | `textblob.blob.Word.lemmatize` | دالة |
| `تكست_بلوب_بلوب_نص_بلوب` | `textblob.blob.TextBlob` | دالة |
| `تكست_بلوب_بلوب_نص_بلوب_إلى_جسون` | `textblob.blob.TextBlob.to_json` | دالة |
| `تكست_بلوب_بلوب_نص_بلوب_سينتينسيس` | `textblob.blob.TextBlob.sentences` | دالة |
| `تكست_بلوب_بلوب_نص_بلوب_كلمات` | `textblob.blob.TextBlob.words` | دالة |
| `تكست_بلوب_توكينيزيرس_سينتينك_توكينيزير` | `textblob.tokenizers.SentenceTokenizer` | دالة |
| `تكست_بلوب_توكينيزيرس_سينتينك_توكينيزير_توكينيز` | `textblob.tokenizers.SentenceTokenizer.tokenize` | دالة |
| `تكست_بلوب_توكينيزيرس_كلمة_توكينيز` | `textblob.tokenizers.word_tokenize` | دالة |
| `تكست_بلوب_توكينيزيرس_كلمة_توكينيزير` | `textblob.tokenizers.WordTokenizer` | دالة |
| `تكست_بلوب_توكينيزيرس_كلمة_توكينيزير_توكينيز` | `textblob.tokenizers.WordTokenizer.tokenize` | دالة |
| `تكست_بلوب_دونلود_كوربورا_دونلود_كل` | `textblob.download_corpora.download_all` | دالة |
| `تكست_بلوب_دونلود_كوربورا_دونلود_ليت` | `textblob.download_corpora.download_lite` | دالة |
| `تكست_بلوب_دونلود_كوربورا_مين` | `textblob.download_corpora.main` | دالة |
| `تكست_بلوب_ديكوراتورس_ريكويريس_نلتك_كوربوس` | `textblob.decorators.requires_nltk_corpus` | دالة |
| `تكست_بلوب_ديكوراتورس_مخزّن_بروبيرتي` | `textblob.decorators.cached_property` | دالة |
| `تكست_بلوب_فورماتس_CSV` | `textblob.formats.CSV` | دالة |
| `تكست_بلوب_فورماتس_JSON` | `textblob.formats.JSON` | دالة |
| `تكست_بلوب_فورماتس_JSON_إلى_يتيرابل` | `textblob.formats.JSON.to_iterable` | دالة |
| `تكست_بلوب_فورماتس_JSON_ديتيكت` | `textblob.formats.JSON.detect` | دالة |
| `تكست_بلوب_فورماتس_TSV` | `textblob.formats.TSV` | دالة |
| `تكست_بلوب_فورماتس_أساس_فورمات` | `textblob.formats.BaseFormat` | دالة |
| `تكست_بلوب_فورماتس_أساس_فورمات_إلى_يتيرابل` | `textblob.formats.BaseFormat.to_iterable` | دالة |
| `تكست_بلوب_فورماتس_أساس_فورمات_ديتيكت` | `textblob.formats.BaseFormat.detect` | دالة |
| `تكست_بلوب_فورماتس_جلب_ريجيستري` | `textblob.formats.get_registry` | دالة |
| `تكست_بلوب_فورماتس_ديتيكت` | `textblob.formats.detect` | دالة |
| `تكست_بلوب_فورماتس_ديليميتيد_فورمات` | `textblob.formats.DelimitedFormat` | دالة |
| `تكست_بلوب_فورماتس_ديليميتيد_فورمات_إلى_يتيرابل` | `textblob.formats.DelimitedFormat.to_iterable` | دالة |
| `تكست_بلوب_فورماتس_ديليميتيد_فورمات_ديتيكت` | `textblob.formats.DelimitedFormat.detect` | دالة |
| `تكست_بلوب_فورماتس_ريجيستير` | `textblob.formats.register` | دالة |
| `تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير` | `textblob.classifiers.NLTKClassifier` | دالة |
| `تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير_اكوراسي` | `textblob.classifiers.NLTKClassifier.accuracy` | دالة |
| `تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير_ترين` | `textblob.classifiers.NLTKClassifier.train` | دالة |
| `تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير_حدّث` | `textblob.classifiers.NLTKClassifier.update` | دالة |
| `تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير_كلاسيفي` | `textblob.classifiers.NLTKClassifier.classify` | دالة |
| `تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير_كلاسيفير` | `textblob.classifiers.NLTKClassifier.classifier` | دالة |
| `تكست_بلوب_كلاسيفيرس_NLTK_كلاسيفير_لابيلس` | `textblob.classifiers.NLTKClassifier.labels` | دالة |
| `تكست_بلوب_كلاسيفيرس_أساس_كلاسيفير` | `textblob.classifiers.BaseClassifier` | دالة |
| `تكست_بلوب_كلاسيفيرس_أساس_كلاسيفير_ترين` | `textblob.classifiers.BaseClassifier.train` | دالة |
| `تكست_بلوب_كلاسيفيرس_أساس_كلاسيفير_كلاسيفي` | `textblob.classifiers.BaseClassifier.classify` | دالة |
| `تكست_بلوب_كلاسيفيرس_أساس_كلاسيفير_كلاسيفير` | `textblob.classifiers.BaseClassifier.classifier` | دالة |
| `تكست_بلوب_كلاسيفيرس_أساس_كلاسيفير_لابيلس` | `textblob.classifiers.BaseClassifier.labels` | دالة |
| `تكست_بلوب_كلاسيفيرس_أساس_كلاسيفير_يكستراكت_فيتوريس` | `textblob.classifiers.BaseClassifier.extract_features` | دالة |
| `تكست_بلوب_كلاسيفيرس_أقصى_ينت_كلاسيفير` | `textblob.classifiers.MaxEntClassifier` | دالة |
| `تكست_بلوب_كلاسيفيرس_أقصى_ينت_كلاسيفير_بروب_كلاسيفي` | `textblob.classifiers.MaxEntClassifier.prob_classify` | دالة |
| `تكست_بلوب_كلاسيفيرس_باسيك_يكستراكتور` | `textblob.classifiers.basic_extractor` | دالة |
| `تكست_بلوب_كلاسيفيرس_بوسيتيف_نيف_بيس_كلاسيفير` | `textblob.classifiers.PositiveNaiveBayesClassifier` | دالة |
| `تكست_بلوب_كلاسيفيرس_بوسيتيف_نيف_بيس_كلاسيفير_ترين` | `textblob.classifiers.PositiveNaiveBayesClassifier.train` | دالة |
| `تكست_بلوب_كلاسيفيرس_بوسيتيف_نيف_بيس_كلاسيفير_حدّث` | `textblob.classifiers.PositiveNaiveBayesClassifier.update` | دالة |
| `تكست_بلوب_كلاسيفيرس_ديسيسيون_تري_كلاسيفير` | `textblob.classifiers.DecisionTreeClassifier` | دالة |
| `تكست_بلوب_كلاسيفيرس_ديسيسيون_تري_كلاسيفير_بريتي_فورمات` | `textblob.classifiers.DecisionTreeClassifier.pretty_format` | دالة |
| `تكست_بلوب_كلاسيفيرس_ديسيسيون_تري_كلاسيفير_برينت` | `textblob.classifiers.DecisionTreeClassifier.pprint` | دالة |
| `تكست_بلوب_كلاسيفيرس_ديسيسيون_تري_كلاسيفير_بسيودوكود` | `textblob.classifiers.DecisionTreeClassifier.pseudocode` | دالة |
| `تكست_بلوب_كلاسيفيرس_نيف_بيس_كلاسيفير` | `textblob.classifiers.NaiveBayesClassifier` | دالة |
| `تكست_بلوب_كلاسيفيرس_نيف_بيس_كلاسيفير_بروب_كلاسيفي` | `textblob.classifiers.NaiveBayesClassifier.prob_classify` | دالة |
| `تكست_بلوب_كلاسيفيرس_نيف_بيس_كلاسيفير_شو_ينفورماتيف_فيتوريس` | `textblob.classifiers.NaiveBayesClassifier.show_informative_features` | دالة |
| `تكست_بلوب_كلاسيفيرس_نيف_بيس_كلاسيفير_ينفورماتيف_فيتوريس` | `textblob.classifiers.NaiveBayesClassifier.informative_features` | دالة |
| `تكست_بلوب_كلاسيفيرس_يحتوي_يكستراكتور` | `textblob.classifiers.contains_extractor` | دالة |
| `تكست_بلوب_ميكسينس_بلوب_كومبارابل_ميكسين` | `textblob.mixins.BlobComparableMixin` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين` | `textblob.mixins.StringlikeMixin` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_اربط` | `textblob.mixins.StringlikeMixin.join` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_تيتل` | `textblob.mixins.StringlikeMixin.title` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_جد` | `textblob.mixins.StringlikeMixin.find` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_رفيند` | `textblob.mixins.StringlikeMixin.rfind` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_ريبلاك` | `textblob.mixins.StringlikeMixin.replace` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_رينديكس` | `textblob.mixins.StringlikeMixin.rindex` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_ستارتس_ويث` | `textblob.mixins.StringlikeMixin.starts_with` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_ستارتسويث` | `textblob.mixins.StringlikeMixin.startswith` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_ستريب` | `textblob.mixins.StringlikeMixin.strip` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_فهرس` | `textblob.mixins.StringlikeMixin.index` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_فورمات` | `textblob.mixins.StringlikeMixin.format` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_قسّم` | `textblob.mixins.StringlikeMixin.split` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_لوير` | `textblob.mixins.StringlikeMixin.lower` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_نهاية_ويث` | `textblob.mixins.StringlikeMixin.ends_with` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_وبير` | `textblob.mixins.StringlikeMixin.upper` | دالة |
| `تكست_بلوب_ميكسينس_سترينجليك_ميكسين_يندسويث` | `textblob.mixins.StringlikeMixin.endswith` | دالة |
| `تكست_بلوب_ميكسينس_كومبارابل_ميكسين` | `textblob.mixins.ComparableMixin` | دالة |
| `تكست_بلوب_وتيلس_تري_2_نص` | `textblob.utils.tree2str` | دالة |
| `تكست_بلوب_وتيلس_ستريب_بونك` | `textblob.utils.strip_punc` | دالة |
| `تكست_بلوب_وتيلس_صفّي_ينسيجنيفيكانت` | `textblob.utils.filter_insignificant` | دالة |
| `تكست_بلوب_وتيلس_لويرستريب` | `textblob.utils.lowerstrip` | دالة |
| `تكست_بلوب_وتيلس_هل_فيليليك` | `textblob.utils.is_filelike` | دالة |
| `تكست_بلوب_يكسيبتيونس_ترانسلاتور_خطأ` | `textblob.exceptions.TranslatorError` | دالة |
| `تكست_بلوب_يكسيبتيونس_ديبريكاتيون_خطأ` | `textblob.exceptions.DeprecationError` | دالة |
| `تكست_بلوب_يكسيبتيونس_فورمات_خطأ` | `textblob.exceptions.FormatError` | دالة |
| `تكست_بلوب_يكسيبتيونس_ميسينج_كوربوس_خطأ` | `textblob.exceptions.MissingCorpusError` | دالة |
| `تكست_بلوب_يكسيبتيونس_نص_بلوب_خطأ` | `textblob.exceptions.TextBlobError` | دالة |
| `تكست_بلوب_يكسيبتيونس_نوت_ترانسلاتيد` | `textblob.exceptions.NotTranslated` | دالة |
| `تكست_بلوب_ين_بارس` | `textblob.en.parse` | دالة |
| `تكست_بلوب_ين_بارسيتري` | `textblob.en.parsetree` | دالة |
| `تكست_بلوب_ين_بارسير` | `textblob.en.Parser` | دالة |
| `تكست_بلوب_ين_بارسير_جد_تاجس` | `textblob.en.Parser.find_tags` | دالة |
| `تكست_بلوب_ين_بارسير_جد_ليماتا` | `textblob.en.Parser.find_lemmata` | دالة |
| `تكست_بلوب_ين_بارسيرس_باتيرن_بارسير` | `textblob.en.parsers.PatternParser` | دالة |
| `تكست_بلوب_ين_بارسيرس_باتيرن_بارسير_بارس` | `textblob.en.parsers.PatternParser.parse` | دالة |
| `تكست_بلوب_ين_بوسيتيف` | `textblob.en.positive` | دالة |
| `تكست_بلوب_ين_بولاريتي` | `textblob.en.polarity` | دالة |
| `تكست_بلوب_ين_تاج` | `textblob.en.tag` | دالة |
| `تكست_بلوب_ين_تاجيرس_NLTK_تاجير` | `textblob.en.taggers.NLTKTagger` | دالة |
| `تكست_بلوب_ين_تاجيرس_NLTK_تاجير_تاج` | `textblob.en.taggers.NLTKTagger.tag` | دالة |
| `تكست_بلوب_ين_تاجيرس_باتيرن_تاجير` | `textblob.en.taggers.PatternTagger` | دالة |
| `تكست_بلوب_ين_تاجيرس_باتيرن_تاجير_تاج` | `textblob.en.taggers.PatternTagger.tag` | دالة |
| `تكست_بلوب_ين_توكينيز` | `textblob.en.tokenize` | دالة |
| `تكست_بلوب_ين_جد_ليماتا` | `textblob.en.find_lemmata` | دالة |
| `تكست_بلوب_ين_سوبجيكتيفيتي` | `textblob.en.subjectivity` | دالة |
| `تكست_بلوب_ين_سوجيست` | `textblob.en.suggest` | دالة |
| `تكست_بلوب_ين_سينتيمينت` | `textblob.en.Sentiment` | دالة |
| `تكست_بلوب_ين_سينتيمينت_حمّل` | `textblob.en.Sentiment.load` | دالة |
| `تكست_بلوب_ين_سينتيمينتس_باتيرن_اناليزير` | `textblob.en.sentiments.PatternAnalyzer` | دالة |
| `تكست_بلوب_ين_سينتيمينتس_باتيرن_اناليزير_اناليز` | `textblob.en.sentiments.PatternAnalyzer.analyze` | دالة |
| `تكست_بلوب_ين_سينتيمينتس_نيف_بيس_اناليزير` | `textblob.en.sentiments.NaiveBayesAnalyzer` | دالة |
| `تكست_بلوب_ين_سينتيمينتس_نيف_بيس_اناليزير_اناليز` | `textblob.en.sentiments.NaiveBayesAnalyzer.analyze` | دالة |
| `تكست_بلوب_ين_سينتيمينتس_نيف_بيس_اناليزير_ترين` | `textblob.en.sentiments.NaiveBayesAnalyzer.train` | دالة |
| `تكست_بلوب_ين_قسّم` | `textblob.en.split` | دالة |
| `تكست_بلوب_ين_نب_يكستراكتورس_فاست_NP_يكستراكتور` | `textblob.en.np_extractors.FastNPExtractor` | دالة |
| `تكست_بلوب_ين_نب_يكستراكتورس_فاست_NP_يكستراكتور_ترين` | `textblob.en.np_extractors.FastNPExtractor.train` | دالة |
| `تكست_بلوب_ين_نب_يكستراكتورس_فاست_NP_يكستراكتور_يكستراكت` | `textblob.en.np_extractors.FastNPExtractor.extract` | دالة |
| `تكست_بلوب_ين_نب_يكستراكتورس_كونل_يكستراكتور` | `textblob.en.np_extractors.ConllExtractor` | دالة |
| `تكست_بلوب_ين_نب_يكستراكتورس_كونل_يكستراكتور_يكستراكت` | `textblob.en.np_extractors.ConllExtractor.extract` | دالة |
| `تكست_بلوب_ين_نب_يكستراكتورس_مقطع_بارسير` | `textblob.en.np_extractors.ChunkParser` | دالة |
| `تكست_بلوب_ين_نب_يكستراكتورس_مقطع_بارسير_بارس` | `textblob.en.np_extractors.ChunkParser.parse` | دالة |
| `تكست_بلوب_ين_نب_يكستراكتورس_مقطع_بارسير_ترين` | `textblob.en.np_extractors.ChunkParser.train` | دالة |
| `تكست_بلوب_ين_ينفليكت_بلوراليز` | `textblob.en.inflect.pluralize` | دالة |
| `تكست_بلوب_ين_ينفليكت_سينجولاريز` | `textblob.en.inflect.singularize` | دالة |
| `تكست_بلوب_أساس_TYPE_تشيكينج` | `textblob.base.TYPE_CHECKING` | ثابت |
| `تكست_بلوب_أساس_ديسكريت` | `textblob.base.DISCRETE` | ثابت |
| `تكست_بلوب_أساس_كونتينواوس` | `textblob.base.CONTINUOUS` | ثابت |
| `تكست_بلوب_ديكوراتورس_TYPE_تشيكينج` | `textblob.decorators.TYPE_CHECKING` | ثابت |
| `تكست_بلوب_سينتيمينتس_ديسكريت` | `textblob.sentiments.DISCRETE` | ثابت |
| `تكست_بلوب_سينتيمينتس_كونتينواوس` | `textblob.sentiments.CONTINUOUS` | ثابت |
| `تكست_بلوب_فورماتس_افتراضي_ينكودينج` | `textblob.formats.DEFAULT_ENCODING` | ثابت |
| `تكست_بلوب_وتيلس_TYPE_تشيكينج` | `textblob.utils.TYPE_CHECKING` | ثابت |
| `تكست_بلوب_يكسيبتيونس_ميسينج_كوربوس_ميساج` | `textblob.exceptions.MISSING_CORPUS_MESSAGE` | ثابت |
| `تكست_بلوب_ين_CHUNK` | `textblob.en.CHUNK` | ثابت |
| `تكست_بلوب_ين_PENN` | `textblob.en.PENN` | ثابت |
| `تكست_بلوب_ين_PNP` | `textblob.en.PNP` | ثابت |
| `تكست_بلوب_ين_POS` | `textblob.en.POS` | ثابت |
| `تكست_بلوب_ين_WORD` | `textblob.en.WORD` | ثابت |
| `تكست_بلوب_ين_سينتيمينتس_ديسكريت` | `textblob.en.sentiments.DISCRETE` | ثابت |
| `تكست_بلوب_ين_سينتيمينتس_كونتينواوس` | `textblob.en.sentiments.CONTINUOUS` | ثابت |
| `تكست_بلوب_ين_مودول` | `textblob.en.MODULE` | ثابت |
| `تكست_بلوب_ين_ونيفيرسال` | `textblob.en.UNIVERSAL` | ثابت |
| `تكست_بلوب_ين_ينفليكت_NOUN` | `textblob.en.inflect.NOUN` | ثابت |
| `تكست_بلوب_ين_ينفليكت_TYPE_تشيكينج` | `textblob.en.inflect.TYPE_CHECKING` | ثابت |
| `تكست_بلوب_ين_ينفليكت_VERB` | `textblob.en.inflect.VERB` | ثابت |
| `تكست_بلوب_ين_ينفليكت_ادجيكتيف` | `textblob.en.inflect.ADJECTIVE` | ثابت |
| `تكست_بلوب_ين_ينفليكت_ادفيرب` | `textblob.en.inflect.ADVERB` | ثابت |
