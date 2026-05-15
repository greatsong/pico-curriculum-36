---
title: "28차시. API로 세상 데이터와 연결하기"
---


## 오늘 만들 것

교사가 알려 준 샘플 주소에서 날씨 데이터 한 덩어리를 받아 와, 우리 팀이 측정한 교실 데이터와 한 줄짜리 비교를 만들어 봅니다. 끝나면 "오늘 우리 교실은 바깥보다 어떠한가"를 한 문장으로 말할 수 있게 됩니다.

![완성 모습](/images/28-result.gif)

> 📷 *이미지 메모 — 노트북 화면 위쪽에 JSON이 보기 좋게 들여쓰기된 출력이 보이고, 아래쪽 셀에 "오늘 바깥 날씨: 맑음 / 바깥 조도(추정): 35000 lux"라는 두 줄이 떠 있다. 학생 손가락이 `light_lux_outdoor` 값을 가리키는 순간을 클로즈업. GIF는 코드 실행 ▶ 버튼 → 두 줄 출력이 나타나는 한 사이클 3~4초.*

## 오늘의 질문

> 우리 교실 안의 한 숫자만으로는 보이지 않던 이야기가, 바깥 세상의 숫자 한 개와 나란히 놓이면 어떻게 달라질까요?

## 준비물

- 노트북 또는 데스크톱 컴퓨터 × 1
- 우리 팀의 가장 최근 측정 데이터 (`team_classroom.csv` 또는 같은 형태)
- 교사가 안내한 샘플 URL (또는 미리 받아 둔 `weather_sample.json` 파일)
- Python 3가 설치된 환경 (가능하면 `requests` 라이브러리도 함께 — 없어도 진행 가능)

## 연결하기

(이 차시에는 해당하지 않습니다)

## 실행하기

먼저 아래 코드를 그대로 실행해 봅시다. 받은 JSON 전체를 한 번 들여다보고, 그 안에서 우리에게 필요한 값 하나를 골라 꺼내는 게 첫 번째 미션입니다.

```python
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
```

실행하면 들여쓰기된 JSON 한 덩어리와, 그 아래 두 줄짜리 요약이 함께 보일 것입니다. 만약 안 된다면 "막히면 보기"를 먼저 봅시다.

## 바꿔 보기

1. `data["light_lux_outdoor"]` 대신 `data["temp_c"]`를 꺼내 봅시다. 같은 JSON 안에서 다른 값을 골라 보면 우리가 어떤 정보를 필요로 했는지가 더 또렷해집니다.
2. JSON 안에 있는 또 다른 열 이름을 골라, 그 값과 우리 팀 CSV의 어떤 열을 짝지을지 한 줄로 적어 봅시다 (예: `humidity` ↔ 우리 팀 `humidity`).
3. 출력의 마지막 두 줄을 우리 팀 측정값과 함께 한 문장으로 합쳐 봅시다 (예: "오늘 바깥은 35000 lux이고 우리 교실은 평균 12000 lux입니다.").
4. (선택) `SAMPLE_URL`을 교사가 알려 준 실제 주소로 바꿔 봅시다. 같은 코드가 진짜 인터넷에서도 동작하는지 확인합니다.

## 생각하기

- 같은 "조도"라는 단어도 우리 센서의 raw 값(0~65535)과 바깥 데이터의 lux(빛의 양을 재는 단위)는 다른 숫자입니다. 두 숫자를 함께 보려면 무엇을 더 알아야 할까요?
- JSON은 데이터를 "키 = 값" 모양으로 묶어 둔 작은 상자처럼 생겼습니다. 이 모양 덕분에 우리가 무엇을 더 쉽게 할 수 있나요?
- API에서 받은 값 한 개를 우리 대시보드에 그대로 보여 주는 것과, 우리 측정값과 나란히 비교해 보여 주는 것 중 어느 쪽이 친구에게 더 의미 있게 읽힐까요?
- 바깥 데이터를 가져왔다는 사실만으로 우리 프로젝트가 더 "그럴듯해" 보이는 함정이 있을 수 있습니다. 어떤 경우에 바깥 데이터를 굳이 끌어오지 않는 편이 더 정직할까요?

## 친구와 공유하기

- 옆 팀이 JSON에서 고른 값과 우리 팀이 고른 값을 맞바꿔 봅시다. 같은 JSON에서 서로 다른 값을 골랐다면, 그 차이는 두 팀이 무엇을 더 중요하게 보고 있는지를 보여 줍니다.
- 우리 반 전체에서 가장 자주 고른 JSON 열 두 가지를 칠판에 적어 봅시다. 그 두 값이 다음 차시부터 우리 반 공용 "바깥 카드"의 후보가 됩니다.

## 저장할 산출물

- JSON 한 덩어리 전체를 캡처한 이미지 또는 텍스트 파일
- 우리 팀이 고른 "바깥 값"의 이름과 그 값을 골라서 적은 이유 한 줄
- 우리 팀 측정값과 바깥 값을 함께 한 문장으로 적은 비교 메모

## 막히면 보기

**문제: 코드를 실행했더니 `ConnectionError` 또는 `Timeout` 메시지가 뜹니다.**
원인일 가능성: 학교 네트워크에서 외부 주소에 닿지 못하거나, 샘플 URL이 학교 환경에서 잠시 막혀 있을 수 있습니다.
확인할 것: 코드의 `USE_NETWORK = False`로 한 줄만 바꾸거나, 교사가 미리 나눠 준 `weather_sample.json` 파일을 코드와 같은 폴더에 두고 다시 실행해 봅시다. 우리 코드는 네트워크가 안 되면 같은 모양의 샘플로 자동 대체하도록 되어 있습니다.

**문제: `KeyError: 'light_lux_outdoor'` 같은 오류가 뜹니다.**
원인일 가능성: 받은 JSON의 열 이름이 코드에서 쓴 이름과 다를 수 있습니다.
확인할 것: 출력의 위쪽 "받은 JSON 전체"를 한 줄씩 읽어 실제로 어떤 열 이름이 들어 있는지 확인하고, 그 이름으로 코드의 대괄호 안 글자를 바꿔 봅시다.

**문제: `ModuleNotFoundError: No module named 'requests'` 메시지가 뜹니다.**
원인일 가능성: `requests` 라이브러리가 컴퓨터에 설치되지 않았을 수 있습니다.
확인할 것: 코드는 `requests`가 없어도 샘플로 진행되도록 만들어졌으므로, 그대로 실행하면 "샘플 데이터로 진행합니다" 메시지와 함께 결과가 나옵니다. 정말로 인터넷에서 받아 보고 싶다면 터미널에서 `pip install requests`를 한 번 실행한 뒤 다시 시도합니다.

API는 한 번에 깔끔하게 통하는 일이 드뭅니다. 받은 JSON을 한 줄씩 천천히 들여다보는 것만으로도 이번 시간의 큰 절반은 이미 끝난 셈입니다.

## 더 해보기 (선택)

- 같은 JSON 안에서 우리 팀 대시보드에 한 칸 추가하면 좋을 정보 두 가지를 골라, 어느 그래프 옆에 둘지 종이에 스케치해 봅시다.
- 교사 제공 샘플이 아닌 다른 공공 데이터 주소(예: 학교에서 안내해 준 미세먼지 또는 학교 일정 데이터)를 코드의 `SAMPLE_URL`에 넣어 같은 흐름으로 한 값을 꺼내 봅시다.

## 다음 차시로

오늘 우리 팀의 데이터에 바깥 세상의 숫자 한 개가 처음으로 옆자리에 앉았습니다. 그렇다면 지금까지 따로 흩어져 있던 장치, 데이터, 대시보드, AI 기록, 바깥 정보를 모두 하나의 프로젝트로 묶으려면 어디서부터 시작해야 할까요?
