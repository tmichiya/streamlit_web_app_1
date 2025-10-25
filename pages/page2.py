import streamlit as st
import datetime

with st.form(key='profile_form'):
    # text box
    name = st.text_input('名前')
    address = st.text_input('住所')

    # selectbox
    age_category = st.radio(
        '年齢層',
        ('子供(18才未満)', '大人(18才以上)'))
    
    # 複数選択
    hobby = st.multiselect(
        '趣味',
        ('スポーツ', '読書', 'プログラミング', 'アニメ、映画', '釣り', '料理')
    )

    # slider
    height = st.slider('身長', min_value=100, max_value=300)

    # checkbox 
    mail_subscribe = st.checkbox('ひよこ商業株式会社のメールマガジンを受け取る')

    # calender
    start_date = st.date_input(
        '開始日',
        datetime.date(2025, 10, 25)
    )

    # colorpicker
    color = st.color_picker('カラーピッカー', '#000000')

    # button
    submit_btn = st.form_submit_button('送信')
    cancel_btn = st.form_submit_button('キャンセル')
    if submit_btn :
        st.text(f'ようこそ！{name}さん！あなたの住所は{address}ですよね！')
        st.text(f'年齢層: {age_category}')
        st.text(f'趣味: {", ".join(hobby)}')