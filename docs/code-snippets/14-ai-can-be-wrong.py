# 출처: docs/code-snippets/14-ai-can-be-wrong.py
# 14차시. AI는 어떻게 도와주고 어떻게 틀릴까?
# 보드: Raspberry Pi Pico 2 WH
# 확장: Grove Shield for Pico
# 부품: Grove Light Sensor × 1, WS2813 Mini NeoPixel × 1
# 포트: Grove A0 (= GP26, 조도 센서), Grove D16 (= GP16, NeoPixel 데이터)
#
# 이 코드는 학생이 'AI가 만들었다고 가정한 코드'다.
# 차시 본문의 'AI 설명'에는 일부러 틀린 부분이 섞여 있으므로,
# 학생은 실행 결과와 설명을 대조하며 어디가 틀렸는지 찾는다.

from machine import ADC, Pin
from neopixel import NeoPixel
import time

TIMING = (280, 515, 515, 745)
light = ADC(Pin(26))
led = NeoPixel(Pin(16), 1, timing=TIMING)

DARK = 20000                                 # 이 값보다 작으면 어두움으로 본다
BRIGHT = 50000                               # 이 값보다 크면 밝음으로 본다

for _ in range(20):
    raw = light.read_u16()
    if raw < DARK:
        led[0] = (0, 0, 80)                  # 어두움 → 파랑
    elif raw > BRIGHT:
        led[0] = (80, 80, 0)                 # 밝음 → 노랑
    else:
        led[0] = (0, 60, 0)                  # 보통 → 초록
    led.write()
    print(f"raw={raw}")
    time.sleep(0.5)

led[0] = (0, 0, 0)
led.write()
