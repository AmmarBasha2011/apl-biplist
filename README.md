Last updated: 2026-12-07

# مكتبة biplist للغة APL

مكتبة biplist للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `biplist`.

## التثبيت

```
عمار مكتبة تحميل biplist
```

أو من داخل مشروعك:

```apl
استورد biplist
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `biplist`، فلازم تكون متسطبة:

```
pip install biplist
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 52، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيبليست_اقرأ_بليست` | `biplist.readPlist` | دالة |
| `بيبليست_اقرأ_بليست_فروم_نص` | `biplist.readPlistFromString` | دالة |
| `بيبليست_اكتب_بليست` | `biplist.writePlist` | دالة |
| `بيبليست_اكتب_بليست_إلى_نص` | `biplist.writePlistToString` | دالة |
| `بيبليست_بليست_بيت_كاونتس` | `biplist.PlistByteCounts` | دالة |
| `بيبليست_بليست_تريلير` | `biplist.PlistTrailer` | دالة |
| `بيبليست_بليست_ريدير` | `biplist.PlistReader` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_اري` | `biplist.PlistReader.readArray` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_اسي_نص` | `biplist.PlistReader.readAsciiString` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_بيانات` | `biplist.PlistReader.readData` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_تاريخ` | `biplist.PlistReader.readDate` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_روت` | `biplist.PlistReader.readRoot` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_ريفس` | `biplist.PlistReader.readRefs` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_ريل` | `biplist.PlistReader.readReal` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_قاموس` | `biplist.PlistReader.readDict` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_كونتينتس` | `biplist.PlistReader.readContents` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_وبجيكت` | `biplist.PlistReader.readObject` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_ونيكود` | `biplist.PlistReader.readUnicode` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_ويد` | `biplist.PlistReader.readUid` | دالة |
| `بيبليست_بليست_ريدير_اقرأ_ينتيجير` | `biplist.PlistReader.readInteger` | دالة |
| `بيبليست_بليست_ريدير_بارس` | `biplist.PlistReader.parse` | دالة |
| `بيبليست_بليست_ريدير_بداية_وفسيت_بروتيكتيون` | `biplist.PlistReader.beginOffsetProtection` | دالة |
| `بيبليست_بليست_ريدير_جلب_سيزيد_ينتيجير` | `biplist.PlistReader.getSizedInteger` | دالة |
| `بيبليست_بليست_ريدير_ريسيت` | `biplist.PlistReader.reset` | دالة |
| `بيبليست_بليست_ريدير_ضبط_كورينت_وفسيت_إلى_وبجيكت_رقم` | `biplist.PlistReader.setCurrentOffsetToObjectNumber` | دالة |
| `بيبليست_بليست_ريدير_نهاية_وفسيت_بروتيكتيون` | `biplist.PlistReader.endOffsetProtection` | دالة |
| `بيبليست_بليست_وريتير` | `biplist.PlistWriter` | دالة |
| `بيبليست_بليست_وريتير_اكتب_روت` | `biplist.PlistWriter.writeRoot` | دالة |
| `بيبليست_بليست_وريتير_اكتب_وبجيكت` | `biplist.PlistWriter.writeObject` | دالة |
| `بيبليست_بليست_وريتير_اكتب_وبجيكت_ريفيرينك` | `biplist.PlistWriter.writeObjectReference` | دالة |
| `بيبليست_بليست_وريتير_اكتب_وفسيت_تابل` | `biplist.PlistWriter.writeOffsetTable` | دالة |
| `بيبليست_بليست_وريتير_بداية_ريكورسيون_بروتيكتيون` | `biplist.PlistWriter.beginRecursionProtection` | دالة |
| `بيبليست_بليست_وريتير_بوسيتيون_من_وبجيكت_ريفيرينك` | `biplist.PlistWriter.positionOfObjectReference` | دالة |
| `بيبليست_بليست_وريتير_بيناري_ريل` | `biplist.PlistWriter.binaryReal` | دالة |
| `بيبليست_بليست_وريتير_بيناري_صحيح` | `biplist.PlistWriter.binaryInt` | دالة |
| `بيبليست_بليست_وريتير_ريسيت` | `biplist.PlistWriter.reset` | دالة |
| `بيبليست_بليست_وريتير_ريل_حجم` | `biplist.PlistWriter.realSize` | دالة |
| `بيبليست_بليست_وريتير_صحيح_حجم` | `biplist.PlistWriter.intSize` | دالة |
| `بيبليست_بليست_وريتير_كومبوت_وفسيتس` | `biplist.PlistWriter.computeOffsets` | دالة |
| `بيبليست_بليست_وريتير_نهاية_ريكورسيون_بروتيكتيون` | `biplist.PlistWriter.endRecursionProtection` | دالة |
| `بيبليست_بليست_وريتير_وراب_روت` | `biplist.PlistWriter.wrapRoot` | دالة |
| `بيبليست_بليست_وريتير_ينكريمينت_بيت_عدد` | `biplist.PlistWriter.incrementByteCount` | دالة |
| `بيبليست_بيانات` | `biplist.Data` | دالة |
| `بيبليست_عشري_غلاف` | `biplist.FloatWrapper` | دالة |
| `بيبليست_منطقي_غلاف` | `biplist.BoolWrapper` | دالة |
| `بيبليست_نص_غلاف` | `biplist.StringWrapper` | دالة |
| `بيبليست_نوت_بيناري_بليست_استثناء` | `biplist.NotBinaryPlistException` | دالة |
| `بيبليست_هاشابل_غلاف` | `biplist.HashableWrapper` | دالة |
| `بيبليست_هل_تدفق_بيناري_بليست` | `biplist.is_stream_binary_plist` | دالة |
| `بيبليست_وراب_بيانات_وبجيكت` | `biplist.wrapDataObject` | دالة |
| `بيبليست_ويد` | `biplist.Uid` | دالة |
| `بيبليست_ينفاليد_بليست_استثناء` | `biplist.InvalidPlistException` | دالة |
