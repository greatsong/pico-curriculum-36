# 출처: docs/code-snippets/21-first-streamlit.py
# 21차시. Streamlit 첫 대시보드
# 환경: 컴퓨터의 Python 3 (`streamlit run streamlit_app.py`)
# 입력 파일: classroom.csv (10차시에 직접 만든 데이터)
# 라이브러리: streamlit, pandas (pip install streamlit pandas)
#
# 교사 제공 템플릿이다. 학생이 바꿀 부분에는 [여기만 바꿉니다] 주석을 달아 두었다.
# Streamlit 문법을 한꺼번에 설명하지 않는다. 학생은 표시된 자리만 바꾸면 본인 대시보드가 된다.

import pandas as pd
import streamlit as st

# ──────────────────────────────────────────────
# [여기만 바꿉니다 1] 우리 팀 대시보드의 제목
PAGE_TITLE = "우리 교실 환경 대시보드"
# ──────────────────────────────────────────────
# [여기만 바꿉니다 2] 읽어 올 데이터 파일 이름
DATA_FILE = "classroom.csv"
# ──────────────────────────────────────────────
# [여기만 바꿉니다 3] 그래프의 가로축 / 세로축으로 쓸 열 이름
X_COLUMN = "timestamp"     # 시간이 들어 있는 열
Y_COLUMN = "light"         # 보여 줄 값이 들어 있는 열
# ──────────────────────────────────────────────

st.set_page_config(page_title=PAGE_TITLE, layout="wide")
st.title(PAGE_TITLE)

# 데이터 불러오기
df = pd.read_csv(DATA_FILE)

# 최근 데이터 표 (가장 마지막 10줄)
st.subheader("최근 측정값")
st.dataframe(df.tail(10))

# 시간 변화 그래프
st.subheader(Y_COLUMN + " 변화")
st.line_chart(df, x=X_COLUMN, y=Y_COLUMN)
