# ws2813.py - LED 줄을 켜는 부품 파일 (피코에 한 번만 저장해 두세요)
import array, time, rp2

# PIO가 LED에 신호를 보내는 방법 (여기는 몰라도 괜찮아요)
@rp2.asm_pio(sideset_init=rp2.PIO.OUT_LOW, out_shiftdir=rp2.PIO.SHIFT_LEFT, autopull=True, pull_thresh=24)
def _signal():
    label("next")
    out(x, 1).side(0)[2]
    jmp(not_x, "zero").side(1)[1]
    jmp("next").side(1)[4]
    label("zero")
    nop().side(0)[4]

class NeoPixel:
    def __init__(self, pin, n):
        self.n = n
        self.colors = array.array("I", [0] * n)
        self.sm = rp2.StateMachine(8, _signal, freq=8_000_000, sideset_base=pin)
        self.sm.active(1)

    def __setitem__(self, i, color):        # np[0] = (30, 0, 0)
        r, g, b = color
        self.colors[i] = g << 16 | r << 8 | b

    def fill(self, color):                  # np.fill((0, 0, 30))
        for i in range(self.n):
            self[i] = color

    def write(self):                        # np.write()
        self.sm.put(self.colors, 8)
        time.sleep_us(500)
