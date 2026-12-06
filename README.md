# مكتبة ulid_py للغة APL

مكتبة ulid للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ulid`.

## التثبيت

```
عمار مكتبة تحميل ulid_py
```

أو من داخل مشروعك:

```apl
استورد ulid
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ulid`، فلازم تكون متسطبة:

```
pip install ulid-py
```

## الكلمات اللي بتضيفها

**43 عنصراً عربياً** (الدوال: 26، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وليد_ULID` | `ulid.ULID` | دالة |
| `وليد_ULID_إلى_ويد` | `ulid.ULID.to_uuid` | دالة |
| `وليد_ULID_إلى_ويد_4` | `ulid.ULID.to_uuid4` | دالة |
| `وليد_ULID_بارس` | `ulid.ULID.parse` | دالة |
| `وليد_ULID_تاريخ_ووقت` | `ulid.ULID.datetime` | دالة |
| `وليد_ULID_تيميستامب` | `ulid.ULID.timestamp` | دالة |
| `وليد_ULID_فروم_بايتات` | `ulid.ULID.from_bytes` | دالة |
| `وليد_ULID_فروم_تاريخ_ووقت` | `ulid.ULID.from_datetime` | دالة |
| `وليد_ULID_فروم_تيميستامب` | `ulid.ULID.from_timestamp` | دالة |
| `وليد_ULID_فروم_صحيح` | `ulid.ULID.from_int` | دالة |
| `وليد_ULID_فروم_نص` | `ulid.ULID.from_str` | دالة |
| `وليد_ULID_فروم_هيكس` | `ulid.ULID.from_hex` | دالة |
| `وليد_ULID_فروم_ويد` | `ulid.ULID.from_uuid` | دالة |
| `وليد_ULID_ميليسيكوندس` | `ulid.ULID.milliseconds` | دالة |
| `وليد_ULID_هيكس` | `ulid.ULID.hex` | دالة |
| `وليد_أساس_32_ديكود` | `ulid.base32.decode` | دالة |
| `وليد_أساس_32_ديكود_تيميستامب` | `ulid.base32.decode_timestamp` | دالة |
| `وليد_أساس_32_ديكود_راندومنيس` | `ulid.base32.decode_randomness` | دالة |
| `وليد_أساس_32_ينكود` | `ulid.base32.encode` | دالة |
| `وليد_أساس_32_ينكود_تيميستامب` | `ulid.base32.encode_timestamp` | دالة |
| `وليد_أساس_32_ينكود_راندومنيس` | `ulid.base32.encode_randomness` | دالة |
| `وليد_فاليدات_نوع` | `ulid.validate_type` | دالة |
| `وليد_قيمة_بروفيدير` | `ulid.ValueProvider` | دالة |
| `وليد_قيمة_بروفيدير_تيميستامب` | `ulid.ValueProvider.timestamp` | دالة |
| `وليد_قيمة_بروفيدير_راندومنيس` | `ulid.ValueProvider.randomness` | دالة |
| `وليد_قيمة_بروفيدير_ينكريمينت_بايتات` | `ulid.ValueProvider.increment_bytes` | دالة |
| `وليد_TYPE_تشيكينج` | `ulid.TYPE_CHECKING` | ثابت |
| `وليد_أساس_32_ينكود_2` | `ulid.base32.ENCODE` | ثابت |
| `وليد_كونستانتس_BYTES_LEN` | `ulid.constants.BYTES_LEN` | ثابت |
| `وليد_كونستانتس_HEX_REPR_LEN` | `ulid.constants.HEX_REPR_LEN` | ثابت |
| `وليد_كونستانتس_INT_REPR_LEN` | `ulid.constants.INT_REPR_LEN` | ثابت |
| `وليد_كونستانتس_MAX_تيميستامب` | `ulid.constants.MAX_TIMESTAMP` | ثابت |
| `وليد_كونستانتس_MAX_راندومنيس` | `ulid.constants.MAX_RANDOMNESS` | ثابت |
| `وليد_كونستانتس_MIN_تيميستامب` | `ulid.constants.MIN_TIMESTAMP` | ثابت |
| `وليد_كونستانتس_MIN_راندومنيس` | `ulid.constants.MIN_RANDOMNESS` | ثابت |
| `وليد_كونستانتس_REPR_LEN` | `ulid.constants.REPR_LEN` | ثابت |
| `وليد_كونستانتس_UUID_REPR_LEN` | `ulid.constants.UUID_REPR_LEN` | ثابت |
| `وليد_كونستانتس_تيميستامب_LEN` | `ulid.constants.TIMESTAMP_LEN` | ثابت |
| `وليد_كونستانتس_تيميستامب_REPR_LEN` | `ulid.constants.TIMESTAMP_REPR_LEN` | ثابت |
| `وليد_كونستانتس_راندومنيس_LEN` | `ulid.constants.RANDOMNESS_LEN` | ثابت |
| `وليد_كونستانتس_راندومنيس_REPR_LEN` | `ulid.constants.RANDOMNESS_REPR_LEN` | ثابت |
| `وليد_كونستانتس_ميليسيكس_IN_SECS` | `ulid.constants.MILLISECS_IN_SECS` | ثابت |
| `وليد_كونستانتس_نانوسيكس_IN_ميليسيكس` | `ulid.constants.NANOSECS_IN_MILLISECS` | ثابت |
