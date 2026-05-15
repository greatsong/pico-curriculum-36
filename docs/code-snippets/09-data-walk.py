# 출처: docs/code-snippets/09-data-walk.py
# 9차시. 우리 반 데이터 산책
# 보드: Raspberry Pi Pico 2 WH
# 확장: Grove Shield for Pico
# 부품/파일: Grove Light Sensor × 1, Grove Sound Sensor × 1
# 포트/입력: Grove A0 (= GP26, 조도), Grove A2 (= GP28, 소음)

from machine import ADC, Pin
import time

light = ADC(Pin(26))                         # A0 포트의 조도 센서
sound = ADC(Pin(28))                         # A2 포트의 소음 센서

# 측정 자리에 도착해서 이 네 줄을 우리 팀 약속대로 채웁니다
TEAM = "A1"                                  # 우리 팀 이름
PLACE = "복도-1층"                           # 우리 팀이 맡은 측정 자리
NOTE = "쉬는시간"                            # 측정한 상황
SAMPLES = 30                                 # 30회 = 30초 동안 측정

print("team,timestamp,place,light,sound,note")   # 다른 팀과 똑같은 머리줄

for i in range(SAMPLES):
    t = i + 1
    light_raw = light.read_u16()
    sound_raw = sound.read_u16()
    print(f"{TEAM},{t},{PLACE},{light_raw},{sound_raw},{NOTE}")
    time.sleep(1)

print(f"# {TEAM} 팀 {PLACE} 측정 끝 — 모든 줄을 공용 CSV에 옮겨 적습니다.")
