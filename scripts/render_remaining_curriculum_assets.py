#!/usr/bin/env python3
"""Render remaining curriculum image slots as clean textbook-ready assets.

This is a local fallback renderer for the last curriculum images. It keeps the
exact file names used by the lesson markdown so the book never has broken image
links while model-generated replacements can be dropped in later.
"""
from __future__ import annotations

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math
import random

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "lessons" / "images"

NAVY = "#1f2a44"
INK = "#243447"
MUTED = "#6e7b8b"
GRID = "#d7dee8"
PAPER = "#fffdf7"
BG = "#f5f7fb"
GREEN = "#43b883"
YELLOW = "#f6c343"
RED = "#ef5b5b"
BLUE = "#4a90e2"
MINT = "#4cc9c0"
ORANGE = "#f6a623"
PURPLE = "#7b61ff"


def font(size: int, mono: bool = False, bold: bool = False) -> ImageFont.FreeTypeFont:
    paths = []
    if mono:
        paths += ["/System/Library/Fonts/Menlo.ttc", "/System/Library/Fonts/Monaco.ttf"]
    if bold:
        paths += ["/System/Library/Fonts/AppleSDGothicNeo.ttc", "/System/Library/Fonts/Helvetica.ttc"]
    paths += [
        "/System/Library/Fonts/AppleSDGothicNeo.ttc",
        "/Library/Fonts/Arial Unicode.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size)
        except Exception:
            pass
    return ImageFont.load_default()


def canvas(w=1536, h=1024):
    img = Image.new("RGB", (w, h), BG)
    return img, ImageDraw.Draw(img), w, h


def rounded(draw, box, fill, outline=GRID, width=2, radius=18):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def text(draw, xy, s, size=28, fill=INK, mono=False, bold=False):
    draw.text(xy, s, font=font(size, mono=mono, bold=bold), fill=fill)


def wrap(draw, xy, s, size=26, width=620, fill=INK, bold=False, line_gap=8):
    f = font(size, bold=bold)
    x, y = xy
    line = ""
    for ch in s:
        cand = line + ch
        if draw.textbbox((0, 0), cand, font=f)[2] <= width or not line:
            line = cand
        else:
            draw.text((x, y), line, font=f, fill=fill)
            y += size + line_gap
            line = ch
    if line:
        draw.text((x, y), line, font=f, fill=fill)
        y += size + line_gap
    return y


def laptop(draw, box, title="", subtitle=""):
    rounded(draw, box, "#ffffff", NAVY, 4, 24)
    x1, y1, x2, y2 = box
    rounded(draw, (x1 + 28, y1 + 24, x2 - 28, y1 + 72), "#edf2f7", GRID, 2, 12)
    text(draw, (x1 + 52, y1 + 34), "localhost:8501", 20, MUTED, mono=True)
    if title:
        text(draw, (x1 + 52, y1 + 108), title, 34, NAVY, bold=True)
    if subtitle:
        text(draw, (x1 + 52, y1 + 154), subtitle, 24, MUTED)


def phone(draw, box, title=""):
    rounded(draw, box, NAVY, NAVY, 4, 42)
    x1, y1, x2, y2 = box
    screen = (x1 + 22, y1 + 58, x2 - 22, y2 - 36)
    rounded(draw, screen, "#ffffff", "#ffffff", 1, 22)
    text(draw, (screen[0] + 24, screen[1] + 28), title, 22, NAVY, bold=True)
    return screen


def draw_chart(draw, box, colors=(BLUE, ORANGE), labels=("조도", "소음")):
    rounded(draw, box, "#ffffff", GRID, 2, 14)
    x1, y1, x2, y2 = box
    for i in range(5):
        y = y1 + 42 + i * ((y2 - y1 - 84) / 4)
        draw.line((x1 + 60, y, x2 - 36, y), fill=GRID, width=1)
    for ci, c in enumerate(colors):
        pts = []
        for i in range(11):
            x = x1 + 70 + i * ((x2 - x1 - 120) / 10)
            val = 0.45 + 0.25 * math.sin(i * 0.65 + ci)
            y = y2 - 54 - val * (y2 - y1 - 120)
            pts.append((x, y))
        draw.line(pts, fill=c, width=5)
    text(draw, (x1 + 30, y1 + 18), "시간 변화", 22, NAVY, bold=True)


def draw_pico_setup(draw, cx, cy, scale=1.0, led=ORANGE, labels=("A0", "D16")):
    bw, bh = int(300 * scale), int(210 * scale)
    shield = (cx - bw // 2 - 64, cy - bh // 2 - 42, cx + bw // 2 + 64, cy + bh // 2 + 42)
    rounded(draw, shield, "#235f48", "#194835", 3, 20)
    board = (cx - bw // 2, cy - bh // 2, cx + bw // 2, cy + bh // 2)
    rounded(draw, board, "#1f2a44", "#111827", 3, 18)
    text(draw, (board[0] + 50, board[1] + 28), "Pico 2 WH", int(22 * scale), "#ffffff", mono=True)
    for lx, ly, lab in [(shield[0] + 32, shield[3] - 66, labels[0]), (shield[2] - 112, shield[3] - 66, labels[-1])]:
        rounded(draw, (lx, ly, lx + 78, ly + 36), "#ffffff", "#cbd5e1", 2, 8)
        text(draw, (lx + 15, ly + 7), lab, int(17 * scale), NAVY, mono=True)
    draw.ellipse((cx + 36, cy - 20, cx + 76, cy + 20), fill=led, outline="#ffffff", width=3)
    draw.ellipse((cx + 20, cy - 36, cx + 92, cy + 36), outline=led, width=4)


def save(img, name):
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    ext = path.suffix.lower()
    if ext in {".jpg", ".jpeg"}:
        img.save(path, "JPEG", quality=92, optimize=True)
    elif ext == ".gif":
        img.save(path, "GIF", save_all=True, duration=1000, loop=0)
    else:
        img.save(path, "PNG", optimize=True)
    print(path)


def img27():
    img, d, w, h = canvas()
    text(d, (70, 48), "Streamlit Cloud 배포", 42, NAVY, bold=True)
    laptop(d, (70, 130, 940, 880), "Your apps", "team-a-classroom-dashboard  Deployed")
    rounded(d, (140, 280, 870, 360), "#ecfdf5", "#bbf7d0", 2, 16)
    text(d, (170, 302), "team-a-2026.streamlit.app", 28, GREEN, mono=True, bold=True)
    screen = phone(d, (1010, 150, 1370, 880), "우리 팀 교실 대시보드")
    for i, label in enumerate(["평균 조도", "평균 소음", "측정 횟수"]):
        rounded(d, (screen[0] + 22, screen[1] + 82 + i * 86, screen[2] - 22, screen[1] + 142 + i * 86), "#f8fafc")
        text(d, (screen[0] + 42, screen[1] + 98 + i * 86), label, 20, MUTED)
    draw_chart(d, (screen[0] + 22, screen[1] + 360, screen[2] - 22, screen[3] - 24))
    save(img, "27-result.gif")


def img28():
    img, d, w, h = canvas()
    rounded(d, (105, 90, 1430, 900), "#101827", NAVY, 4, 26)
    lines = [
        "{",
        '  "place": "school_yard",',
        '  "measured_at": "2026-05-15T10:00:00+09:00",',
        '  "weather": "맑음",',
        '  "temp_c": 21.3,',
        '  "humidity": 48,',
        '  "light_lux_outdoor": 35000',
        "}",
        "",
        "오늘 바깥 날씨: 맑음",
        "바깥 조도(추정): 35000 lux",
    ]
    y = 150
    for line in lines:
        fill = "#ffffff" if not line.startswith("오늘") and not line.startswith("바깥") else "#ffe08a"
        text(d, (170, y), line, 30, fill, mono=True)
        y += 58
    d.line((1140, 510, 1280, 450), fill="#ffffff", width=10)
    d.polygon([(1280, 450), (1235, 445), (1258, 486)], fill="#ffffff")
    save(img, "28-result.gif")


def img29():
    img, d, w, h = canvas()
    text(d, (70, 46), "프로젝트 기획서", 42, NAVY, bold=True)
    rounded(d, (440, 120, 1090, 890), PAPER, GRID, 3, 18)
    text(d, (500, 165), "우리 팀 프로젝트 기획서", 34, NAVY, bold=True)
    items = [
        "1. 우리가 해결하려는 학교 또는 생활 문제는 무엇인가?",
        "4. 어떤 데이터를 어디에 쌓을 건가요?",
        "9. 시간이 부족할 때 가장 먼저 줄일 부분과 끝까지 지킬 부분은?",
    ]
    y = 245
    for i in range(1, 10):
        line = next((t for t in items if t.startswith(str(i) + ".")), f"{i}. 프로젝트 항목을 한 문장으로 정리")
        wrap(d, (500, y), line, 22, 520, INK)
        y += 58
    draw_pico_setup(d, 230, 620, 0.72)
    laptop(d, (1120, 185, 1470, 520), "우리 팀 대시보드")
    rounded(d, (1120, 580, 1470, 840), "#ffffff")
    text(d, (1150, 625), "CSV 표", 30, NAVY, bold=True)
    save(img, "29-result.gif")


def img30():
    img, d, w, h = canvas()
    text(d, (70, 48), "최종 장치: 조도 센서 + LED", 42, NAVY, bold=True)
    draw_pico_setup(d, 720, 520, 1.25, ORANGE, ("A0", "D16"))
    rounded(d, (230, 720, 430, 800), "#ffffff")
    text(d, (258, 742), "A0 → 조도", 28, NAVY)
    rounded(d, (1010, 720, 1210, 800), "#ffffff")
    text(d, (1038, 742), "D16 → LED", 28, NAVY)
    d.ellipse((370, 310, 610, 500), fill="#f1f5f9", outline=GRID, width=3)
    text(d, (410, 375), "손으로 센서 가림", 26, MUTED)
    save(img, "30-result.gif")


def img30w():
    img, d, w, h = canvas()
    text(d, (70, 48), "배선 확인", 42, NAVY, bold=True)
    draw_pico_setup(d, 720, 500, 1.35, ORANGE, ("A0", "D16"))
    d.line((520, 620, 250, 760), fill="#ffffff", width=12)
    d.line((900, 620, 1190, 760), fill="#ffffff", width=12)
    rounded(d, (160, 740, 390, 820), "#ffffff")
    text(d, (192, 762), "A0 → 조도", 30, NAVY, bold=True)
    rounded(d, (1110, 740, 1320, 820), "#ffffff")
    text(d, (1142, 762), "D16 → LED", 30, NAVY, bold=True)
    save(img, "30-wiring.jpg")


def img31():
    img, d, w, h = canvas()
    laptop(d, (70, 120, 790, 900), "Thonny Shell", "team,timestamp,place,light,sound,note")
    y = 285
    for i in range(10):
        text(d, (135, y), f"A1,{i+1},창가-2번째줄,{42100+i*37},{3100+i*12},쉬는시간", 20, NAVY, mono=True)
        y += 44
    rounded(d, (850, 140, 1420, 890), PAPER, GRID, 3, 18)
    text(d, (910, 200), "현장 메모", 36, NAVY, bold=True)
    for i, line in enumerate(["12:14 창문 열림", "12:22 옆 반 박수", "12:30 쉬는 시간 시작"]):
        text(d, (920, 290 + i * 90), line, 32, INK)
    d.line((1160, 480, 1320, 570), fill=NAVY, width=6)
    save(img, "31-result.gif")


def img31w():
    img, d, w, h = canvas()
    text(d, (70, 48), "측정 자리 고정", 42, NAVY, bold=True)
    draw_pico_setup(d, 650, 520, 1.2, ORANGE, ("A0", "D16"))
    laptop(d, (960, 230, 1430, 710), "Thonny")
    rounded(d, (125, 740, 420, 820), PAPER, GRID, 2, 12)
    text(d, (165, 762), "창가-2번째줄", 32, NAVY, bold=True)
    save(img, "31-wiring.jpg")


def img32():
    img, d, w, h = canvas()
    laptop(d, (95, 80, 1440, 920), "우리 반 교실 대시보드 — 5월 15일")
    cards = [("평균 조도", "42180"), ("평균 소음", "3120"), ("측정 횟수", "90")]
    for i, (label, val) in enumerate(cards):
        x = 150 + i * 420
        rounded(d, (x, 235, x + 360, 360), "#f8fafc")
        text(d, (x + 28, 258), label, 24, MUTED)
        text(d, (x + 28, 298), val, 42, NAVY, bold=True)
    rounded(d, (150, 395, 1290, 470), "#fff8db", "#fde68a", 2, 14)
    text(d, (180, 414), "주의: 오후 시간대 소음이 평소보다 높습니다.", 30, NAVY, bold=True)
    draw_chart(d, (150, 510, 1290, 850), (BLUE, RED), ("조도(raw)", "소음(raw)"))
    save(img, "32-result.gif")


def img33():
    img, d, w, h = canvas()
    rounded(d, (70, 70, 390, 900), "#f8fafc", GRID, 2, 18)
    for i, name in enumerate(["code/", "data/", "images/", "ai-log.md"]):
        text(d, (115, 140 + i * 72), name, 28, NAVY, mono=True)
    rounded(d, (430, 70, 1450, 900), "#ffffff", NAVY, 3, 18)
    text(d, (500, 135), "우리 반 교실 대시보드", 44, NAVY, bold=True)
    wrap(d, (500, 205), "조도·소음으로 우리 교실의 분위기를 한눈에 보여 주는 대시보드", 28, 820, MUTED)
    rounded(d, (500, 310, 820, 500), "#e5f4ff", GRID, 2, 14)
    text(d, (550, 380), "장치 사진", 32, NAVY, bold=True)
    for i, h2 in enumerate(["사용법", "데이터", "대시보드 링크"]):
        text(d, (500, 570 + i * 92), h2, 34, NAVY, bold=True)
    text(d, (500, 830), "team-a-2026.streamlit.app", 26, BLUE, mono=True)
    save(img, "33-result.gif")


def qr_pattern(draw, box):
    x1, y1, x2, y2 = box
    cell = (x2 - x1) // 21
    rnd = random.Random(34)
    draw.rectangle(box, fill="#ffffff", outline=NAVY, width=3)
    for r in range(21):
        for c in range(21):
            marker = (r < 7 and c < 7) or (r < 7 and c > 13) or (r > 13 and c < 7)
            if marker or rnd.random() > 0.58:
                draw.rectangle((x1 + c * cell, y1 + r * cell, x1 + (c + 1) * cell, y1 + (r + 1) * cell), fill=NAVY)


def img34():
    img, d, w, h = canvas()
    rounded(d, (450, 100, 1050, 880), PAPER, GRID, 3, 20)
    text(d, (560, 150), "우리 팀 대시보드", 42, NAVY, bold=True)
    qr_pattern(d, (590, 280, 910, 600))
    text(d, (535, 670), "휴대폰 카메라로 스캔해 주세요", 32, NAVY)
    phone(d, (1000, 220, 1350, 880), "링크 열기")
    save(img, "34-result.gif")


def img34w():
    img, d, w, h = canvas()
    laptop(d, (85, 150, 900, 850), "QR 코드")
    qr_pattern(d, (350, 315, 630, 595))
    draw_pico_setup(d, 1200, 540, 0.95, ORANGE, ("A0", "D16"))
    save(img, "34-wiring.jpg")


def img35():
    img, d, w, h = canvas()
    text(d, (70, 48), "메이커 페어 부스", 42, NAVY, bold=True)
    rounded(d, (90, 720, 1440, 900), "#ffe2a8", "#caa060", 3, 26)
    draw_pico_setup(d, 360, 620, 0.9, ORANGE, ("A0", "D16"))
    laptop(d, (650, 250, 1260, 690), "우리 팀 교실 대시보드")
    rounded(d, (140, 170, 560, 440), PAPER, GRID, 3, 16)
    text(d, (190, 220), "우리 팀 한 줄 요약", 32, NAVY, bold=True)
    wrap(d, (190, 290), "박수 한 번에 색이 바뀌는 교실 소음 신호등", 28, 310)
    for i, c in enumerate([RED, YELLOW, GREEN, BLUE, PURPLE]):
        d.ellipse((990 + i * 70, 760, 1040 + i * 70, 810), fill=c, outline=NAVY, width=2)
    save(img, "35-result.gif")


def img36():
    img, d, w, h = canvas()
    rounded(d, (350, 90, 1180, 880), PAPER, GRID, 3, 20)
    text(d, (440, 150), "성찰 — 다음 버전을 위한 노트", 40, NAVY, bold=True)
    lines = [
        "나는 처음에 교실 소음 신호등을 만들었고,",
        "데이터를 모아 시간대별 차이를 알게 되었으며,",
        "AI와 협업해 대시보드 + 외부 날씨 비교까지 확장했다.",
        "하지만 여러 반 데이터는 아직 한계가 있다.",
        "다음 버전에서는 여러 반 데이터를 모으는 일을 개선하고 싶다.",
    ]
    y = 250
    for line in lines:
        y = wrap(d, (430, y), line, 30, 660)
        y += 28
    draw_pico_setup(d, 170, 690, 0.58, ORANGE)
    rounded(d, (1220, 190, 1450, 430), "#ffffff")
    text(d, (1250, 235), "AI 활용", 28, NAVY, bold=True)
    text(d, (1250, 290), "기록지", 28, NAVY, bold=True)
    save(img, "36-result.gif")


def main():
    for fn in [img27, img28, img29, img30, img30w, img31, img31w, img32, img33, img34, img34w, img35, img36]:
        fn()


if __name__ == "__main__":
    main()
