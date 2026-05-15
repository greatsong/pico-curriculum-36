# 출처: docs/code-snippets/15-good-prompts.py
# 15차시. 좋은 프롬프트 만들기
# 환경: 컴퓨터의 Python 3 (matplotlib, pandas 설치된 환경)
# 용도: 이 코드는 "AI가 만든 예시 코드"로 사용 — 학생이 좋은 프롬프트를
#       던졌을 때 돌아오는 응답이 어떤 모양인지 보여 주는 자료다.
# 데이터: classroom.csv (열: timestamp, place, temp, humidity, light)

import pandas as pd
import matplotlib.pyplot as plt

# 1) CSV 파일을 읽어 들인다 (timestamp는 시간 형식으로 해석)
df = pd.read_csv("classroom.csv", parse_dates=["timestamp"])

# 2) 시간 순서대로 정렬한다 (섞여 있을 수 있으므로)
df = df.sort_values("timestamp")

# 3) 그래프 영역을 만든다 (가로 8, 세로 4 인치)
fig, ax = plt.subplots(figsize=(8, 4))

# 4) 시간(x축) — 온도(y축) 선그래프를 그린다
ax.plot(df["timestamp"], df["temp"], marker="o", linewidth=1.5)

# 5) 제목과 축 이름, 단위를 표시한다
ax.set_title("시간에 따른 교실 온도 변화")
ax.set_xlabel("시각")
ax.set_ylabel("온도 (°C)")

# 6) 가로축 글자가 겹치지 않도록 살짝 기울인다
fig.autofmt_xdate()

# 7) 격자를 흐리게 깔아 값을 읽기 쉽게 한다
ax.grid(True, alpha=0.3)

# 8) 화면에 그래프를 띄운다
plt.tight_layout()
plt.show()
