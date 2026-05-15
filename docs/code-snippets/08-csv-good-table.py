# 출처: docs/code-snippets/08-csv-good-table.py
# 8차시. CSV와 좋은 데이터 표
# 보드: Raspberry Pi Pico 2 WH
# 확장: Grove Shield for Pico
# 부품/파일: Grove Light Sensor × 1, Grove Sound Sensor × 1
# 포트/입력: Grove A0 (= GP26, 조도), Grove A2 (= GP28, 소음)

from machine import ADC, Pin
import time

light = ADC(Pin(26))                         # A0 포트의 조도 센서
sound = ADC(Pin(28))                         # A2 포트의 소음 센서

# 우리 팀 정보 — 측정 전에 여기 세 줄을 우리 팀에 맞게 바꿉니다
TEAM = "A1"                                  # 우리 팀 이름
PLACE = "창가-2번째줄"                       # 측정 자리 (띄어쓰기 대신 - 사용)
NOTE = "맑음-점심직후"                       # 그날의 메모 (한 단어 정도)

print("team,timestamp,place,light,sound,note")   # CSV 머리줄

for i in range(20):
    t = i + 1                                # 1초 단위 경과 시간
    light_raw = light.read_u16()
    sound_raw = sound.read_u16()
    print(f"{TEAM},{t},{PLACE},{light_raw},{sound_raw},{NOTE}")
    time.sleep(1)

print("# 측정이 끝났습니다. 위의 줄을 모두 복사해 .csv 파일로 저장합시다.")
