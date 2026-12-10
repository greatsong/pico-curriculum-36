---
title: "01차시. 내 책상 무드등: 코드가 색을 바꾼다"
---


## 오늘 만들 것

작은 LED 한 알이 내가 정한 색으로 켜지는 무드등을 만듭니다. 코드 한 줄의 숫자를 바꾸면 책상 위 빛깔이 바로 따라옵니다.

![완성 모습](/images/01-result.gif)

> 📷 *이미지 메모 — 어두운 책상 위에서 WS2813 Mini NeoPixel 한 알이 따뜻한 주황색으로 켜진 모습. 학생 손이 USB 케이블 옆에 살짝 보이게 정면에서 촬영. GIF는 색이 켜졌다가 3초 뒤 꺼지는 한 사이클을 담는다.*

## 오늘의 질문

> 내가 바꾼 숫자가 정말 책상 위의 색을 바꾸는 걸까요?

## 준비물

- Raspberry Pi Pico 2 WH × 1
- Grove Shield for Pico × 1
- WS2813 Mini NeoPixel 모듈 × 1
- Grove 4핀 케이블 × 1
- USB 케이블 × 1

## 연결하기

1. WS2813 Mini NeoPixel 모듈을 Grove 케이블로 Grove Shield의 **D16** 포트에 꽂습니다.
2. Pico 2 WH를 Grove Shield for Pico 위에 끼웠는지 확인합니다.
3. Pico 2 WH를 USB 케이블로 컴퓨터에 연결합니다.

![연결 모습](/images/01-wiring.jpg)

> 📷 *이미지 메모 — Grove Shield for Pico의 'D16' 글자와 Grove 케이블 4핀이 한 화면에 또렷이 보이도록 위에서 비스듬히 촬영. 케이블 다른 쪽 끝의 WS2813 Mini 모듈도 살짝 들어오게 한다. 화면 가장자리에 USB 케이블이 컴퓨터로 이어지는 부분이 보이면 더 좋다.*

## 실행하기

LED를 한 번 켜 보고, LED 부품 파일을 저장한 다음, 무드등을 켜 봅시다.

### 1단계. PIO로 LED 켜 보기

> **왜 PIO로 켜나요?**
> LED는 선 하나로 색 정보를 받습니다. 0과 1은 신호가 켜져 있는 **시간의 길이**로 구분합니다(0은 약 0.25마이크로초, 1은 약 0.9마이크로초). 이렇게 짧은 시간을 정확히 지켜야 LED가 색을 제대로 읽습니다.
>
> Pico 2 WH의 기본 neopixel 모듈은 CPU가 시간을 재며 신호를 만드는데, 이 시간이 조금씩 어긋날 수 있습니다. 그러면 LED가 0을 1로 잘못 읽어 색이 엉키거나 밝기를 낮춰도 아주 밝게 켜집니다.
>
> 그래서 우리는 **PIO**로 신호를 보냅니다. PIO는 Pico 2 WH 안에 있는 작은 하드웨어로, CPU와 따로 정해진 박자에 맞춰 신호를 내보내기 때문에 시간이 어긋나지 않습니다.

Thonny에 아래 코드를 그대로 붙여 넣고 실행해 봅시다. 코드를 다 이해하지 못해도 괜찮습니다.

```python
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
```

LED가 빨강, 초록, 파랑 순서로 1초씩 켜졌다가 꺼집니다. 꺼졌다면 2단계로 넘어갑니다.

**시간이 남으면 해 보기**

- `color(30, 0, 0)`의 `30`을 `5`나 `100`으로 바꿔 봅시다. 밝기가 어떻게 달라지나요?
- `color(30, 0, 0)`을 `color(30, 30, 0)`으로 바꿔 봅시다. 무슨 색이 되나요?
- 코드 읽기: `color()`가 초록, 빨강, 파랑 순서로 숫자를 만드는 이유는 LED가 그 순서로 받기 때문입니다.

### 2단계. 부품 파일 ws2813.py 저장하기

매번 PIO 코드를 쓰지 않도록, PIO 부분을 **부품 파일** 하나로 Pico 2 WH에 저장해 둡니다. 한 번만 저장하면 됩니다.

1. 아래 코드를 펼쳐 복사하고, Thonny의 새 파일에 붙여 넣습니다.
2. [파일]→[다른 이름으로 저장]→**Raspberry Pi Pico**를 고릅니다.
3. 파일 이름은 `ws2813.py`(소문자)로 저장합니다.

<details>
<summary>ws2813.py 코드 펼치기</summary>

```python
# 출처: docs/code-snippets/ws2813.py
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
```

</details>

이제 다른 코드에서는 `from ws2813 import NeoPixel`과 `led = NeoPixel(Pin(16), 1)` 두 줄로 LED를 쓸 수 있습니다.

### 3단계. 내 책상 무드등 켜기

이제 아래 코드를 그대로 실행해 봅시다. 잘 작동하는지 확인하는 게 첫 번째 미션입니다.

```python
# 출처: docs/code-snippets/01-mood-light.py
# 1차시. 내 책상 무드등 — 코드가 색을 바꾼다
# 보드: Raspberry Pi Pico 2 WH
# 확장: Grove Shield for Pico
# 부품: WS2813 Mini NeoPixel × 1
# 포트: Grove D16 (= GP16, 데이터 핀)

from machine import Pin
from ws2813 import NeoPixel
import time

led = NeoPixel(Pin(16), 1)                   # GP16에 LED 1개

# 우리 팀 컬러 — 여기 세 숫자만 바꿔 봅시다 (각 채널 0~255)
TEAM_COLOR = (255, 80, 0)                    # R=255, G=80, B=0  → 따뜻한 주황

led[0] = TEAM_COLOR
led.write()                                  # 색을 LED에 실제로 쏘아 보냅니다
time.sleep(3)                                # 3초 동안 켜 둡니다

led[0] = (0, 0, 0)                           # 모든 채널 0 = 꺼짐
led.write()
```

실행하면 LED가 따뜻한 주황으로 3초 동안 켜졌다가 꺼지는 모습이 보일 것입니다. 만약 안 된다면 "막히면 보기"를 먼저 봅시다.

## 바꿔 보기

1. `TEAM_COLOR = (255, 80, 0)`의 세 숫자를 `(0, 255, 0)`으로 바꿔 봅시다. 어떤 색이 켜지나요?
2. 첫 번째 숫자를 0~255 사이의 다른 값으로 바꿔 봅시다. 같은 빨강이라도 숫자가 작아지면 무엇이 달라지나요?
3. 세 숫자를 우리 팀의 분위기에 맞게 새로 정해 봅시다. 결정한 색에 한 줄짜리 이름을 붙여 봅시다 (예: "조용한 새벽", "도서관 노란불").
4. (선택) `time.sleep(3)`의 `3`을 다른 숫자로 바꾸면 LED가 켜져 있는 시간이 어떻게 바뀌는지 관찰해 봅시다.

## 생각하기

- 색을 세 숫자로 표현한다는 건 어떤 느낌이 드나요? 다른 방식으로 색을 표현할 수도 있을까요?
- 같은 `(255, 80, 0)`도 어두운 책상 위와 햇빛 드는 창가에서는 다른 색처럼 보일 수 있습니다. 그 이유는 무엇일까요?
- 코드의 어떤 부분을 바꾸니 LED가 반응했고, 어떤 부분을 바꾸니 반응하지 않았나요?

## 친구와 공유하기

- 옆 팀에 가서 "우리 팀 컬러"를 30초 안에 소개합니다. 색 이름과 그 색을 고른 이유를 한 문장으로 말해 봅시다.
- 팀별 팀 컬러를 칠판이나 공용 게시판에 모아 적습니다. 우리 반 전체에서 가장 많이 나온 색 계열이 무엇인지 살펴봅시다.

## 저장할 산출물

- 우리 팀 컬러의 R, G, B 세 숫자
- 그 색에 붙인 한 줄짜리 이름과 의미
- LED가 켜진 모습을 찍은 사진 한 장

## 막히면 보기

**문제: LED가 아예 켜지지 않습니다.**
원인일 가능성: Grove 케이블이 끝까지 꽂혀 있지 않거나, D16이 아닌 다른 포트에 꽂혀 있을 수 있습니다.
확인할 것: 케이블에서 "딸깍" 소리가 났는지 다시 한 번 꽂아 보고, Grove Shield for Pico 위에 적힌 글자가 "D16"인지 확인해 봅시다.

**문제: Thonny에 빨간 글씨로 `ImportError: no module named 'ws2813'`이 뜹니다.**
원인일 가능성: Pico 2 WH에 `ws2813.py`를 저장하지 않았거나, 파일 이름이 다를 수 있습니다.
확인할 것: 2단계로 돌아가 파일 이름이 소문자 `ws2813.py`인지, 저장 위치가 **Raspberry Pi Pico**인지 확인해 봅시다.

**문제: 요청한 색과 다른 색이 나오거나 너무 밝습니다.**
원인일 가능성: 부품 파일 `ws2813.py`가 아니라 `neopixel` 모듈로 LED를 켜고 있을 수 있습니다.
확인할 것: 코드 위쪽이 `from ws2813 import NeoPixel`로 되어 있는지 확인해 봅시다.

**문제: 코드를 실행해도 아무 반응이 없고 Thonny에 빨간 글씨가 뜹니다.**
원인일 가능성: 보드가 컴퓨터에 인식되지 않았거나, MicroPython이 아닌 다른 인터프리터로 실행되고 있을 수 있습니다.
확인할 것: Thonny 오른쪽 아래에 "MicroPython (Raspberry Pi Pico)"이 표시되어 있는지 보고, 표시가 다르면 인터프리터를 다시 선택합니다.

**문제: 색이 마지막에 꺼지지 않고 그대로 남아 있습니다.**
원인일 가능성: 마지막 두 줄(`led[0] = (0, 0, 0)`과 `led.write()`)을 빠뜨렸을 수 있습니다.
확인할 것: 코드의 끝 두 줄이 모두 있는지 확인해 봅시다. NeoPixel은 마지막에 받은 색을 기억하기 때문에 "끄기" 명령도 따로 보내 주어야 합니다.

실패해도 괜찮습니다. 이 오류들은 NeoPixel을 처음 다룰 때 거의 모두가 만나는 자국 같은 것입니다.

## 더 해보기 (선택)

- LED가 3초 동안 켜진 뒤 꺼지는 대신, 두 가지 색이 1초씩 번갈아 켜졌다가 꺼지도록 코드를 늘려 봅시다.
- 팀원 각자가 좋아하는 색을 하나씩 정해 모아 보고, 그 색들을 차례로 보여 주는 "우리 팀 색 모음" 무드등을 시도해 봅시다.

## 다음 차시로

오늘 우리는 코드가 책상 위의 색을 직접 바꿀 수 있다는 걸 확인했습니다. 그런데 매번 코드를 다시 실행해야만 색이 바뀐다면 조금 답답하지 않나요? 사용자가 무언가를 눌렀을 때 색이 바뀌게 만들 수는 없을까요?
