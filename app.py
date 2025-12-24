import streamlit as st 
import pandas as pd 
import matplotlib.pyplot as plt 
# تنظیمات اولیه صفحه 
st.set_page_config(page_title="مدیریت مالی من", layout="wide") 
st.title("💰 داشبورد مدیریت مالی شخصی") 
st.subheader("ابزاری کاربردی برای کنترل هزینه‌های ماهانه") 
# بخش اول: دریافت ورودی‌ها در سایدبار (منوی کناری) 
with st.sidebar: 
    st.header("ورود اطلاعات") 
    income = st.number_input("درآمد ماهانه شما (تومان):", 
                             min_value=0, value=20000000) 
    st.divider() 
    st.write("ثبت هزینه‌های جدید:") 
    rent = st.number_input("اجاره و قبوض:", min_value=0, value=8000000) 
    food = st.number_input("خوراک و سوپرمارکت:", min_value=0, value=5000000) 
    transport = st.number_input("حمل و نقل:", min_value=0, value=2000000) 
    others = st.number_input("سایر هزینه‌ها:", min_value=0, value=1000000) 
    # محاسبات ساده 
    total_expenses = rent + food + transport + others 
    remaining = income - total_expenses 
    # نمایش کارت‌های گزارش در بدنه اصلی 
    col1, col2, col3 = st.columns(3) 
    col1.metric("کل درآمد", f"{income:,} تومان") 
    col2.metric("کل هزینه‌ها", f"{total_expenses:,} تومان", 
                delta=f"{-total_expenses:,}", delta_color="inverse") 
    col3.metric("باقیمانده", f"{remaining:,} تومان") 
    st.divider() 
    # بخش دوم: نمایش نمودارها 
    st.header("📈 تحلیل بصری هزینه‌ها") 
    # ساخت داده برای نمودار دایره‌ای 
    data = { 'دسته‌بندی': ['اجاره', 'خوراک', 'حمل و نقل', 'سایر'], 'مقدار': [rent, food, transport, others] } 
    df = pd.DataFrame(data) 
    # رسم نمودار با Matplotlib 
    fig, ax = plt.subplots() 
    ax.pie(df['مقدار'], labels=df['دسته‌بندی'], autopct='%1.1f%%', startangle=90, colors=['#ff9999','#66b3ff','#99ff99','#ffcc99']) 
    ax.axis('equal') 
    # نمایش نمودار در استریم‌لیت 
    st.pyplot(fig) 
    # بخش سوم: توصیه‌های هوشمند 
    st.divider() 
    if remaining < 0: 
        st.error("⚠️ هشدار: مخارج شما از درآمدتان بیشتر است! نیاز به صرفه‌جویی دارید.") 
    
    elif remaining < (0.2 * income): 
        st.warning("💡  توصیه: پس‌انداز شما کمتر از ۲۰٪ درآمد است. سعی کنید هزینه‌های غیرضروری را کم کنید.") 
    
    else: 
        st.success("✅ عالی! مدیریت مالی شما مناسب است و بودجه‌بندی صحیحی دارید.")