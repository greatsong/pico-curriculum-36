# 출처: docs/code-snippets/03-light-reactive-lamp.py
# 3차시. 빛 반응 책상등 — 센서값이 조건을 만든다
# 보드: Raspberry Pi Pico 2 WH
# 확장: Grove Shield for Pico
# 부품: Grove Light Sensor × 1, WS2813 Mini NeoPixel × 1
# 포트: Grove A0 (= GP26, 조도 센서), Grove D16 (= GP16, NeoPixel 데이터)

from machine import ADC, Pin
from neopixel import NeoPixel
import time

TIMING = (280, 515, 515, 745)                 # WS2813 Mini 전용 신호 타이밍
led = NeoPixel(Pin(16), 1, timing=TIMING)     # GP16에 LED 1개
light = ADC(Pin(26))                          # A0 포트의 조도 센서, GP26

# 우리가 정한 기준값 — 손으로 가리고 창가에 두며 직접 정해 봅시다
DARK_MAX = 15000                              # 이 값보다 작으면 "어두움"
BRIGHT_MIN = 45000                            # 이 값보다 크면 "밝음"
# 두 값 사이는 "보통"

# 상태별 색
COLOR_DARK = (255, 80, 0)                     # 어두움 → 따뜻한 주황 (책상등 켠다)
COLOR_OK = (40, 40, 60)                       # 보통   → 흐린 파랑
COLOR_BRIGHT = (0, 0, 0)                      # 밝음   → 끔

print("조도 센서값을 읽어 색을 바꿉니다. 손으로 가리거나 창가에 둬 봅시다.")
print("count,light_raw,state")

count = 0
while True:
    raw = light.read_u16()                    # 0~65535 사이의 값
    if raw < DARK_MAX:
        state = "dark"
        led[0] = COLOR_DARK
    elif raw > BRIGHT_MIN:
        state = "bright"
        led[0] = COLOR_BRIGHT
    else:
        state = "ok"
        led[0] = COLOR_OK
    led.write()
    count += 1
    print(f"{count},{raw},{state}")
    time.sleep(0.5)
