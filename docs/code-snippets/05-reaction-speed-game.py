# 출처: docs/code-snippets/05-reaction-speed-game.py
# 5차시. 반응속도 미니게임 — 게임이 데이터가 된다
# 보드: Raspberry Pi Pico 2 WH
# 확장: Grove Shield for Pico
# 부품: Grove Button × 1, WS2813 Mini NeoPixel × 1
# 포트: Grove D18 (= GP18, 버튼 입력), Grove D16 (= GP16, NeoPixel 데이터)

from machine import Pin
from neopixel import NeoPixel
import time
import random

TIMING = (280, 515, 515, 745)                 # WS2813 Mini 전용 신호 타이밍
led = NeoPixel(Pin(16), 1, timing=TIMING)     # GP16에 LED 1개
button = Pin(18, Pin.IN, Pin.PULL_DOWN)       # GP18 버튼 입력, 평소에는 0

ROUNDS = 5                                    # 한 사람당 5번 도전
records = []                                  # 기록을 차곡차곡 모읍니다

print("반응속도 미니게임을 시작합니다.")
print("LED가 초록으로 켜지면 최대한 빨리 버튼을 누르세요.")
print("round,reaction_ms")

for r in range(1, ROUNDS + 1):
    led[0] = (0, 0, 0)                        # 대기 — LED 꺼짐
    led.write()
    time.sleep(random.uniform(1.5, 3.5))      # 1.5~3.5초 사이 무작위로 기다림

    led[0] = (0, 120, 0)                      # 초록 켜짐 — "지금!"
    led.write()
    start = time.ticks_ms()                   # 시작 시각 기록

    while button.value() == 0:                # 버튼이 눌릴 때까지 기다림
        pass

    end = time.ticks_ms()
    reaction = time.ticks_diff(end, start)    # 걸린 시간(밀리초)
    records.append(reaction)
    print(f"{r},{reaction}")

    led[0] = (40, 0, 80)                      # 결과 표시 — 보라
    led.write()
    time.sleep(1)

# 한 사람의 5번 결과 요약
best = min(records)
worst = max(records)
avg = sum(records) // len(records)
print("---")
print(f"best_ms,{best}")
print(f"worst_ms,{worst}")
print(f"avg_ms,{avg}")

led[0] = (0, 0, 0)
led.write()
