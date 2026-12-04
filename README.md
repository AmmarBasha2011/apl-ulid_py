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

**66 عنصراً عربياً** (الدوال: 50، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وليد_أساس_32_ديكود` | `ulid.base32.decode` | دالة |
| `وليد_أساس_32_ديكود_تيميستامب` | `ulid.base32.decode_timestamp` | دالة |
| `وليد_أساس_32_ديكود_راندومنيس` | `ulid.base32.decode_randomness` | دالة |
| `وليد_أساس_32_ديكود_وليد` | `ulid.base32.decode_ulid` | دالة |
| `وليد_أساس_32_نص_إلى_بايتات` | `ulid.base32.str_to_bytes` | دالة |
| `وليد_أساس_32_ينكود` | `ulid.base32.encode` | دالة |
| `وليد_أساس_32_ينكود_تيميستامب` | `ulid.base32.encode_timestamp` | دالة |
| `وليد_أساس_32_ينكود_راندومنيس` | `ulid.base32.encode_randomness` | دالة |
| `وليد_أساس_32_ينكود_وليد` | `ulid.base32.encode_ulid` | دالة |
| `وليد_ابي_ابي_ابي` | `ulid.api.api.Api` | دالة |
| `وليد_ابي_ابي_ابي_إنشاء` | `ulid.api.api.Api.create` | دالة |
| `وليد_ابي_ابي_ابي_بارس` | `ulid.api.api.Api.parse` | دالة |
| `وليد_ابي_ابي_ابي_جديد` | `ulid.api.api.Api.new` | دالة |
| `وليد_ابي_ابي_ابي_فروم_بايتات` | `ulid.api.api.Api.from_bytes` | دالة |
| `وليد_ابي_ابي_ابي_فروم_تيميستامب` | `ulid.api.api.Api.from_timestamp` | دالة |
| `وليد_ابي_ابي_ابي_فروم_راندومنيس` | `ulid.api.api.Api.from_randomness` | دالة |
| `وليد_ابي_ابي_ابي_فروم_صحيح` | `ulid.api.api.Api.from_int` | دالة |
| `وليد_ابي_ابي_ابي_فروم_نص` | `ulid.api.api.Api.from_str` | دالة |
| `وليد_ابي_ابي_ابي_فروم_ويد` | `ulid.api.api.Api.from_uuid` | دالة |
| `وليد_بروفيديرس_أساس_بروفيدير` | `ulid.providers.base.Provider` | دالة |
| `وليد_بروفيديرس_أساس_بروفيدير_تيميستامب` | `ulid.providers.base.Provider.timestamp` | دالة |
| `وليد_بروفيديرس_أساس_بروفيدير_جديد` | `ulid.providers.base.Provider.new` | دالة |
| `وليد_بروفيديرس_أساس_بروفيدير_راندومنيس` | `ulid.providers.base.Provider.randomness` | دالة |
| `وليد_بروفيديرس_افتراضي_بروفيدير` | `ulid.providers.default.Provider` | دالة |
| `وليد_بروفيديرس_افتراضي_بروفيدير_تيميستامب` | `ulid.providers.default.Provider.timestamp` | دالة |
| `وليد_بروفيديرس_افتراضي_بروفيدير_راندومنيس` | `ulid.providers.default.Provider.randomness` | دالة |
| `وليد_بروفيديرس_مونوتونيك_بروفيدير` | `ulid.providers.monotonic.Provider` | دالة |
| `وليد_بروفيديرس_مونوتونيك_بروفيدير_تيميستامب` | `ulid.providers.monotonic.Provider.timestamp` | دالة |
| `وليد_بروفيديرس_مونوتونيك_بروفيدير_راندومنيس` | `ulid.providers.monotonic.Provider.randomness` | دالة |
| `وليد_بروفيديرس_ميكروسيكوند_بروفيدير` | `ulid.providers.microsecond.Provider` | دالة |
| `وليد_بروفيديرس_ميكروسيكوند_بروفيدير_تيميستامب` | `ulid.providers.microsecond.Provider.timestamp` | دالة |
| `وليد_بروفيديرس_ميكروسيكوند_بروفيدير_جديد` | `ulid.providers.microsecond.Provider.new` | دالة |
| `وليد_بروفيديرس_ميكروسيكوند_بروفيدير_راندومنيس` | `ulid.providers.microsecond.Provider.randomness` | دالة |
| `وليد_بروفيديرس_وقت_أساس_بروفيدير` | `ulid.providers.time.base.Provider` | دالة |
| `وليد_بروفيديرس_وقت_أساس_بروفيدير_ميكروسيكوندس` | `ulid.providers.time.base.Provider.microseconds` | دالة |
| `وليد_بروفيديرس_وقت_أساس_بروفيدير_ميليسيكوندس` | `ulid.providers.time.base.Provider.milliseconds` | دالة |
| `وليد_بروفيديرس_وقت_افتراضي_بروفيدير` | `ulid.providers.time.default.Provider` | دالة |
| `وليد_بروفيديرس_وقت_افتراضي_بروفيدير_ميكروسيكوندس` | `ulid.providers.time.default.Provider.microseconds` | دالة |
| `وليد_بروفيديرس_وقت_افتراضي_بروفيدير_ميليسيكوندس` | `ulid.providers.time.default.Provider.milliseconds` | دالة |
| `وليد_بروفيديرس_وقت_نانوسيكوند_بروفيدير` | `ulid.providers.time.nanosecond.Provider` | دالة |
| `وليد_بروفيديرس_وقت_نانوسيكوند_بروفيدير_ميكروسيكوندس` | `ulid.providers.time.nanosecond.Provider.microseconds` | دالة |
| `وليد_بروفيديرس_وقت_نانوسيكوند_بروفيدير_ميليسيكوندس` | `ulid.providers.time.nanosecond.Provider.milliseconds` | دالة |
| `وليد_كوديك_ديكود_تيميستامب` | `ulid.codec.decode_timestamp` | دالة |
| `وليد_كوديك_ديكود_راندومنيس` | `ulid.codec.decode_randomness` | دالة |
| `وليد_وليد_ULID` | `ulid.ulid.ULID` | دالة |
| `وليد_وليد_ULID_تيميستامب` | `ulid.ulid.ULID.timestamp` | دالة |
| `وليد_وليد_ULID_راندومنيس` | `ulid.ulid.ULID.randomness` | دالة |
| `وليد_وليد_تيميستامب` | `ulid.ulid.Timestamp` | دالة |
| `وليد_وليد_راندومنيس` | `ulid.ulid.Randomness` | دالة |
| `وليد_وليد_ميموري_عرض` | `ulid.ulid.MemoryView` | دالة |
| `وليد_أساس_32_ينكودينج` | `ulid.base32.ENCODING` | ثابت |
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
