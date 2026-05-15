# 출처: docs/code-snippets/04-classroom-noise-light.py
# 4차시. 교실 소음 신호등 — 기준값은 누가 정할까?
# 보드: Raspberry Pi Pico 2 WH
# 확장: Grove Shield for Pico
# 부품: Grove Sound Sensor × 1, WS2813 Mini NeoPixel × 1
# 포트: Grove A1 (= GP27, 소리 센서), Grove D16 (= GP16, NeoPixel 데이터)

from machine import ADC, Pin
from neopixel import NeoPixel
import time

TIMING = (280, 515, 515, 745)                 # WS2813 Mini 전용 신호 타이밍
led = NeoPixel(Pin(16), 1, timing=TIMING)     # GP16에 LED 1개
sound = ADC(Pin(27))                          # A1 포트의 소리 센서, GP27

# 우리 팀이 정한 기준값 — 직접 듣고 측정해 보며 정해 봅시다
QUIET_MAX = 20000                             # 이 값보다 작으면 "조용함"
LOUD_MIN = 40000                              # 이 값보다 크면 "시끄러움"
# 두 값 사이는 "보통"

# 1초 동안 여러 번 측정해서 가장 큰 값으로 판단합니다
SAMPLES = 50                                  # 1초에 약 50번 측정
SAMPLE_GAP = 0.02                             # 한 번 측정 사이 간격

COLOR_QUIET = (0, 120, 0)                     # 조용함   → 초록
COLOR_OK = (200, 160, 0)                      # 보통     → 노랑
COLOR_LOUD = (200, 0, 0)                      # 시끄러움 → 빨강

print("교실 소음 신호등을 시작합니다. 1초 동안 가장 큰 소리값으로 판단합니다.")
print("count,loudest,state")

count = 0
while True:
    loudest = 0
    for _ in range(SAMPLES):
        v = sound.read_u16()                  # 0~65535 사이의 값
        if v > loudest:
            loudest = v
        time.sleep(SAMPLE_GAP)

    if loudest < QUIET_MAX:
        state = "quiet"
        led[0] = COLOR_QUIET
    elif loudest > LOUD_MIN:
        state = "loud"
        led[0] = COLOR_LOUD
    else:
        state = "ok"
        led[0] = COLOR_OK
    led.write()
    count += 1
    print(f"{count},{loudest},{state}")
