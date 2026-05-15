# 출처: docs/code-snippets/07-stacked-data.py
# 7차시. 한 순간의 값과 쌓인 데이터
# 보드: Raspberry Pi Pico 2 WH
# 확장: Grove Shield for Pico
# 부품: Grove Light Sensor × 1
# 포트: Grove A0 (= GP26, 아날로그 입력)

from machine import ADC, Pin
import time

light = ADC(Pin(26))                         # A0 포트의 조도 센서

print("측정을 시작합니다. 30초 동안 1초마다 한 번 기록합니다.")
print("count,seconds,light_raw")             # CSV 머리줄

for i in range(30):
    raw = light.read_u16()                   # 0~65535 사이의 값
    print(f"{i+1},{i+1},{raw}")              # 회차, 경과 초, 측정값
    time.sleep(1)

print("측정이 끝났습니다.")
