# 출처: docs/code-snippets/pio_led_practice.py
# PIO로 LED 직접 켜 보기 (부품 파일 없이 이 코드 하나로 실행)
# 보드: Raspberry Pi Pico 2 WH
# 포트: Grove D16 (= GP16, WS2813 Mini NeoPixel × 1)
import array, time
import rp2
from machine import Pin

# 1) PIO 프로그램: 1비트를 10박자로 나눠 보낸다
#    1이면 7박자 켜짐 + 3박자 꺼짐, 0이면 2박자 켜짐 + 8박자 꺼짐
@rp2.asm_pio(sideset_init=rp2.PIO.OUT_LOW, out_shiftdir=rp2.PIO.SHIFT_LEFT,
             autopull=True, pull_thresh=24)
def ws2813():
    wrap_target()
    label("bitloop")
    out(x, 1).side(0)[2]
    jmp(not_x, "do_zero").side(1)[1]
    jmp("bitloop").side(1)[4]
    label("do_zero")
    nop().side(0)[4]
    wrap()

# 2) PIO 시작: 1초에 800만 박자(= 1비트 0.00000125초)
sm = rp2.StateMachine(8, ws2813, freq=8_000_000, sideset_base=Pin(16))
sm.active(1)

# 3) 색 하나 = 24비트 숫자. LED는 초록, 빨강, 파랑 순서로 받는다
def color(r, g, b):
    return (g << 16) | (r << 8) | b

N = 1                        # LED 개수
leds = array.array("I", [0] * N)

# 4) 빨강 -> 초록 -> 파랑 순서로 켜기
for c in (color(30, 0, 0), color(0, 30, 0), color(0, 0, 30)):
    for i in range(N):
        leds[i] = c
        sm.put(leds, 8)      # 숫자 1개를 PIO에 넘기면 PIO가 박자에 맞춰 내보낸다
        time.sleep(1)        # 1초 동안 켜 두기

# 5) 끄기
for i in range(N):
    leds[i] = 0
sm.put(leds, 8)
print("끝! 30을 5나 100으로 바꿔 밝기가 어떻게 달라지는지 보세요.")
