import streamlit as st
import pandas as pd

# اسم و تیتر پروژ]
st.title(" مدیریت انرژی خورشیدی و بادی")
st.write("این برنامه تولید برق و سود مالی نیروگاه ما رو نشون می‌ده.")

# فایلایی که قبلا ساختیم رو بخونه
try:
    data_tolid = pd.read_csv("energy_production.csv")
    data_mali = pd.read_csv("financial_analysis.csv")

    # نمایش خلاصه داده‌ها
    st.header("خلاصه وضعیت نیروگاه")
    col1, col2 = st.columns(2)
    
    total_bargh = data_tolid['solar_power_w'].sum() + data_tolid['wind_power_w'].sum()
    
    col1.metric("کل برق تولیدی (وات)", int(total_bargh))
    col2.metric("بیشترین سود (درصد)", f"{data_mali['percent_roi'].max():.1f}%")

    st.divider() 

    # بخش نمودارها 
    st.subheader("نمودار تولید برق در طول سال")
    # تبدیل ستون های تولید به نمودار
    st.line_chart(data_tolid[['solar_power_w', 'wind_power_w']])

    st.subheader("مقایسه سناریوهای مالی")
    # نمودار مقایسه درصد سود هر سناریو
    st.bar_chart(data=data_mali, x='name_scenario', y='percent_roi')

    # جدول داده‌ها 
    if st.checkbox("نمایش جدول محاسبات مالی"):
        st.table(data_mali)

except:
    st.error("not found! build the project first to see the results.")

# پایان برنامه
st.write("---")
st.caption("طراحی شده توسط: کیارش خسروی - بهمن ۱۴۰۴")