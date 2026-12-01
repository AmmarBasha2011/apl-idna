"""مولّد تلقائياً — مكتبة idna لـ APL.

أسماء النطاقات الدولية.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية idna، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

IDNA_FUNCS = {
    "ايدنا_كلي_مين": "idna.cli.main",
    "ايدنا_كوديك_تدفق_ريدير": "idna.codec.StreamReader",
    "ايدنا_كوديك_تدفق_وريتير": "idna.codec.StreamWriter",
    "ايدنا_كوديك_سيرتش_فونكتيون": "idna.codec.search_function",
    "ايدنا_كوديك_كوديك": "idna.codec.Codec",
    "ايدنا_كوديك_كوديك_ديكود": "idna.codec.Codec.decode",
    "ايدنا_كوديك_كوديك_ينكود": "idna.codec.Codec.encode",
    "ايدنا_كوديك_ينكريمينتال_ديكودير": "idna.codec.IncrementalDecoder",
    "ايدنا_كوديك_ينكريمينتال_ديكودير_جيتستات": "idna.codec.IncrementalDecoder.getstate",
    "ايدنا_كوديك_ينكريمينتال_ديكودير_ريسيت": "idna.codec.IncrementalDecoder.reset",
    "ايدنا_كوديك_ينكريمينتال_ديكودير_سيتستات": "idna.codec.IncrementalDecoder.setstate",
    "ايدنا_كوديك_ينكريمينتال_ينكودير": "idna.codec.IncrementalEncoder",
    "ايدنا_كوديك_ينكريمينتال_ينكودير_جيتستات": "idna.codec.IncrementalEncoder.getstate",
    "ايدنا_كوديك_ينكريمينتال_ينكودير_ريسيت": "idna.codec.IncrementalEncoder.reset",
    "ايدنا_كوديك_ينكريمينتال_ينكودير_سيتستات": "idna.codec.IncrementalEncoder.setstate",
    "ايدنا_كور_IDNA_بيدي_خطأ": "idna.core.IDNABidiError",
    "ايدنا_كور_IDNA_خطأ": "idna.core.IDNAError",
    "ايدنا_كور_الابيل": "idna.core.alabel",
    "ايدنا_كور_تشيك_بيدي": "idna.core.check_bidi",
    "ايدنا_كور_تشيك_لابيل": "idna.core.check_label",
    "ايدنا_كور_تشيك_نفك": "idna.core.check_nfc",
    "ايدنا_كور_تشيك_هيفين_وك": "idna.core.check_hyphen_ok",
    "ايدنا_كور_تشيك_ينيتيال_كومبينير": "idna.core.check_initial_combiner",
    "ايدنا_كور_ديكود": "idna.core.decode",
    "ايدنا_كور_فاليد_كونتيكستج": "idna.core.valid_contextj",
    "ايدنا_كور_فاليد_كونتيكستو": "idna.core.valid_contexto",
    "ايدنا_كور_فاليد_لابيل_طول": "idna.core.valid_label_length",
    "ايدنا_كور_فاليد_نص_طول": "idna.core.valid_string_length",
    "ايدنا_كور_وتس_46_ريماب": "idna.core.uts46_remap",
    "ايدنا_كور_ولابيل": "idna.core.ulabel",
    "ايدنا_كور_ينفاليد_كوديبوينت": "idna.core.InvalidCodepoint",
    "ايدنا_كور_ينفاليد_كوديبوينت_كونتيكست": "idna.core.InvalidCodepointContext",
    "ايدنا_كور_ينكود": "idna.core.encode",
    "ايدنا_كومبات_إلى_ASCII": "idna.compat.ToASCII",
    "ايدنا_كومبات_إلى_ونيكود": "idna.compat.ToUnicode",
    "ايدنا_كومبات_ناميبريب": "idna.compat.nameprep",
    "ايدنا_ينترانجيس_ينترانجيس_فروم_قائمة": "idna.intranges.intranges_from_list",
    "ايدنا_ينترانجيس_ينترانجيس_يحتوي": "idna.intranges.intranges_contain",
}

IDNA_CONSTS = {
    "ايدنا_كلي_TYPE_تشيكينج": "idna.cli.TYPE_CHECKING",
}

IMPORT_MODULES = ['idna', 'idna.cli', 'idna.codec', 'idna.compat', 'idna.core', 'idna.intranges']
IMPORT_CHECK = r"(?<![\w.])(?:idna)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

IDNA_HELP = [
    "# idna - أسماء النطاقات الدولية",
]

_IDNA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _idna_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in IDNA_CONSTS:
        return IDNA_CONSTS[word]
    if word in IDNA_FUNCS:
        return IDNA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def IDNA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _IDNA_TOKEN.sub(_idna_replace, text)
