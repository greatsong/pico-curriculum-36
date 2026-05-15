# 출처: docs/code-snippets/25-merge-team-data.py
# 25차시. 여러 피코 데이터 통합 분석
# 환경: 컴퓨터의 Python 3 (Pico가 아닌 노트북에서 실행)
# 입력/엔드포인트: all_teams.csv (24차시에서 만든 반 전체 Google Sheets를 CSV로 내려받은 파일)
# 라이브러리: csv (표준 라이브러리)
#
# 이 코드는 여러 팀의 데이터를 한 파일에 합쳐 둔 상태에서
# 팀별 평균 조도와 장소별 평균 소음을 계산한다.
# pandas를 쓰지 않고 표준 라이브러리만으로 돌아가도록 짰다.

import csv

INPUT_FILE = "all_teams.csv"

# {팀이름: [조도값, 조도값, ...]} 형태로 모은다
light_by_team = {}
# {장소이름: [소음값, 소음값, ...]} 형태로 모은다
sound_by_place = {}

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        team = row["team"]
        place = row["place"]
        light = int(row["light"])
        sound = int(row["sound"])

        light_by_team.setdefault(team, []).append(light)
        sound_by_place.setdefault(place, []).append(sound)

print("팀별 평균 조도")
for team, values in light_by_team.items():
    average = sum(values) / len(values)
    print(f"  {team}: 평균 {average:.1f} (측정 {len(values)}회)")

print()
print("장소별 평균 소음")
for place, values in sound_by_place.items():
    average = sum(values) / len(values)
    print(f"  {place}: 평균 {average:.1f} (측정 {len(values)}회)")
