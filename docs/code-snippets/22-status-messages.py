# 출처: docs/code-snippets/22-status-messages.py
# 22차시. 상태 메시지와 추천 문구 만들기
# 환경: 컴퓨터의 Python 3 (`streamlit run streamlit_app.py`)
# 입력 파일: classroom.csv (10차시에 직접 만든 데이터)
# 라이브러리: streamlit, pandas
#
# 21차시의 streamlit_app.py를 확장한 버전이다.
# 쾌적/주의/나쁨 기준선을 정하고, 가장 최근 값에 맞춰 상태 메시지를 표시한다.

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
# [여기만 바꿉니다 4] 쾌적/주의/나쁨 기준선
#   - 측정값이 GOOD_MAX 이하면 "쾌적"
#   - GOOD_MAX 초과 ~ WARN_MAX 이하면 "주의"
#   - WARN_MAX 초과면 "나쁨"
GOOD_MAX = 300             # 예: 밝기 단위
WARN_MAX = 600
# ──────────────────────────────────────────────
# [여기만 바꿉니다 5] 각 상태에서 보여 줄 친절한 문구
MESSAGE_GOOD = "지금 교실은 쾌적합니다. 그대로 활동을 이어가도 좋습니다."
MESSAGE_WARN = "조금 어두워졌습니다. 창가 쪽 조명을 한 번 확인해 보세요."
MESSAGE_BAD  = "지금은 활동에 충분한 빛이 부족해 보입니다. 자리를 잠시 옮기거나 조명을 켜 주세요."
# ──────────────────────────────────────────────


def pick_status(value):
    """가장 최근 값을 받아 (라벨, 문구)를 돌려줍니다."""
    if value <= GOOD_MAX:
        return ("쾌적", MESSAGE_GOOD)
    if value <= WARN_MAX:
        return ("주의", MESSAGE_WARN)
    return ("나쁨", MESSAGE_BAD)


st.set_page_config(page_title=PAGE_TITLE, layout="wide")
st.title(PAGE_TITLE)

# 데이터 불러오기
df = pd.read_csv(DATA_FILE)

# 가장 최근 값으로 상태 결정
latest_value = float(df[Y_COLUMN].iloc[-1])
status, message = pick_status(latest_value)

# 상태 메시지 박스
st.subheader("지금 상태")
if status == "쾌적":
    st.success(f"[{status}] {message}")
elif status == "주의":
    st.warning(f"[{status}] {message}")
else:
    st.error(f"[{status}] {message}")

# 최근 데이터 표 (가장 마지막 10줄)
st.subheader("최근 측정값")
st.dataframe(df.tail(10))

# 시간 변화 그래프
st.subheader(Y_COLUMN + " 변화")
st.line_chart(df, x=X_COLUMN, y=Y_COLUMN)
