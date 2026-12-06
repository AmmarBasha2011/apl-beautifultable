"""مولّد تلقائياً — مكتبة beautifultable لـ APL.

مكتبة beautifultable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية beautifultable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BEAUTIFULTABLE_FUNCS = {
    "بيوتيفولتابل_أساس_BT_أساس_رو": "beautifultable.base.BTBaseRow",
    "بيوتيفولتابل_أساس_BT_أساس_قائمة": "beautifultable.base.BTBaseList",
    "بيوتيفولتابل_أساس_BT_أساس_قائمة_عدد": "beautifultable.base.BTBaseList.count",
    "بيوتيفولتابل_أساس_BT_أساس_قائمة_فهرس": "beautifultable.base.BTBaseList.index",
    "بيوتيفولتابل_أساس_BT_أساس_كولومن": "beautifultable.base.BTBaseColumn",
    "بيوتيفولتابل_انسي_ANSI_مولتي_بيت_نص": "beautifultable.ansi.ANSIMultiByteString",
    "بيوتيفولتابل_انسي_ANSI_مولتي_بيت_نص_تيرمويدث": "beautifultable.ansi.ANSIMultiByteString.termwidth",
    "بيوتيفولتابل_انسي_ANSI_مولتي_بيت_نص_وراب": "beautifultable.ansi.ANSIMultiByteString.wrap",
    "بيوتيفولتابل_بيوتيفولتابل_BT_بوردير": "beautifultable.beautifultable.BTBorder",
    "بيوتيفولتابل_بيوتيفولتابل_BT_تابل_بيانات": "beautifultable.beautifultable.BTTableData",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل": "beautifultable.beautifultable.BeautifulTable",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_أدرج_رو": "beautifultable.beautifultable.BeautifulTable.insert_row",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_أدرج_كولومن": "beautifultable.beautifultable.BeautifulTable.insert_column",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_ألحق_رو": "beautifultable.beautifultable.BeautifulTable.append_row",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_ألحق_كولومن": "beautifultable.beautifultable.BeautifulTable.append_column",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_إلى_دف": "beautifultable.beautifultable.BeautifulTable.to_df",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_إلى_كسف": "beautifultable.beautifultable.BeautifulTable.to_csv",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_اسحب_رو": "beautifultable.beautifultable.BeautifulTable.pop_row",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_اسحب_كولومن": "beautifultable.beautifultable.BeautifulTable.pop_column",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_اعكس": "beautifultable.beautifultable.BeautifulTable.reverse",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_امسح": "beautifultable.beautifultable.BeautifulTable.clear",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_انسخ": "beautifultable.beautifultable.BeautifulTable.copy",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_تدفق": "beautifultable.beautifultable.BeautifulTable.stream",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_جلب_تابل_ويدث": "beautifultable.beautifultable.BeautifulTable.get_table_width",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_جلب_كولومن": "beautifultable.beautifultable.BeautifulTable.get_column",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_جلب_كولومن_فهرس": "beautifultable.beautifultable.BeautifulTable.get_column_index",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_جلب_كولومن_هيدير": "beautifultable.beautifultable.BeautifulTable.get_column_header",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_جلب_نص": "beautifultable.beautifultable.BeautifulTable.get_string",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_حدّث_رو": "beautifultable.beautifultable.BeautifulTable.update_row",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_حدّث_كولومن": "beautifultable.beautifultable.BeautifulTable.update_column",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_رتّب": "beautifultable.beautifultable.BeautifulTable.sort",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_صفّي": "beautifultable.beautifultable.BeautifulTable.filter",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_ضبط_بادينج_ويدثس": "beautifultable.beautifultable.BeautifulTable.set_padding_widths",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_ضبط_ستيل": "beautifultable.beautifultable.BeautifulTable.set_style",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_فروم_دف": "beautifultable.beautifultable.BeautifulTable.from_df",
    "بيوتيفولتابل_بيوتيفولتابل_بيوتيفول_تابل_فروم_كسف": "beautifultable.beautifultable.BeautifulTable.from_csv",
    "بيوتيفولتابل_ستيليس_افتراضي_ستيل": "beautifultable.styles.DefaultStyle",
    "بيوتيفولتابل_ستيليس_بوكس_ستيل": "beautifultable.styles.BoxStyle",
    "بيوتيفولتابل_ستيليس_جريد_ستيل": "beautifultable.styles.GridStyle",
    "بيوتيفولتابل_ستيليس_داوبليد_بوكس_ستيل": "beautifultable.styles.DoubledBoxStyle",
    "بيوتيفولتابل_ستيليس_دوتيد_ستيل": "beautifultable.styles.DottedStyle",
    "بيوتيفولتابل_ستيليس_راونديد_ستيل": "beautifultable.styles.RoundedStyle",
    "بيوتيفولتابل_ستيليس_ريستروكتوريد_نص_ستيل": "beautifultable.styles.RestructuredTextStyle",
    "بيوتيفولتابل_ستيليس_سيباراتيد_ستيل": "beautifultable.styles.SeparatedStyle",
    "بيوتيفولتابل_ستيليس_كومباكت_ستيل": "beautifultable.styles.CompactStyle",
    "بيوتيفولتابل_ستيليس_ماركدون_ستيل": "beautifultable.styles.MarkdownStyle",
    "بيوتيفولتابل_ستيليس_مي_SQL_ستيل": "beautifultable.styles.MySQLStyle",
    "بيوتيفولتابل_ستيليس_نو_ستيل": "beautifultable.styles.NoStyle",
    "بيوتيفولتابل_ميتا_اليجنمينت_ميتا_بيانات": "beautifultable.meta.AlignmentMetaData",
    "بيوتيفولتابل_ميتا_اليجنمينت_ميتا_بيانات_فاليدات": "beautifultable.meta.AlignmentMetaData.validate",
    "بيوتيفولتابل_ميتا_ميتا_بيانات": "beautifultable.meta.MetaData",
    "بيوتيفولتابل_ميتا_ميتا_بيانات_فاليدات": "beautifultable.meta.MetaData.validate",
    "بيوتيفولتابل_ميتا_نون_نيجاتيف_ينتيجير_ميتا_بيانات": "beautifultable.meta.NonNegativeIntegerMetaData",
    "بيوتيفولتابل_ميتا_نون_نيجاتيف_ينتيجير_ميتا_بيانات_فاليدات": "beautifultable.meta.NonNegativeIntegerMetaData.validate",
    "بيوتيفولتابل_هيلبيرس_BT_رو_بيانات": "beautifultable.helpers.BTRowData",
    "بيوتيفولتابل_هيلبيرس_BT_رو_بيانات_اسديكت": "beautifultable.helpers.BTRowData.asdict",
    "بيوتيفولتابل_هيلبيرس_BT_رو_بيانات_اسليست": "beautifultable.helpers.BTRowData.aslist",
    "بيوتيفولتابل_هيلبيرس_BT_رو_كوليكتيون": "beautifultable.helpers.BTRowCollection",
    "بيوتيفولتابل_هيلبيرس_BT_رو_كوليكتيون_أدرج": "beautifultable.helpers.BTRowCollection.insert",
    "بيوتيفولتابل_هيلبيرس_BT_رو_كوليكتيون_ألحق": "beautifultable.helpers.BTRowCollection.append",
    "بيوتيفولتابل_هيلبيرس_BT_رو_كوليكتيون_اسحب": "beautifultable.helpers.BTRowCollection.pop",
    "بيوتيفولتابل_هيلبيرس_BT_رو_كوليكتيون_اعكس": "beautifultable.helpers.BTRowCollection.reverse",
    "بيوتيفولتابل_هيلبيرس_BT_رو_كوليكتيون_امسح": "beautifultable.helpers.BTRowCollection.clear",
    "بيوتيفولتابل_هيلبيرس_BT_رو_كوليكتيون_حدّث": "beautifultable.helpers.BTRowCollection.update",
    "بيوتيفولتابل_هيلبيرس_BT_رو_كوليكتيون_رتّب": "beautifultable.helpers.BTRowCollection.sort",
    "بيوتيفولتابل_هيلبيرس_BT_رو_كوليكتيون_صفّي": "beautifultable.helpers.BTRowCollection.filter",
    "بيوتيفولتابل_هيلبيرس_BT_رو_هيدير": "beautifultable.helpers.BTRowHeader",
    "بيوتيفولتابل_هيلبيرس_BT_كولومن_بيانات": "beautifultable.helpers.BTColumnData",
    "بيوتيفولتابل_هيلبيرس_BT_كولومن_بيانات_اسديكت": "beautifultable.helpers.BTColumnData.asdict",
    "بيوتيفولتابل_هيلبيرس_BT_كولومن_بيانات_اسليست": "beautifultable.helpers.BTColumnData.aslist",
    "بيوتيفولتابل_هيلبيرس_BT_كولومن_كوليكتيون": "beautifultable.helpers.BTColumnCollection",
    "بيوتيفولتابل_هيلبيرس_BT_كولومن_كوليكتيون_أدرج": "beautifultable.helpers.BTColumnCollection.insert",
    "بيوتيفولتابل_هيلبيرس_BT_كولومن_كوليكتيون_ألحق": "beautifultable.helpers.BTColumnCollection.append",
    "بيوتيفولتابل_هيلبيرس_BT_كولومن_كوليكتيون_اسحب": "beautifultable.helpers.BTColumnCollection.pop",
    "بيوتيفولتابل_هيلبيرس_BT_كولومن_كوليكتيون_امسح": "beautifultable.helpers.BTColumnCollection.clear",
    "بيوتيفولتابل_هيلبيرس_BT_كولومن_كوليكتيون_حدّث": "beautifultable.helpers.BTColumnCollection.update",
    "بيوتيفولتابل_هيلبيرس_BT_كولومن_هيدير": "beautifultable.helpers.BTColumnHeader",
    "بيوتيفولتابل_هيلبيرس_BT_كوليكتيون_مكرر": "beautifultable.helpers.BTCollectionIterator",
    "بيوتيفولتابل_وتيلس_إلى_نوميريك": "beautifultable.utils.to_numeric",
    "بيوتيفولتابل_وتيلس_بر_بروسيس": "beautifultable.utils.pre_process",
    "بيوتيفولتابل_وتيلس_تيرمويدث": "beautifultable.utils.termwidth",
    "بيوتيفولتابل_وتيلس_تيكستوراب": "beautifultable.utils.textwrap",
    "بيوتيفولتابل_وتيلس_ديبريكاتيد": "beautifultable.utils.deprecated",
    "بيوتيفولتابل_وتيلس_ديبريكاتيد_بارام": "beautifultable.utils.deprecated_param",
    "بيوتيفولتابل_وتيلس_ديبريكاتيون_ميساج": "beautifultable.utils.deprecation_message",
    "بيوتيفولتابل_وتيلس_ينسور_نوع": "beautifultable.utils.ensure_type",
    "بيوتيفولتابل_ينومس_اليجنمينت": "beautifultable.enums.Alignment",
    "بيوتيفولتابل_ينومس_ستيل": "beautifultable.enums.Style",
    "بيوتيفولتابل_ينومس_سيجن_نمط": "beautifultable.enums.SignMode",
    "بيوتيفولتابل_ينومس_ويدث_يكسيد_بوليسي": "beautifultable.enums.WidthExceedPolicy",
}

BEAUTIFULTABLE_CONSTS = {
    "بيوتيفولتابل_انسي_ANSI_مولتي_بيت_نص_ANSI_RESET": "beautifultable.ansi.ANSIMultiByteString.ANSI_RESET",
}

IMPORT_MODULES = ['beautifultable', 'beautifultable.ansi', 'beautifultable.base', 'beautifultable.beautifultable', 'beautifultable.enums', 'beautifultable.helpers', 'beautifultable.meta', 'beautifultable.styles', 'beautifultable.utils']
IMPORT_CHECK = r"(?<![\w.])(?:beautifultable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BEAUTIFULTABLE_HELP = [
    "# beautifultable - مكتبة beautifultable للغة APL",
]

_BEAUTIFULTABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _beautifultable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BEAUTIFULTABLE_CONSTS:
        return BEAUTIFULTABLE_CONSTS[word]
    if word in BEAUTIFULTABLE_FUNCS:
        return BEAUTIFULTABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BEAUTIFULTABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BEAUTIFULTABLE_TOKEN.sub(_beautifultable_replace, text)
