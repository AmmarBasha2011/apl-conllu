"""مولّد تلقائياً — مكتبة conllu لـ APL.

مكتبة conllu للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية conllu، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CONLLU_FUNCS = {
    "كونلو_بارس": "conllu.parse",
    "كونلو_بارس_تري": "conllu.parse_tree",
    "كونلو_بارس_تري_ينكر": "conllu.parse_tree_incr",
    "كونلو_بارس_ينكر": "conllu.parse_incr",
    "كونلو_بارسير_بارس_بيريد_قائمة_قيمة": "conllu.parser.parse_paired_list_value",
    "كونلو_بارسير_بارس_توكين_اند_ميتاداتا": "conllu.parser.parse_token_and_metadata",
    "كونلو_بارسير_بارس_زوج_قيمة": "conllu.parser.parse_pair_value",
    "كونلو_بارسير_بارس_سطر": "conllu.parser.parse_line",
    "كونلو_بارسير_بارس_سينتينسيس": "conllu.parser.parse_sentences",
    "كونلو_بارسير_بارس_صحيح_قيمة": "conllu.parser.parse_int_value",
    "كونلو_بارسير_بارس_قاموس_قيمة": "conllu.parser.parse_dict_value",
    "كونلو_بارسير_بارس_كومينت_سطر": "conllu.parser.parse_comment_line",
    "كونلو_بارسير_بارس_نولابل_قيمة": "conllu.parser.parse_nullable_value",
    "كونلو_بارسير_بارس_يد_قيمة": "conllu.parser.parse_id_value",
    "كونلو_بارسير_رأس_إلى_توكين": "conllu.parser.head_to_token",
    "كونلو_بارسير_سيرياليز": "conllu.parser.serialize",
    "كونلو_بارسير_سيرياليز_فيلد": "conllu.parser.serialize_field",
    "كونلو_سيرياليزير_سيرياليز": "conllu.serializer.serialize",
    "كونلو_سيرياليزير_سيرياليز_فيلد": "conllu.serializer.serialize_field",
    "كونلو_موديلس_ترافيرس_قاموس": "conllu.models.traverse_dict",
    "كونلو_موديلس_توكين": "conllu.models.Token",
    "كونلو_موديلس_توكين_تري": "conllu.models.TokenTree",
    "كونلو_موديلس_توكين_تري_إلى_قائمة": "conllu.models.TokenTree.to_list",
    "كونلو_موديلس_توكين_تري_برينت_تري": "conllu.models.TokenTree.print_tree",
    "كونلو_موديلس_توكين_تري_سيرياليز": "conllu.models.TokenTree.serialize",
    "كونلو_موديلس_توكين_تري_ضبط_ميتاداتا": "conllu.models.TokenTree.set_metadata",
    "كونلو_موديلس_توكين_جلب": "conllu.models.Token.get",
    "كونلو_موديلس_توكين_قائمة": "conllu.models.TokenList",
    "كونلو_موديلس_توكين_قائمة_أدرج": "conllu.models.TokenList.insert",
    "كونلو_موديلس_توكين_قائمة_ألحق": "conllu.models.TokenList.append",
    "كونلو_موديلس_توكين_قائمة_إلى_تري": "conllu.models.TokenList.to_tree",
    "كونلو_موديلس_توكين_قائمة_امسح": "conllu.models.TokenList.clear",
    "كونلو_موديلس_توكين_قائمة_انسخ": "conllu.models.TokenList.copy",
    "كونلو_موديلس_توكين_قائمة_رأس_إلى_توكين": "conllu.models.TokenList.head_to_token",
    "كونلو_موديلس_توكين_قائمة_سيرياليز": "conllu.models.TokenList.serialize",
    "كونلو_موديلس_توكين_قائمة_صفّي": "conllu.models.TokenList.filter",
    "كونلو_موديلس_توكين_قائمة_مدّد": "conllu.models.TokenList.extend",
    "كونلو_موديلس_سينتينك_جينيراتور": "conllu.models.SentenceGenerator",
    "كونلو_موديلس_سينتينك_قائمة": "conllu.models.SentenceList",
    "كونلو_موديلس_سينتينك_قائمة_امسح": "conllu.models.SentenceList.clear",
    "كونلو_موديلس_سينتينك_قائمة_انسخ": "conllu.models.SentenceList.copy",
    "كونلو_موديلس_سينتينك_قائمة_مدّد": "conllu.models.SentenceList.extend",
    "كونلو_موديلس_ميتاداتا": "conllu.models.Metadata",
    "كونلو_يكسيبتيونس_بارس_استثناء": "conllu.exceptions.ParseException",
}

CONLLU_CONSTS = {
}

IMPORT_MODULES = ['conllu', 'conllu.exceptions', 'conllu.models', 'conllu.parser', 'conllu.serializer']
IMPORT_CHECK = r"(?<![\w.])(?:conllu)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CONLLU_HELP = [
    "# conllu - مكتبة conllu للغة APL",
]

_CONLLU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _conllu_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CONLLU_CONSTS:
        return CONLLU_CONSTS[word]
    if word in CONLLU_FUNCS:
        return CONLLU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CONLLU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CONLLU_TOKEN.sub(_conllu_replace, text)
