"""مولّد تلقائياً — مكتبة ulid_py لـ APL.

مكتبة ulid للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ulid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ULID_PY_FUNCS = {
    "وليد_أساس_32_ديكود": "ulid.base32.decode",
    "وليد_أساس_32_ديكود_تيميستامب": "ulid.base32.decode_timestamp",
    "وليد_أساس_32_ديكود_راندومنيس": "ulid.base32.decode_randomness",
    "وليد_أساس_32_ديكود_وليد": "ulid.base32.decode_ulid",
    "وليد_أساس_32_نص_إلى_بايتات": "ulid.base32.str_to_bytes",
    "وليد_أساس_32_ينكود": "ulid.base32.encode",
    "وليد_أساس_32_ينكود_تيميستامب": "ulid.base32.encode_timestamp",
    "وليد_أساس_32_ينكود_راندومنيس": "ulid.base32.encode_randomness",
    "وليد_أساس_32_ينكود_وليد": "ulid.base32.encode_ulid",
    "وليد_ابي_ابي_ابي": "ulid.api.api.Api",
    "وليد_ابي_ابي_ابي_إنشاء": "ulid.api.api.Api.create",
    "وليد_ابي_ابي_ابي_بارس": "ulid.api.api.Api.parse",
    "وليد_ابي_ابي_ابي_جديد": "ulid.api.api.Api.new",
    "وليد_ابي_ابي_ابي_فروم_بايتات": "ulid.api.api.Api.from_bytes",
    "وليد_ابي_ابي_ابي_فروم_تيميستامب": "ulid.api.api.Api.from_timestamp",
    "وليد_ابي_ابي_ابي_فروم_راندومنيس": "ulid.api.api.Api.from_randomness",
    "وليد_ابي_ابي_ابي_فروم_صحيح": "ulid.api.api.Api.from_int",
    "وليد_ابي_ابي_ابي_فروم_نص": "ulid.api.api.Api.from_str",
    "وليد_ابي_ابي_ابي_فروم_ويد": "ulid.api.api.Api.from_uuid",
    "وليد_بروفيديرس_أساس_بروفيدير": "ulid.providers.base.Provider",
    "وليد_بروفيديرس_أساس_بروفيدير_تيميستامب": "ulid.providers.base.Provider.timestamp",
    "وليد_بروفيديرس_أساس_بروفيدير_جديد": "ulid.providers.base.Provider.new",
    "وليد_بروفيديرس_أساس_بروفيدير_راندومنيس": "ulid.providers.base.Provider.randomness",
    "وليد_بروفيديرس_افتراضي_بروفيدير": "ulid.providers.default.Provider",
    "وليد_بروفيديرس_افتراضي_بروفيدير_تيميستامب": "ulid.providers.default.Provider.timestamp",
    "وليد_بروفيديرس_افتراضي_بروفيدير_راندومنيس": "ulid.providers.default.Provider.randomness",
    "وليد_بروفيديرس_مونوتونيك_بروفيدير": "ulid.providers.monotonic.Provider",
    "وليد_بروفيديرس_مونوتونيك_بروفيدير_تيميستامب": "ulid.providers.monotonic.Provider.timestamp",
    "وليد_بروفيديرس_مونوتونيك_بروفيدير_راندومنيس": "ulid.providers.monotonic.Provider.randomness",
    "وليد_بروفيديرس_ميكروسيكوند_بروفيدير": "ulid.providers.microsecond.Provider",
    "وليد_بروفيديرس_ميكروسيكوند_بروفيدير_تيميستامب": "ulid.providers.microsecond.Provider.timestamp",
    "وليد_بروفيديرس_ميكروسيكوند_بروفيدير_جديد": "ulid.providers.microsecond.Provider.new",
    "وليد_بروفيديرس_ميكروسيكوند_بروفيدير_راندومنيس": "ulid.providers.microsecond.Provider.randomness",
    "وليد_بروفيديرس_وقت_أساس_بروفيدير": "ulid.providers.time.base.Provider",
    "وليد_بروفيديرس_وقت_أساس_بروفيدير_ميكروسيكوندس": "ulid.providers.time.base.Provider.microseconds",
    "وليد_بروفيديرس_وقت_أساس_بروفيدير_ميليسيكوندس": "ulid.providers.time.base.Provider.milliseconds",
    "وليد_بروفيديرس_وقت_افتراضي_بروفيدير": "ulid.providers.time.default.Provider",
    "وليد_بروفيديرس_وقت_افتراضي_بروفيدير_ميكروسيكوندس": "ulid.providers.time.default.Provider.microseconds",
    "وليد_بروفيديرس_وقت_افتراضي_بروفيدير_ميليسيكوندس": "ulid.providers.time.default.Provider.milliseconds",
    "وليد_بروفيديرس_وقت_نانوسيكوند_بروفيدير": "ulid.providers.time.nanosecond.Provider",
    "وليد_بروفيديرس_وقت_نانوسيكوند_بروفيدير_ميكروسيكوندس": "ulid.providers.time.nanosecond.Provider.microseconds",
    "وليد_بروفيديرس_وقت_نانوسيكوند_بروفيدير_ميليسيكوندس": "ulid.providers.time.nanosecond.Provider.milliseconds",
    "وليد_كوديك_ديكود_تيميستامب": "ulid.codec.decode_timestamp",
    "وليد_كوديك_ديكود_راندومنيس": "ulid.codec.decode_randomness",
    "وليد_وليد_ULID": "ulid.ulid.ULID",
    "وليد_وليد_ULID_تيميستامب": "ulid.ulid.ULID.timestamp",
    "وليد_وليد_ULID_راندومنيس": "ulid.ulid.ULID.randomness",
    "وليد_وليد_تيميستامب": "ulid.ulid.Timestamp",
    "وليد_وليد_راندومنيس": "ulid.ulid.Randomness",
    "وليد_وليد_ميموري_عرض": "ulid.ulid.MemoryView",
}

ULID_PY_CONSTS = {
    "وليد_أساس_32_ينكودينج": "ulid.base32.ENCODING",
    "وليد_كونستانتس_BYTES_LEN": "ulid.constants.BYTES_LEN",
    "وليد_كونستانتس_HEX_REPR_LEN": "ulid.constants.HEX_REPR_LEN",
    "وليد_كونستانتس_INT_REPR_LEN": "ulid.constants.INT_REPR_LEN",
    "وليد_كونستانتس_MAX_تيميستامب": "ulid.constants.MAX_TIMESTAMP",
    "وليد_كونستانتس_MAX_راندومنيس": "ulid.constants.MAX_RANDOMNESS",
    "وليد_كونستانتس_MIN_تيميستامب": "ulid.constants.MIN_TIMESTAMP",
    "وليد_كونستانتس_MIN_راندومنيس": "ulid.constants.MIN_RANDOMNESS",
    "وليد_كونستانتس_REPR_LEN": "ulid.constants.REPR_LEN",
    "وليد_كونستانتس_UUID_REPR_LEN": "ulid.constants.UUID_REPR_LEN",
    "وليد_كونستانتس_تيميستامب_LEN": "ulid.constants.TIMESTAMP_LEN",
    "وليد_كونستانتس_تيميستامب_REPR_LEN": "ulid.constants.TIMESTAMP_REPR_LEN",
    "وليد_كونستانتس_راندومنيس_LEN": "ulid.constants.RANDOMNESS_LEN",
    "وليد_كونستانتس_راندومنيس_REPR_LEN": "ulid.constants.RANDOMNESS_REPR_LEN",
    "وليد_كونستانتس_ميليسيكس_IN_SECS": "ulid.constants.MILLISECS_IN_SECS",
    "وليد_كونستانتس_نانوسيكس_IN_ميليسيكس": "ulid.constants.NANOSECS_IN_MILLISECS",
}

IMPORT_MODULES = ['ulid', 'ulid.api.api', 'ulid.base32', 'ulid.codec', 'ulid.constants', 'ulid.providers.base', 'ulid.providers.default', 'ulid.providers.microsecond', 'ulid.providers.monotonic', 'ulid.providers.time.base', 'ulid.providers.time.default', 'ulid.providers.time.nanosecond', 'ulid.ulid']
IMPORT_CHECK = r"(?<![\w.])(?:ulid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ULID_PY_HELP = [
    "# ulid_py - مكتبة ulid للغة APL",
]

_ULID_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ulid_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ULID_PY_CONSTS:
        return ULID_PY_CONSTS[word]
    if word in ULID_PY_FUNCS:
        return ULID_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ULID_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ULID_PY_TOKEN.sub(_ulid_py_replace, text)
