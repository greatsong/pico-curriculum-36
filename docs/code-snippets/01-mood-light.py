# 출처: docs/code-snippets/01-mood-light.py
# 1차시. 내 책상 무드등 — 코드가 색을 바꾼다
# 보드: Raspberry Pi Pico 2 WH
# 확장: Grove Shield for Pico
# 부품: WS2813 Mini NeoPixel × 1
# 포트: Grove D16 (= GP16, 데이터 핀)

from machine import Pin
from neopixel import NeoPixel
import time

TIMING = (280, 515, 515, 745)                # WS2813 Mini 전용 신호 타이밍
led = NeoPixel(Pin(16), 1, timing=TIMING)    # GP16에 LED 1개

# 우리 팀 컬러 — 여기 세 숫자만 바꿔 봅시다 (각 채널 0~255)
TEAM_COLOR = (255, 80, 0)                    # R=255, G=80, B=0  → 따뜻한 주황

led[0] = TEAM_COLOR
led.write()                                  # 색을 LED에 실제로 쏘아 보냅니다
time.sleep(3)                                # 3초 동안 켜 둡니다

led[0] = (0, 0, 0)                           # 모든 채널 0 = 꺼짐
led.write()
