# 출처: docs/code-snippets/10-first-graph.py
# 10차시. 처음 그래프 그리기
# 환경: 컴퓨터의 Python 3 (Pico가 아닌 노트북에서 실행)
# 부품/파일: class-data-2026-05-15.csv (9차시에 우리 반이 함께 만든 공용 표)
# 포트/입력: 노트북의 파일 시스템 — 같은 폴더에 CSV 파일이 있어야 합니다

import csv
import matplotlib.pyplot as plt

CSV_PATH = "class-data-2026-05-15.csv"       # 우리 반 공용 CSV 파일 이름

# CSV 파일을 한 줄씩 읽어 필요한 칸만 모읍니다
rows = []
with open(CSV_PATH, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

# 1) 시간에 따른 light 변화 — 우리 팀(예: A1) 자리의 30줄을 꺾은선으로
TEAM = "A1"
team_rows = [r for r in rows if r["team"] == TEAM]
seconds = [int(r["timestamp"]) for r in team_rows]
light_values = [int(r["light"]) for r in team_rows]

plt.figure()
plt.plot(seconds, light_values, marker="o")
plt.title(f"{TEAM} 팀 자리의 시간별 light")
plt.xlabel("seconds")
plt.ylabel("light")
plt.savefig("graph-team-light.png", dpi=120)

# 2) 장소별 평균 sound — 자리(place)마다 막대그래프 한 칸씩
place_sums = {}
place_counts = {}
for r in rows:
    p = r["place"]
    s = int(r["sound"])
    place_sums[p] = place_sums.get(p, 0) + s
    place_counts[p] = place_counts.get(p, 0) + 1

places = list(place_sums.keys())
averages = [place_sums[p] / place_counts[p] for p in places]

plt.figure()
plt.bar(places, averages)
plt.title("place별 sound 평균")
plt.xlabel("place")
plt.ylabel("sound 평균")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig("graph-place-sound.png", dpi=120)

print("그래프 두 개를 같은 폴더에 저장했습니다:")
print(" - graph-team-light.png")
print(" - graph-place-sound.png")
