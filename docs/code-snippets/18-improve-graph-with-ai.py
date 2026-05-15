# 출처: docs/code-snippets/18-improve-graph-with-ai.py
# 18차시. AI와 함께 그래프 개선하기
# 환경: 컴퓨터의 Python 3 (Pico가 아닌 노트북에서 실행)
# 입력 파일: classroom.csv (10차시에 직접 만든 데이터)
#
# 이 코드는 '개선 전' 기본 그래프 코드다.
# 차시에서는 이 코드를 AI에게 보여주고 개선을 부탁한 뒤,
# 바뀐 부분을 학생이 직접 표시하며 검증한다.

import csv
import matplotlib.pyplot as plt

times = []
light_values = []

with open("classroom.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        times.append(row["timestamp"])
        light_values.append(int(row["light"]))

plt.plot(times, light_values)
plt.show()
