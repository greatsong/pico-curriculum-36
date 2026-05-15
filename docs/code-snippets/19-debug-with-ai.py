# 출처: docs/code-snippets/19-debug-with-ai.py
# 19차시. AI와 디버깅하기
# 환경: 컴퓨터의 Python 3 (Pico가 아닌 노트북에서 실행)
# 입력 파일: classroom.csv (10차시에 직접 만든 데이터)
# 라이브러리: csv, matplotlib (pip install matplotlib)
#
# 이 코드는 '일부러 오류를 심어 둔' 예시 코드다.
# 차시에서는 이 코드를 그대로 실행해 오류 메시지를 받고,
# AI에게 보여주며 원인 후보 3가지를 받아 한 줄씩 검증한다.
#
# (참고) 숨겨진 오류 위치는 교사용 메모에만 적어 두고,
# 학생용 자료에는 적지 않는다.

import csv
import matplotlib.pyplot as plt

times = []
light_values = []

with open("classroom.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        times.append(row["time"])              # ← CSV 열 이름은 "timestamp"인데 "time"으로 적혀 있음
        light_values.append(int(row["light"]))

plt.plot(times, light_value)                   # ← 변수 이름이 light_values 인데 light_value 로 적혀 있음
plt.title("교실 밝기 변화")
plt.show()
