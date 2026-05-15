# 출처: docs/code-snippets/30-device-and-code.py
# 30차시. 장치 제작과 손코딩 정리 — 조도 + NeoPixel 결합 예시
# 보드/환경: Raspberry Pi Pico 2 WH (MicroPython), Thonny
# 확장: Grove Shield for Pico
# 부품/파일: Grove Light Sensor × 1, WS2813 Mini NeoPixel × 1
# 포트/입력: Grove A0 (= GP26, 조도), Grove D16 (= GP16, NeoPixel 데이터)

from machine import ADC, Pin
from neopixel import NeoPixel
import time

# --- 우리 팀이 정한 값 ---------------------------------------------------
TEAM = "A1"                                  # 우리 팀 이름
DARK_LEVEL = 20000                           # 이 값보다 어두우면 "어두움"으로 본다
BRIGHT_LEVEL = 45000                         # 이 값보다 밝으면 "충분히 밝다"고 본다
COLOR_DARK = (255, 80, 0)                    # 어두울 때 색 (따뜻한 주황)
COLOR_MIDDLE = (180, 180, 80)                # 중간 밝기일 때 색
COLOR_BRIGHT = (0, 0, 0)                     # 충분히 밝으면 꺼진다

# --- 센서와 LED 준비 -----------------------------------------------------
light = ADC(Pin(26))                         # A0 포트의 조도 센서
TIMING = (280, 515, 515, 745)                # WS2813 Mini 전용 신호 타이밍
led = NeoPixel(Pin(16), 1, timing=TIMING)    # GP16에 LED 1개


def pick_color(value):
    """조도값을 받아 세 가지 색 중 하나를 돌려준다."""
    if value < DARK_LEVEL:
        return COLOR_DARK
    elif value < BRIGHT_LEVEL:
        return COLOR_MIDDLE
    else:
        return COLOR_BRIGHT


# --- 메인 반복 ----------------------------------------------------------
print(f"team={TEAM} | DARK<{DARK_LEVEL} | BRIGHT>{BRIGHT_LEVEL}")

while True:
    raw = light.read_u16()                   # 0~65535 사이의 조도 원본값
    color = pick_color(raw)
    led[0] = color
    led.write()
    print(f"light={raw} color={color}")
    time.sleep(1)
