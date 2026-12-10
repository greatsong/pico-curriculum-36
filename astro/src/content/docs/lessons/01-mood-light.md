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

### 1단계. LED 부품 파일 넣기 (한 번만)

LED를 켜는 파일 `ws2813.py`를 Pico 2 WH에 넣어 둡니다. **둘 중 쉬운 방법 하나만** 하면 됩니다. 내용은 읽지 않아도 괜찮습니다.

**방법 1. 복사해서 저장하기**

1. 아래 코드를 펼쳐 [복사] 버튼을 누르고, Thonny 새 파일에 붙여 넣습니다.
2. [파일] → [다른 이름으로 저장] → **Raspberry Pi Pico** → 이름은 `ws2813.py`

<details>
<summary>ws2813.py 코드 펼치기</summary>

```python
# 출처: docs/code-snippets/ws2813.py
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
```

</details>

**방법 2. 내려받아 업로드하기**

1. 아래 **ws2813.py 내려받기**를 누릅니다.
2. Thonny에서 [보기] → [파일]을 켭니다. 왼쪽 위 칸(내 컴퓨터)에서 내려받은 `ws2813.py`를 찾아 **마우스 오른쪽 클릭 → [/에 업로드]** 를 누릅니다.

<a href="/pico-curriculum-36/ws2813.py" download="ws2813.py" style="display:inline-block;padding:0.5rem 1.1rem;border-radius:0.5rem;background:var(--sl-color-text-accent);color:var(--sl-color-text-invert);font-weight:700;text-decoration:none;">⬇ ws2813.py 내려받기</a>

왼쪽 아래 Raspberry Pi Pico 칸에 `ws2813.py`가 보이면 끝입니다.

> **왜 이 파일을 쓰나요?**
> LED는 아주 짧은 신호를 정확한 박자로 받아야 색을 제대로 냅니다. Pico 2 WH의 기본 neopixel은 이 박자가 조금씩 어긋나 색이 엉키거나 너무 밝게 켜질 수 있습니다. 이 파일은 Pico 2 WH 속 PIO라는 장치로 박자를 정확히 맞춰 줍니다.

### 2단계. LED 하나 켜기

새 파일을 열고 아래 코드를 실행해 봅시다.

```python
# 출처: docs/code-snippets/01-led-one.py
# LED 하나 켜기
from machine import Pin
from ws2813 import NeoPixel

led = NeoPixel(Pin(16), 1)   # Grove D16 (= GP16)에 LED 1개

led[0] = (30, 0, 0)          # 빨강으로
led.write()                  # 켜기
```

- `led[0]`은 첫 번째 LED입니다. 0번부터 셉니다.
- `(30, 0, 0)`은 빨강, 초록, 파랑의 밝기입니다. 0부터 255까지 쓸 수 있습니다.
- 색을 정한 뒤 `led.write()`를 해야 켜집니다.

`(30, 0, 0)`을 `(0, 30, 0)`이나 `(30, 30, 0)`으로 바꿔 봅시다. 무슨 색이 켜지나요?

### 3단계. 색 차례로 바꾸기

LED가 빨강, 초록, 파랑 순서로 1초씩 켜졌다가 꺼집니다.

```python
# 출처: docs/code-snippets/01-led-colors.py
# LED 색 차례로 바꾸기
from machine import Pin
from ws2813 import NeoPixel
import time

led = NeoPixel(Pin(16), 1)   # Grove D16 (= GP16)에 LED 1개

led[0] = (30, 0, 0)          # 빨강
led.write()
time.sleep(1)                # 1초 기다리기

led[0] = (0, 30, 0)          # 초록
led.write()
time.sleep(1)

led[0] = (0, 0, 30)          # 파랑
led.write()
time.sleep(1)

led[0] = (0, 0, 0)           # 끄기
led.write()
```

### 4단계. 내 책상 무드등 켜기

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
확인할 것: 1단계로 돌아가 파일 이름이 소문자 `ws2813.py`인지, 저장 위치가 **Raspberry Pi Pico**인지 확인해 봅시다.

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
