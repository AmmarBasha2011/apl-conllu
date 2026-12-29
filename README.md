Last updated: 2026-12-06

# مكتبة conllu للغة APL

مكتبة conllu للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `conllu`.

## التثبيت

```
عمار مكتبة تحميل conllu
```

أو من داخل مشروعك:

```apl
استورد conllu
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `conllu`، فلازم تكون متسطبة:

```
pip install conllu
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 44، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كونلو_بارس` | `conllu.parse` | دالة |
| `كونلو_بارس_تري` | `conllu.parse_tree` | دالة |
| `كونلو_بارس_تري_ينكر` | `conllu.parse_tree_incr` | دالة |
| `كونلو_بارس_ينكر` | `conllu.parse_incr` | دالة |
| `كونلو_بارسير_بارس_بيريد_قائمة_قيمة` | `conllu.parser.parse_paired_list_value` | دالة |
| `كونلو_بارسير_بارس_توكين_اند_ميتاداتا` | `conllu.parser.parse_token_and_metadata` | دالة |
| `كونلو_بارسير_بارس_زوج_قيمة` | `conllu.parser.parse_pair_value` | دالة |
| `كونلو_بارسير_بارس_سطر` | `conllu.parser.parse_line` | دالة |
| `كونلو_بارسير_بارس_سينتينسيس` | `conllu.parser.parse_sentences` | دالة |
| `كونلو_بارسير_بارس_صحيح_قيمة` | `conllu.parser.parse_int_value` | دالة |
| `كونلو_بارسير_بارس_قاموس_قيمة` | `conllu.parser.parse_dict_value` | دالة |
| `كونلو_بارسير_بارس_كومينت_سطر` | `conllu.parser.parse_comment_line` | دالة |
| `كونلو_بارسير_بارس_نولابل_قيمة` | `conllu.parser.parse_nullable_value` | دالة |
| `كونلو_بارسير_بارس_يد_قيمة` | `conllu.parser.parse_id_value` | دالة |
| `كونلو_بارسير_رأس_إلى_توكين` | `conllu.parser.head_to_token` | دالة |
| `كونلو_بارسير_سيرياليز` | `conllu.parser.serialize` | دالة |
| `كونلو_بارسير_سيرياليز_فيلد` | `conllu.parser.serialize_field` | دالة |
| `كونلو_سيرياليزير_سيرياليز` | `conllu.serializer.serialize` | دالة |
| `كونلو_سيرياليزير_سيرياليز_فيلد` | `conllu.serializer.serialize_field` | دالة |
| `كونلو_موديلس_ترافيرس_قاموس` | `conllu.models.traverse_dict` | دالة |
| `كونلو_موديلس_توكين` | `conllu.models.Token` | دالة |
| `كونلو_موديلس_توكين_تري` | `conllu.models.TokenTree` | دالة |
| `كونلو_موديلس_توكين_تري_إلى_قائمة` | `conllu.models.TokenTree.to_list` | دالة |
| `كونلو_موديلس_توكين_تري_برينت_تري` | `conllu.models.TokenTree.print_tree` | دالة |
| `كونلو_موديلس_توكين_تري_سيرياليز` | `conllu.models.TokenTree.serialize` | دالة |
| `كونلو_موديلس_توكين_تري_ضبط_ميتاداتا` | `conllu.models.TokenTree.set_metadata` | دالة |
| `كونلو_موديلس_توكين_جلب` | `conllu.models.Token.get` | دالة |
| `كونلو_موديلس_توكين_قائمة` | `conllu.models.TokenList` | دالة |
| `كونلو_موديلس_توكين_قائمة_أدرج` | `conllu.models.TokenList.insert` | دالة |
| `كونلو_موديلس_توكين_قائمة_ألحق` | `conllu.models.TokenList.append` | دالة |
| `كونلو_موديلس_توكين_قائمة_إلى_تري` | `conllu.models.TokenList.to_tree` | دالة |
| `كونلو_موديلس_توكين_قائمة_امسح` | `conllu.models.TokenList.clear` | دالة |
| `كونلو_موديلس_توكين_قائمة_انسخ` | `conllu.models.TokenList.copy` | دالة |
| `كونلو_موديلس_توكين_قائمة_رأس_إلى_توكين` | `conllu.models.TokenList.head_to_token` | دالة |
| `كونلو_موديلس_توكين_قائمة_سيرياليز` | `conllu.models.TokenList.serialize` | دالة |
| `كونلو_موديلس_توكين_قائمة_صفّي` | `conllu.models.TokenList.filter` | دالة |
| `كونلو_موديلس_توكين_قائمة_مدّد` | `conllu.models.TokenList.extend` | دالة |
| `كونلو_موديلس_سينتينك_جينيراتور` | `conllu.models.SentenceGenerator` | دالة |
| `كونلو_موديلس_سينتينك_قائمة` | `conllu.models.SentenceList` | دالة |
| `كونلو_موديلس_سينتينك_قائمة_امسح` | `conllu.models.SentenceList.clear` | دالة |
| `كونلو_موديلس_سينتينك_قائمة_انسخ` | `conllu.models.SentenceList.copy` | دالة |
| `كونلو_موديلس_سينتينك_قائمة_مدّد` | `conllu.models.SentenceList.extend` | دالة |
| `كونلو_موديلس_ميتاداتا` | `conllu.models.Metadata` | دالة |
| `كونلو_يكسيبتيونس_بارس_استثناء` | `conllu.exceptions.ParseException` | دالة |
