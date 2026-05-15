# 출처: docs/code-snippets/02-button-emotion-light.py
# 2차시. 버튼 감정등 — 사용자가 입력하면 장치가 반응한다
# 보드: Raspberry Pi Pico 2 WH
# 확장: Grove Shield for Pico
# 부품: Grove Button × 1, WS2813 Mini NeoPixel × 1
# 포트: Grove D18 (= GP18, 버튼 입력), Grove D16 (= GP16, NeoPixel 데이터)

from machine import Pin
from neopixel import NeoPixel
import time

TIMING = (280, 515, 515, 745)                 # WS2813 Mini 전용 신호 타이밍
led = NeoPixel(Pin(16), 1, timing=TIMING)     # GP16에 LED 1개
button = Pin(18, Pin.IN, Pin.PULL_DOWN)       # GP18 버튼 입력, 평소에는 0

# 감정 팔레트 — 세 가지 색에 각자 의미를 붙여 봅시다 (R, G, B: 0~255)
MOOD_CALM = (0, 80, 120)                      # 차분함  → 푸른 빛
MOOD_HAPPY = (255, 180, 0)                    # 신남    → 따뜻한 노랑
MOOD_ANGRY = (200, 0, 0)                      # 화남    → 빨강

moods = [MOOD_CALM, MOOD_HAPPY, MOOD_ANGRY]   # 누를 때마다 차례로 바뀝니다
index = 0                                     # 지금 보여 줄 색의 자리

led[0] = moods[index]                         # 첫 색을 먼저 켜 둡니다
led.write()

print("버튼을 누르면 다음 감정 색으로 바뀝니다. 멈추려면 정지 버튼을 누르세요.")

while True:
    if button.value() == 1:                   # 버튼이 눌렸으면 1
        index = (index + 1) % len(moods)      # 다음 자리로, 끝이면 처음으로
        led[0] = moods[index]
        led.write()
        print("감정 바뀜 →", moods[index])
        time.sleep(0.3)                       # 한 번 누름이 여러 번으로 세지지 않게
    time.sleep(0.02)                          # 너무 빠른 반복을 잠깐 쉬어 줍니다
