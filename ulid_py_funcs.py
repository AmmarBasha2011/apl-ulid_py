"""مولّد تلقائياً — مكتبة ulid_py لـ APL.

مكتبة ulid_py — مكتبة ulid للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ulid، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ULID_PY_FUNCS = {
    "وليد_ULID": "ulid.ULID",
    "وليد_ULID_إلى_ويد": "ulid.ULID.to_uuid",
    "وليد_ULID_إلى_ويد_4": "ulid.ULID.to_uuid4",
    "وليد_ULID_بارس": "ulid.ULID.parse",
    "وليد_ULID_تاريخ_ووقت": "ulid.ULID.datetime",
    "وليد_ULID_تيميستامب": "ulid.ULID.timestamp",
    "وليد_ULID_فروم_بايتات": "ulid.ULID.from_bytes",
    "وليد_ULID_فروم_تاريخ_ووقت": "ulid.ULID.from_datetime",
    "وليد_ULID_فروم_تيميستامب": "ulid.ULID.from_timestamp",
    "وليد_ULID_فروم_صحيح": "ulid.ULID.from_int",
    "وليد_ULID_فروم_نص": "ulid.ULID.from_str",
    "وليد_ULID_فروم_هيكس": "ulid.ULID.from_hex",
    "وليد_ULID_فروم_ويد": "ulid.ULID.from_uuid",
    "وليد_ULID_ميليسيكوندس": "ulid.ULID.milliseconds",
    "وليد_ULID_هيكس": "ulid.ULID.hex",
    "وليد_أساس_32_ديكود": "ulid.base32.decode",
    "وليد_أساس_32_ديكود_تيميستامب": "ulid.base32.decode_timestamp",
    "وليد_أساس_32_ديكود_راندومنيس": "ulid.base32.decode_randomness",
    "وليد_أساس_32_ينكود": "ulid.base32.encode",
    "وليد_أساس_32_ينكود_تيميستامب": "ulid.base32.encode_timestamp",
    "وليد_أساس_32_ينكود_راندومنيس": "ulid.base32.encode_randomness",
    "وليد_فاليدات_نوع": "ulid.validate_type",
    "وليد_قيمة_بروفيدير": "ulid.ValueProvider",
    "وليد_قيمة_بروفيدير_تيميستامب": "ulid.ValueProvider.timestamp",
    "وليد_قيمة_بروفيدير_راندومنيس": "ulid.ValueProvider.randomness",
    "وليد_قيمة_بروفيدير_ينكريمينت_بايتات": "ulid.ValueProvider.increment_bytes",
}

ULID_PY_CONSTS = {
    "وليد_TYPE_تشيكينج": "ulid.TYPE_CHECKING",
    "وليد_أساس_32_ينكود_2": "ulid.base32.ENCODE",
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

IMPORT_MODULES = ['ulid', 'ulid.base32', 'ulid.constants']
IMPORT_CHECK = r"(?<![\w.])(?:ulid)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ULID_PY_HELP = [
    "# ulid_py - مكتبة ulid_py — مكتبة ulid للغة APL للغة APL",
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
