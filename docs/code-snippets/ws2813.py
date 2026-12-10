# ws2813.py - 피코 2 W용 LED 줄(WS2813, WS2812) 부품 파일
#
# 피코에 이 파일을 한 번 저장해 두면, 다른 코드에서
#     from ws2813 import NeoPixel
#     np = NeoPixel(Pin(16), 10)
# 처럼 불러 쓴다. 쓰는 법(np[0] = (30, 0, 0), np.fill(...), np.write())은 neopixel과 같다.
#
# 왜 이 파일을 쓰나요?
#   LED 줄은 0과 1을 '신호가 켜져 있는 시간'으로 구분한다(0은 약 0.25마이크로초, 1은 약 0.9마이크로초).
#   피코 2 W의 기본 neopixel 모듈은 CPU가 이 시간을 재며 신호를 만드는데, 시간이 조금씩 어긋나
#   LED가 0을 1로 잘못 읽는다. 그러면 색이 엉키고 밝기를 낮춰도 아주 밝게 켜진다.
#   이 파일은 PIO로 신호를 보낸다. PIO는 피코 안에 있는 작은 하드웨어로, CPU와 따로
#   정해진 박자에 맞춰 신호를 내보내기 때문에 시간이 어긋나지 않는다.

import array
import time
import rp2
from machine import Pin


# PIO 프로그램: 1비트를 10박자로 나눈다(800kHz면 한 박자 0.125마이크로초).
#   1을 보낼 때: 7박자 켜짐 + 3박자 꺼짐
#   0을 보낼 때: 2박자 켜짐 + 8박자 꺼짐
@rp2.asm_pio(sideset_init=rp2.PIO.OUT_LOW, out_shiftdir=rp2.PIO.SHIFT_LEFT,
             autopull=True, pull_thresh=24)
def _ws2813():
    wrap_target()
    label("bitloop")
    out(x, 1).side(0)[2]
    jmp(not_x, "do_zero").side(1)[1]
    jmp("bitloop").side(1)[4]
    label("do_zero")
    nop().side(0)[4]
    wrap()


class NeoPixel:
    """neopixel.NeoPixel과 같은 쓰임새의 LED 줄."""

    def __init__(self, pin, n, sm=None, **kw):
        if not isinstance(pin, Pin):
            pin = Pin(pin)
        self.n = n
        self.buf = array.array("I", [0] * n)
        self.sm = None
        err = None
        # 8번(피코 2 W에만 있는 세 번째 PIO)을 먼저 쓴다. 와이파이 칩과 겹치지 않는다.
        for sid in ((sm,) if sm is not None else (8, 0)):
            try:
                self.sm = rp2.StateMachine(sid, _ws2813, freq=8_000_000, sideset_base=pin)
                self.sm.active(1)
                break
            except Exception as e:
                err = e
        if self.sm is None:
            raise err

    def __len__(self):
        return self.n

    def __setitem__(self, i, color):
        r, g, b = color[0], color[1], color[2]
        self.buf[i] = (g << 16) | (r << 8) | b      # LED는 초록, 빨강, 파랑 순서로 받는다

    def __getitem__(self, i):
        v = self.buf[i]
        return ((v >> 8) & 255, (v >> 16) & 255, v & 255)

    def fill(self, color):
        for i in range(self.n):
            self[i] = color

    def write(self):
        self.sm.put(self.buf, 8)
        time.sleep_us(500)      # 쉬는 시간이 있어야 LED가 '여기까지'로 알아듣고 색을 바꾼다
