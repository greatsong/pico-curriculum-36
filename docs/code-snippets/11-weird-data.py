# 출처: docs/code-snippets/11-weird-data.py
# 11차시. 이상한 데이터 찾기
# 환경: 컴퓨터의 Python 3 (Pico가 아닌 노트북에서 실행)
# 부품/파일: class-data-2026-05-15.csv (9차시에 우리 반이 함께 만든 공용 표)
# 포트/입력: 노트북의 파일 시스템 — 같은 폴더에 CSV 파일이 있어야 합니다

import csv

CSV_PATH = "class-data-2026-05-15.csv"
COLUMN = "light"                             # 이상한 값을 찾을 칸 — light 또는 sound

# CSV를 한 줄씩 읽어 모읍니다
rows = []
with open(CSV_PATH, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

print(f"총 {len(rows)}줄을 읽었습니다.")

# 1) 결측치 찾기 — 비어 있거나 숫자가 아닌 줄
missing = []
numeric_rows = []
for r in rows:
    value = r.get(COLUMN, "")
    if value == "" or value is None:
        missing.append(r)
        continue
    try:
        v = int(value)
    except ValueError:
        missing.append(r)
        continue
    numeric_rows.append((r, v))

print(f"비어 있거나 숫자가 아닌 줄: {len(missing)}개")
for r in missing[:5]:
    print(" -", r)

# 2) 이상치 찾기 — 평균에서 너무 멀리 떨어진 값
values = [v for (_, v) in numeric_rows]
mean = sum(values) / len(values)
spread = (sum((v - mean) ** 2 for v in values) / len(values)) ** 0.5  # 표준편차

print(f"{COLUMN}의 평균: {mean:.1f}, 흔들림 폭(표준편차): {spread:.1f}")

THRESHOLD = 2.0                              # 평균에서 2배의 흔들림 폭만큼 떨어지면 의심
outliers = []
for (r, v) in numeric_rows:
    if spread > 0 and abs(v - mean) > THRESHOLD * spread:
        outliers.append((r, v))

print(f"이상치로 의심되는 줄: {len(outliers)}개")
for (r, v) in outliers[:10]:
    print(f" - team={r['team']}, place={r['place']}, timestamp={r['timestamp']}, {COLUMN}={v}, note={r['note']}")

print("# 의심되는 줄을 바로 지우지 말고, 그 자리에서 무슨 일이 있었는지부터 적어 둡시다.")
