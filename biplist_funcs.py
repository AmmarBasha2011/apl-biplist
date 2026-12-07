"""مولّد تلقائياً — مكتبة biplist لـ APL.

مكتبة biplist للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية biplist، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BIPLIST_FUNCS = {
    "بيبليست_اقرأ_بليست": "biplist.readPlist",
    "بيبليست_اقرأ_بليست_فروم_نص": "biplist.readPlistFromString",
    "بيبليست_اكتب_بليست": "biplist.writePlist",
    "بيبليست_اكتب_بليست_إلى_نص": "biplist.writePlistToString",
    "بيبليست_بليست_بيت_كاونتس": "biplist.PlistByteCounts",
    "بيبليست_بليست_تريلير": "biplist.PlistTrailer",
    "بيبليست_بليست_ريدير": "biplist.PlistReader",
    "بيبليست_بليست_ريدير_اقرأ_اري": "biplist.PlistReader.readArray",
    "بيبليست_بليست_ريدير_اقرأ_اسي_نص": "biplist.PlistReader.readAsciiString",
    "بيبليست_بليست_ريدير_اقرأ_بيانات": "biplist.PlistReader.readData",
    "بيبليست_بليست_ريدير_اقرأ_تاريخ": "biplist.PlistReader.readDate",
    "بيبليست_بليست_ريدير_اقرأ_روت": "biplist.PlistReader.readRoot",
    "بيبليست_بليست_ريدير_اقرأ_ريفس": "biplist.PlistReader.readRefs",
    "بيبليست_بليست_ريدير_اقرأ_ريل": "biplist.PlistReader.readReal",
    "بيبليست_بليست_ريدير_اقرأ_قاموس": "biplist.PlistReader.readDict",
    "بيبليست_بليست_ريدير_اقرأ_كونتينتس": "biplist.PlistReader.readContents",
    "بيبليست_بليست_ريدير_اقرأ_وبجيكت": "biplist.PlistReader.readObject",
    "بيبليست_بليست_ريدير_اقرأ_ونيكود": "biplist.PlistReader.readUnicode",
    "بيبليست_بليست_ريدير_اقرأ_ويد": "biplist.PlistReader.readUid",
    "بيبليست_بليست_ريدير_اقرأ_ينتيجير": "biplist.PlistReader.readInteger",
    "بيبليست_بليست_ريدير_بارس": "biplist.PlistReader.parse",
    "بيبليست_بليست_ريدير_بداية_وفسيت_بروتيكتيون": "biplist.PlistReader.beginOffsetProtection",
    "بيبليست_بليست_ريدير_جلب_سيزيد_ينتيجير": "biplist.PlistReader.getSizedInteger",
    "بيبليست_بليست_ريدير_ريسيت": "biplist.PlistReader.reset",
    "بيبليست_بليست_ريدير_ضبط_كورينت_وفسيت_إلى_وبجيكت_رقم": "biplist.PlistReader.setCurrentOffsetToObjectNumber",
    "بيبليست_بليست_ريدير_نهاية_وفسيت_بروتيكتيون": "biplist.PlistReader.endOffsetProtection",
    "بيبليست_بليست_وريتير": "biplist.PlistWriter",
    "بيبليست_بليست_وريتير_اكتب_روت": "biplist.PlistWriter.writeRoot",
    "بيبليست_بليست_وريتير_اكتب_وبجيكت": "biplist.PlistWriter.writeObject",
    "بيبليست_بليست_وريتير_اكتب_وبجيكت_ريفيرينك": "biplist.PlistWriter.writeObjectReference",
    "بيبليست_بليست_وريتير_اكتب_وفسيت_تابل": "biplist.PlistWriter.writeOffsetTable",
    "بيبليست_بليست_وريتير_بداية_ريكورسيون_بروتيكتيون": "biplist.PlistWriter.beginRecursionProtection",
    "بيبليست_بليست_وريتير_بوسيتيون_من_وبجيكت_ريفيرينك": "biplist.PlistWriter.positionOfObjectReference",
    "بيبليست_بليست_وريتير_بيناري_ريل": "biplist.PlistWriter.binaryReal",
    "بيبليست_بليست_وريتير_بيناري_صحيح": "biplist.PlistWriter.binaryInt",
    "بيبليست_بليست_وريتير_ريسيت": "biplist.PlistWriter.reset",
    "بيبليست_بليست_وريتير_ريل_حجم": "biplist.PlistWriter.realSize",
    "بيبليست_بليست_وريتير_صحيح_حجم": "biplist.PlistWriter.intSize",
    "بيبليست_بليست_وريتير_كومبوت_وفسيتس": "biplist.PlistWriter.computeOffsets",
    "بيبليست_بليست_وريتير_نهاية_ريكورسيون_بروتيكتيون": "biplist.PlistWriter.endRecursionProtection",
    "بيبليست_بليست_وريتير_وراب_روت": "biplist.PlistWriter.wrapRoot",
    "بيبليست_بليست_وريتير_ينكريمينت_بيت_عدد": "biplist.PlistWriter.incrementByteCount",
    "بيبليست_بيانات": "biplist.Data",
    "بيبليست_عشري_غلاف": "biplist.FloatWrapper",
    "بيبليست_منطقي_غلاف": "biplist.BoolWrapper",
    "بيبليست_نص_غلاف": "biplist.StringWrapper",
    "بيبليست_نوت_بيناري_بليست_استثناء": "biplist.NotBinaryPlistException",
    "بيبليست_هاشابل_غلاف": "biplist.HashableWrapper",
    "بيبليست_هل_تدفق_بيناري_بليست": "biplist.is_stream_binary_plist",
    "بيبليست_وراب_بيانات_وبجيكت": "biplist.wrapDataObject",
    "بيبليست_ويد": "biplist.Uid",
    "بيبليست_ينفاليد_بليست_استثناء": "biplist.InvalidPlistException",
}

BIPLIST_CONSTS = {
}

IMPORT_MODULES = ['biplist']
IMPORT_CHECK = r"(?<![\w.])(?:biplist)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BIPLIST_HELP = [
    "# biplist - مكتبة biplist للغة APL",
]

_BIPLIST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _biplist_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BIPLIST_CONSTS:
        return BIPLIST_CONSTS[word]
    if word in BIPLIST_FUNCS:
        return BIPLIST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BIPLIST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BIPLIST_TOKEN.sub(_biplist_replace, text)
