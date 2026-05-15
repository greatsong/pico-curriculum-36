# 출처: docs/code-snippets/32-analyze-and-improve.py
# 32차시. 분석과 대시보드 개선 — streamlit_app.py 한 단계 개선판
# 보드/환경: 컴퓨터의 Python 3 + Streamlit (Pico가 아닌 노트북에서 실행)
# 부품/파일: team_collect.csv (31차시에 모은 데이터)
# 포트/입력: (이 코드는 하드웨어를 직접 읽지 않습니다)
#
# 21~22차시에서 만든 기본 streamlit_app.py 위에
# (1) 지표 카드, (2) 상태 메시지, (3) 평균 추세선을 얹어 한 화면을 더 또렷하게 만든다.

import pandas as pd
import streamlit as st


CSV_PATH = "team_collect.csv"

# --- 데이터 불러오기 -----------------------------------------------------
df = pd.read_csv(CSV_PATH)
df["light"] = pd.to_numeric(df["light"], errors="coerce")
df["sound"] = pd.to_numeric(df["sound"], errors="coerce")
df = df.dropna(subset=["light", "sound"])

# --- 우리 팀이 정한 기준값 ------------------------------------------------
DARK_LEVEL = 20000
BRIGHT_LEVEL = 45000
LOUD_LEVEL = 30000


def light_status(value):
    if value < DARK_LEVEL:
        return "어두움"
    if value < BRIGHT_LEVEL:
        return "보통"
    return "밝음"


# --- 화면 ---------------------------------------------------------------
st.set_page_config(page_title="우리 팀 교실 대시보드", layout="wide")
st.title("우리 팀 교실 대시보드")
st.caption(f"데이터 파일: {CSV_PATH} · 행 수: {len(df)}")

# (1) 지표 카드 세 개
col1, col2, col3 = st.columns(3)
col1.metric("평균 조도", f"{df['light'].mean():.0f}")
col2.metric("평균 소음", f"{df['sound'].mean():.0f}")
col3.metric("최대 소음 순간", f"{df['sound'].max():.0f}")

# (2) 상태 메시지
avg_light = df["light"].mean()
status = light_status(avg_light)
if status == "어두움":
    st.warning(f"평균이 '{status}' 상태입니다. 자리 조명을 한 번 확인해 봅시다.")
elif status == "보통":
    st.info(f"평균이 '{status}' 상태입니다. 무난한 자리로 보입니다.")
else:
    st.success(f"평균이 '{status}' 상태입니다. 빛은 충분합니다.")

# (3) 추세선과 표
st.subheader("시간 흐름")
chart_df = df[["timestamp", "light", "sound"]].set_index("timestamp")
chart_df["light_avg"] = chart_df["light"].rolling(window=10, min_periods=1).mean()
chart_df["sound_avg"] = chart_df["sound"].rolling(window=10, min_periods=1).mean()
st.line_chart(chart_df)

st.subheader("표로 보기 (앞 20줄)")
st.dataframe(df.head(20))
