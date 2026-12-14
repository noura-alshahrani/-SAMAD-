# دليل بناء داشبورد سَمَاد في Power BI

## 1) البيانات
استخدمي الملف: `SAMAD_PowerBI_Data.xlsx` (أو CSV)  
الورقة: `surplus` — 200 صف محاكاة.

## 2) الاستيراد
Power BI Desktop → Get Data → Excel → اختاري الملف → Load.

## 3) المقاييس (DAX) — الصقيها في New Measure
```dax
Total Reports = COUNTROWS(surplus)
Total Quantity = SUM(surplus[quantity_kg])
Avg Match Minutes = AVERAGE(surplus[match_minutes])
Total CO2 = SUM(surplus[co2_saved_kg])
Charity % = DIVIDE(CALCULATE(COUNTROWS(surplus), surplus[route] = "إطعام خيري مبرد"), [Total Reports])
Compost % = 1 - [Charity %]
```

## 4) العناصر المقترحة
- 4 بطاقات KPI: Total Reports, Total Quantity, Avg Match Minutes, Total CO2
- مخطط دائري: route
- مخطط عمودي: district × quantity_kg
- مخطط شريطي: risk_level
- جدول: آخر البلاغات (report_id, district, route, match_minutes)
- فلتر: date, district, route

## 5) التنسيق
- لون أساسي: `#1D3723`
- لون ذهبي: `#D4A359`
- خلفية: `#F4F1EA`
- عنوان اللوحة: سَمَاد | لوحة متابعة الأثر (محاكاة)

## 6) تنبيه إلزامي
أضيفي مربع نص في أعلى اللوحة:  
«جميع الأرقام محاكاة لأغراض العرض وليست بيانات تشغيلية حقيقية.»
