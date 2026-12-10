# 출처: docs/code-snippets/01-led-colors.py
# LED 색 차례로 바꾸기
from machine import Pin
from neopixel import NeoPixel
import time

led = NeoPixel(Pin(16), 1, timing=(280, 515, 515, 745))   # Grove D16 (= GP16)에 LED 1개

led[0] = (30, 0, 0)          # 빨강
led.write()
time.sleep(1)                # 1초 기다리기

led[0] = (0, 30, 0)          # 초록
led.write()
time.sleep(1)

led[0] = (0, 0, 30)          # 파랑
led.write()
time.sleep(1)

led[0] = (0, 0, 0)           # 끄기
led.write()
