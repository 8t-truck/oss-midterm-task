import streamlit as st
import pandas as pd
import numpy as np
import time

USERS = {
    "geonwoo": "123456"
}

def login():
    st.title("로그인 먼저 하는 습관을 들이자")
    col1, col2 = st.columns(2)

    with col1:
        username = st.text_input("아이디")

    with col2:
        password = st.text_input("비밀번호")

    if st.button("로그인"):
        if username in USERS and USERS[username] == password:
            st.session_state["logged_in"] = True
            st.session_state["username"] = username
            st.success("로그인 성공!")
            st.rerun()
        else:
            st.error("아이디 또는 비밀번호가 올바르지 않습니다.")

def main_app():
    st.title(f"환영합니다, {st.session_state['username']}님!")
    st.markdown("""
    ## 권건우 2022203023
    ## 주린이를 위한 여정을 같이 떠나봅시다
    """)
    #사이드 바
    st.sidebar.title('너의 수준을 알라')
    
    show_answer = st.sidebar.checkbox('정답 표시')

    # 구분선 추가
    st.sidebar.divider()
    st.sidebar.caption('© 2026 중간고사 대체과제')

    #탭
    tab1, tab2, tab3 = st.tabs(["1번문제", "2번문제", "3번문제"])
    with tab1:
        st.markdown("### 새로 취임한 연준의장의 이름은?")
        answer1 = st.text_input("1번 답")
        if(st.button("1번 채점")):
            correct_answer1 = "캐빈워시"
            if answer1.strip() == correct_answer1:
                st.success("정답")
            else:
                st.error("오답")

    with tab2:
        st.markdown('### ETF란 무엇인지 대략적으로 서술하시오')
        answer2 = st.text_input("2번 답")
        if(st.button("2번 채점")):
            correct_answer2 = "Exchange Traded Fund"
            if answer2.strip() == correct_answer2:
                st.success("정답")
            else:
                st.error("오답")
    
    with tab3:
        st.markdown('### 현재 나스닥 종합지수의 값을 쓰시오')
        answer3 = st.text_input("3번 답")
        if(st.button("3번 채점")):
            correct_answer3 = "26000"
            if answer3.strip() == correct_answer3:
                st.success("정답")
            else:
                st.error("오답")

    if show_answer:
        st.code("""
        1번문제: 캐빈 워시
        2번문제: ETF(상장지수펀드)는 'Exchange Traded Fund'의 줄임말로, 특정 주가지수나 자산의 가격을 추종하는 펀드를 거래소에 상장시켜 주식처럼 자유롭게 사고팔 수 있도록 만든 금융상품입니다.
        3번문제: 26000 언저리
        """)

   
    #캐싱 함수
    @st.cache_data
    def load_nasdaq_data():
        time.sleep(2)
        return pd.read_json("nasdaq_daily_sample.json")

    df = load_nasdaq_data()
    
    # Date를 인덱스로 설정해야 x축이 날짜로 표시
    df_chart = df.set_index("Date")

    st.line_chart(df_chart["Close"])  # 종가만 라인차트로
# 세션 상태 초기화
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

LOGIN_FLAG = False

# 로그인 상태에 따라 화면 분기
if st.session_state["logged_in"] or LOGIN_FLAG:
    main_app()
else:
    login()