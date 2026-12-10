# 출처: docs/code-snippets/01-led-one.py
# LED 하나 켜기
from machine import Pin
from neopixel import NeoPixel

led = NeoPixel(Pin(16), 1, timing=(280, 515, 515, 745))   # Grove D16 (= GP16)에 LED 1개

led[0] = (30, 0, 0)          # 빨강으로
led.write()                  # 켜기
