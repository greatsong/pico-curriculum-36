# 출처: docs/code-snippets/31-collect-and-upload.py
# 31차시. 데이터 수집과 클라우드 업로드 — 30분 CSV 측정
# 보드/환경: Raspberry Pi Pico 2 WH (MicroPython), Thonny
# 확장: Grove Shield for Pico
# 부품/파일: Grove Light Sensor × 1, Grove Sound Sensor × 1 (팀별로 조정)
# 포트/입력: Grove A0 (= GP26, 조도), Grove A2 (= GP28, 소음)
#
# 콘솔에 1초 간격으로 CSV 한 줄씩 출력한다.
# 30분(1800초)이 지나면 자동으로 멈추고, 학생이 콘솔 출력을 복사해 .csv로 저장한다.

from machine import ADC, Pin
import time

light = ADC(Pin(26))                         # A0 포트의 조도 센서
sound = ADC(Pin(28))                         # A2 포트의 소음 센서

# 우리 팀 정보 — 측정 시작 전에 세 줄을 우리 팀에 맞게 바꿉니다
TEAM = "A1"                                  # 우리 팀 이름
PLACE = "창가-2번째줄"                       # 측정 자리 (띄어쓰기 대신 -)
NOTE = "5교시-맑음"                          # 그날의 메모

DURATION_SEC = 1800                          # 총 측정 시간 (30분)
INTERVAL_SEC = 1                             # 한 줄 간격

print("team,timestamp,place,light,sound,note")   # CSV 머리줄

start = time.ticks_ms()
t = 0

while t < DURATION_SEC:
    light_raw = light.read_u16()
    sound_raw = sound.read_u16()
    print(f"{TEAM},{t},{PLACE},{light_raw},{sound_raw},{NOTE}")
    time.sleep(INTERVAL_SEC)
    t = time.ticks_diff(time.ticks_ms(), start) // 1000

print(f"# 측정 종료. 총 {t}초 동안 수집했습니다.")
print("# 위의 줄을 모두 복사해 team_collect.csv 로 저장합시다.")
