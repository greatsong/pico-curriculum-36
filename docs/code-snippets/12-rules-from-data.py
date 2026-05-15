# 출처: docs/code-snippets/12-rules-from-data.py
# 12차시. 데이터로 규칙 만들기
# 환경: 컴퓨터의 Python 3 (Pico가 아닌 노트북에서 실행)
# 부품/파일: class-data-2026-05-15.csv (9차시 공용 표, 11차시 정리본 사용 권장)
# 포트/입력: 노트북의 파일 시스템 — 같은 폴더에 CSV 파일이 있어야 합니다

import csv

CSV_PATH = "class-data-2026-05-15.csv"

# 우리 팀이 정한 light 분류 기준 — 세 숫자를 우리 팀 회의 결과대로 바꿉니다
COMFY_MAX = 50000                            # 이 값 이하면 "쾌적"
CAUTION_MAX = 58000                          # 이 값 이하면 "주의", 넘으면 "나쁨"

def classify(light_value):
    """light 값 하나를 받아 쾌적/주의/나쁨 중 하나를 돌려줍니다."""
    if light_value <= COMFY_MAX:
        return "쾌적"
    elif light_value <= CAUTION_MAX:
        return "주의"
    else:
        return "나쁨"

# CSV를 한 줄씩 읽으며 분류합니다
labeled = []
with open(CSV_PATH, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            v = int(row["light"])
        except (KeyError, ValueError):
            continue
        label = classify(v)
        row["label"] = label
        labeled.append(row)

print(f"분류한 줄 수: {len(labeled)}")

# 분류 결과 개수 세기
counts = {"쾌적": 0, "주의": 0, "나쁨": 0}
for r in labeled:
    counts[r["label"]] += 1

for name, n in counts.items():
    print(f" - {name}: {n}줄")

# 라벨이 붙은 새 CSV로 저장 — 머리줄에 label 칸이 추가됩니다
OUT_PATH = "class-data-labeled.csv"
fieldnames = ["team", "timestamp", "place", "light", "sound", "note", "label"]
with open(OUT_PATH, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for r in labeled:
        writer.writerow({k: r.get(k, "") for k in fieldnames})

print(f"라벨 붙은 표를 저장했습니다: {OUT_PATH}")
print("# 기준 숫자를 바꿔 가며 결과가 어떻게 변하는지 친구와 비교해 봅시다.")
