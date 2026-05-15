---
title: "10차시. 처음 그래프 그리기"
---


## 오늘 만들 것

9차시에 우리 반이 함께 만든 공용 CSV를 노트북의 Python으로 열어, 두 장의 그래프(우리 팀 자리의 시간별 변화, 장소별 평균 비교)를 직접 그립니다. 숫자만 가득하던 표가 한눈에 들어오는 그림으로 바뀌는 순간을 확인합니다.

![완성 모습](/images/10-result.png)

> 📷 *이미지 메모 — 노트북 화면 한 장. 왼쪽엔 매트플롯립이 띄운 우리 팀 light 꺾은선(가로축 seconds, 세로축 light), 오른쪽엔 장소별 sound 평균 막대그래프가 나란히 보이는 정지 이미지. 두 그래프 위에 한글 제목이 또렷이 나오도록 화면 캡처.*

## 오늘의 질문

> 같은 표를 보고 있어도, 표일 때와 그림일 때 우리가 발견하는 이야기는 같을까요?

## 준비물

- 노트북 (Python 3 설치)
- 우리 반 공용 CSV 파일 1개 (9차시 산출물: 예 `class-data-2026-05-15.csv`)
- matplotlib 라이브러리 (`pip install matplotlib` 한 번)
- (이 차시에는 Pico 2 WH와 Grove Shield for Pico를 사용하지 않습니다)

## 연결하기

(이 차시에는 해당하지 않습니다)

## 실행하기

먼저 9차시에 모은 공용 CSV 파일과 아래 코드를 같은 폴더에 놓고 실행해 봅시다. 폴더 안에 PNG 두 장이 새로 생기는지 확인하는 게 첫 번째 미션입니다.

```python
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
```

실행하면 같은 폴더에 `graph-team-light.png`, `graph-place-sound.png` 두 장이 새로 생기는 모습이 보일 것입니다. 만약 안 된다면 "막히면 보기"를 먼저 봅시다.

스프레드시트가 더 익숙한 학생은 같은 CSV를 스프레드시트로 열어 같은 두 그래프를 "차트 삽입" 메뉴로 만들어 봐도 좋습니다. 어느 쪽으로 만들든, 그래프를 직접 그린 사람이 그 그래프를 가장 잘 설명할 수 있습니다.

## 바꿔 보기

1. 코드의 `TEAM = "A1"`을 우리 팀 이름으로 바꿔 봅시다. 꺾은선 그래프의 모양이 어떻게 달라지나요?
2. 코드의 `r["light"]`를 `r["sound"]`로 바꾸어, 시간별 sound 그래프도 그려 봅시다.
3. 막대그래프의 `r["sound"]`를 `r["light"]`로 바꾸어, 장소별 light 평균 그래프도 그려 봅시다. 어느 자리가 밝게 나오나요?
4. (선택) 두 그래프를 한 화면에 같이 보이게 하려면 어디를 바꿔야 할지 친구와 살펴봅시다. (`plt.show()`를 마지막에 한 번 호출하면 두 창이 떠 있는 채로 비교할 수 있습니다.)

## 생각하기

- 표에서 알기 어려웠지만 그래프에서 바로 보이는 점은 무엇이었나요? 그 반대로 그래프에서는 안 보이지만 표에는 남아 있는 정보는 무엇일까요?
- 같은 데이터로 꺾은선을 그릴 때와 막대를 그릴 때 우리가 받는 인상이 어떻게 다른가요?
- 어떤 팀의 그래프가 다른 팀과 너무 다르게 나왔다면, 그건 그 자리가 진짜 특별해서일까요, 아니면 측정 방식의 차이일까요?
- 그래프 제목과 축 이름을 일부러 비워 두면 그 그림을 처음 보는 사람은 무엇을 오해할 수 있을까요?

## 친구와 공유하기

- 그려진 그래프 두 장을 옆 팀과 비교해 봅시다. 같은 CSV로 시작했는데 결과 그림이 달라졌다면 어디가 달랐는지 찾아봅시다.
- 우리 팀이 그린 막대그래프에서 "가장 시끄러운 자리"와 "가장 조용한 자리"를 골라 한 줄로 설명해 봅시다.

## 저장할 산출물

- 직접 그린 그래프 PNG 2장 (꺾은선 1장, 막대그래프 1장)
- 두 그래프에서 발견한 점을 적은 짧은 문장 2~3개 (예: "복도-1층은 다른 자리보다 sound 평균이 크게 나왔다")
- 사용한 CSV 파일 이름과 그래프 코드 파일을 함께 둔 폴더 한 개

## 막히면 보기

**문제: `FileNotFoundError: class-data-2026-05-15.csv` 같은 오류가 뜹니다.**
원인일 가능성: CSV 파일이 코드와 다른 폴더에 있거나, 파일 이름이 코드의 `CSV_PATH`와 다를 수 있습니다.
확인할 것: 코드 파일과 CSV 파일이 같은 폴더에 있는지 보고, 코드 안의 `CSV_PATH = "..."` 값이 우리가 저장한 CSV 이름과 글자 그대로 같은지 살펴봅시다.

**문제: `ModuleNotFoundError: No module named 'matplotlib'` 오류가 뜹니다.**
원인일 가능성: matplotlib 라이브러리가 노트북에 아직 설치되지 않았습니다.
확인할 것: 터미널(또는 명령 프롬프트)에서 `pip install matplotlib`을 한 번 실행한 뒤 다시 코드를 돌려 봅시다.

**문제: `KeyError: 'light'` 또는 `KeyError: 'team'`이 뜹니다.**
원인일 가능성: CSV 머리줄이 `team,timestamp,place,light,sound,note`가 아니거나, 우리 팀이 머리줄을 빠뜨린 채 저장했을 수 있습니다.
확인할 것: 공용 CSV의 첫 줄이 정확히 머리줄인지 확인하고, 그 머리줄의 단어와 코드의 `r["..."]` 안 단어가 글자 그대로 같은지 비교해 봅시다.

처음 그린 그래프가 어색해 보여도 괜찮습니다. 우리 반의 진짜 데이터로 처음 만든 그림은 한 번에 깔끔하게 나오지 않는 게 보통입니다.

## 더 해보기 (선택)

- 우리 팀의 light 꺾은선 위에 `plt.axhline(y=평균값)` 한 줄을 추가해, 평균선을 함께 그려 봅시다.
- 장소별 막대그래프에서 막대 위에 평균값 숫자를 적어 보고 싶다면, `plt.text(...)` 사용법을 친구와 함께 찾아봅시다.

## 다음 차시로

오늘 그린 그래프 어딘가에는 분명 "뭔가 이상한 점" 한두 개가 보였을 것입니다. 갑자기 한 줄만 뚝 떨어진 값, 다른 줄과 자릿수가 다른 값 같은 것들 말입니다. 이 이상한 값들은 그냥 지워도 될까요, 아니면 우리에게 무언가를 이야기해 주고 있을까요?
