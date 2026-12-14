# تنبيه: بيانات محاكاة للعرض فقط — ليست بيانات حقيقية

"""
سَمَاد | SAMAD — تحليل بيانات المحاكاة
تنبيه: البيانات محاكاة لأغراض العرض وليست بيانات تشغيلية حقيقية.
"""
import pandas as pd

# قراءة البيانات (عدّلي المسار إذا لزم)
df = pd.read_excel("SAMAD_Simulation_Data.xlsx", sheet_name="بيانات_المحاكاة", skiprows=3)

print("=" * 50)
print("سَمَاد — ملخص تحليل المحاكاة")
print("=" * 50)
print(f"عدد البلاغات: {len(df)}")
print(f"إجمالي الكمية (كجم): {df['الكمية_كجم'].sum():,.0f}")
print(f"متوسط وقت المطابقة: {df['وقت_المطابقة_دقيقة'].mean():.1f} دقيقة")
print(f"إجمالي CO2 محفوظ: {df['CO2_محفوظ_كجم'].sum():,.1f} كجم")
print()
print("توزيع المسارات:")
print(df["المسار"].value_counts(normalize=True).mul(100).round(1).astype(str) + "%")
print()
print("أعلى الأحياء من حيث الكمية:")
print(df.groupby("الحي")["الكمية_كجم"].sum().sort_values(ascending=False).head(5))
