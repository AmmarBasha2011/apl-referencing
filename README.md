Last updated: 2026-12-12

# مكتبة referencing للغة APL

مكتبة referencing للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `referencing`.

## التثبيت

```
عمار مكتبة تحميل referencing
```

أو من داخل مشروعك:

```apl
استورد referencing
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `referencing`، فلازم تكون متسطبة:

```
pip install referencing
```

## الكلمات اللي بتضيفها

**20 عنصراً عربياً** (الدوال: 17، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريفيرينسينج_تيبينج_انتشور` | `referencing.typing.Anchor` | دالة |
| `ريفيرينسينج_تيبينج_انتشور_ريسولف` | `referencing.typing.Anchor.resolve` | دالة |
| `ريفيرينسينج_تيبينج_ريتريف` | `referencing.typing.Retrieve` | دالة |
| `ريفيرينسينج_جسونستشيما_ديناميك_انتشور` | `referencing.jsonschema.DynamicAnchor` | دالة |
| `ريفيرينسينج_جسونستشيما_ديناميك_انتشور_ريسولف` | `referencing.jsonschema.DynamicAnchor.resolve` | دالة |
| `ريفيرينسينج_جسونستشيما_سبيسيفيكاتيون_ويث` | `referencing.jsonschema.specification_with` | دالة |
| `ريفيرينسينج_جسونستشيما_لوكوب_ريكورسيف_ريف` | `referencing.jsonschema.lookup_recursive_ref` | دالة |
| `ريفيرينسينج_جسونستشيما_ونكنون_دياليكت` | `referencing.jsonschema.UnknownDialect` | دالة |
| `ريفيرينسينج_ريتريفال_إلى_مخزّن_ريساورك` | `referencing.retrieval.to_cached_resource` | دالة |
| `ريفيرينسينج_يكسيبتيونس_بوينتير_إلى_نوهير` | `referencing.exceptions.PointerToNowhere` | دالة |
| `ريفيرينسينج_يكسيبتيونس_كانوت_ديتيرمين_سبيسيفيكاتيون` | `referencing.exceptions.CannotDetermineSpecification` | دالة |
| `ريفيرينسينج_يكسيبتيونس_نو_سوتش_انتشور` | `referencing.exceptions.NoSuchAnchor` | دالة |
| `ريفيرينسينج_يكسيبتيونس_نو_سوتش_ريساورك` | `referencing.exceptions.NoSuchResource` | دالة |
| `ريفيرينسينج_يكسيبتيونس_نو_ينتيرنال_ID` | `referencing.exceptions.NoInternalID` | دالة |
| `ريفيرينسينج_يكسيبتيونس_ونريتريفابل` | `referencing.exceptions.Unretrievable` | دالة |
| `ريفيرينسينج_يكسيبتيونس_ونريسولفابل` | `referencing.exceptions.Unresolvable` | دالة |
| `ريفيرينسينج_يكسيبتيونس_ينفاليد_انتشور` | `referencing.exceptions.InvalidAnchor` | دالة |
| `ريفيرينسينج_تيبينج_TYPE_تشيكينج` | `referencing.typing.TYPE_CHECKING` | ثابت |
| `ريفيرينسينج_ريتريفال_TYPE_تشيكينج` | `referencing.retrieval.TYPE_CHECKING` | ثابت |
| `ريفيرينسينج_يكسيبتيونس_TYPE_تشيكينج` | `referencing.exceptions.TYPE_CHECKING` | ثابت |
