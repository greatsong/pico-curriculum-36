# 출처: docs/code-snippets/28-api-external-data.py
# 28차시. API로 세상 데이터와 연결하기
# 환경: 컴퓨터의 Python 3 (Pico가 아닌 노트북에서 실행)
# 라이브러리: requests (없으면 pip install requests)
# 입력: 교사가 알려 준 샘플 URL (또는 미리 받아 둔 weather_sample.json 파일)

import json

try:
    import requests
    USE_NETWORK = True
except ImportError:
    USE_NETWORK = False

# 교사 제공 샘플 URL — 실제 수업에서는 안내받은 주소로 바꿔 봅시다
SAMPLE_URL = "https://example.com/weather_sample.json"

# 네트워크 없이도 따라할 수 있게 같은 모양의 샘플 응답을 준비합니다
SAMPLE_PAYLOAD = {
    "place": "school_yard",
    "measured_at": "2026-05-15T10:00:00+09:00",
    "weather": "맑음",
    "temp_c": 21.3,
    "humidity": 48,
    "light_lux_outdoor": 35000
}

def fetch_from_url(url):
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()

def load_sample():
    return SAMPLE_PAYLOAD

if USE_NETWORK:
    try:
        data = fetch_from_url(SAMPLE_URL)
    except Exception as error:
        print(f"네트워크에서 받지 못해 샘플로 대체합니다: {error}")
        data = load_sample()
else:
    print("requests 라이브러리가 없어 샘플 데이터로 진행합니다.")
    data = load_sample()

print("받은 JSON 전체:")
print(json.dumps(data, ensure_ascii=False, indent=2))

# 필요한 값 하나만 골라 꺼내 봅시다
outdoor_light = data["light_lux_outdoor"]
weather = data["weather"]
print(f"\n오늘 바깥 날씨: {weather}")
print(f"바깥 조도(추정): {outdoor_light} lux")
