# 출처: docs/code-snippets/16-read-ai-code.py
# 16차시. AI 코드 읽기 훈련
# 환경: Raspberry Pi Pico 2 WH (MicroPython)
# 확장: Grove Shield for Pico
# 부품: Grove Light Sensor × 1, WS2813 Mini NeoPixel × 1
# 포트: Grove A0 (= GP26, 조도 센서), Grove D16 (= GP16, NeoPixel 데이터)
# 용도: 이 코드는 "AI가 만든 예시 코드"로 사용 — 학생이 한 줄씩
#       읽고 모르는 줄에 표시하며 주석을 다는 자료다.

from machine import ADC, Pin
from neopixel import NeoPixel
import time

TIMING = (280, 515, 515, 745)
light = ADC(Pin(26))
led = NeoPixel(Pin(16), 1, timing=TIMING)

samples = []

for _ in range(10):
    raw = light.read_u16()
    samples.append(raw)
    time.sleep(0.2)

avg = sum(samples) // len(samples)
print("avg =", avg)

if avg < 25000:
    led[0] = (40, 0, 40)
else:
    led[0] = (0, 40, 40)
led.write()

time.sleep(2)
led[0] = (0, 0, 0)
led.write()
