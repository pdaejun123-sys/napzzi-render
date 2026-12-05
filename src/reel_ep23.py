"""EP.19 후보 3 「옆자리 선배가 갑자기 짐 쌀 때」 (약 11초)
0초: 옆자리 선배가 책상 짐을 상자에 담는 중 + 상자 개수 카운터, 넵쮜 화들짝
→ 상자 3개 "(퇴사...?)" → 넵쮜 몰래 롤링 편지 쓰며 눈물 → 선배 화분까지 챙김 → 넵쮜 울며 "선배... 그동안 감사했습니다!"
→ 반전: 선배 "나 휴가 2주인데? 책상 정리 중" → '선배 휴가 2주'"""
import math, os, sys
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, RED, MNT
from captions import sub, words, pop
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam
from reel_ep2 import bg_office
from reel_ep7 import boss
from reel_ep8 import boss_happy
from reel_ep12 import head
from reel_ep14b import desk_front
from reel_ep17 import my_bubble
from parts_daily import EPN, series_tag, counter_box, bump_at, banner, sweat, run

N = EPN or 21
DUR = 11.0
S2, S3, S4, S5, S6, S7 = 1.9, 3.3, 4.7, 6.2, 7.6, 9.3
EX = ("phones", "noacorn", "nonotes")
BOXES = [(0, 1), (1.0, 2), (S2 + 0.5, 3), (S4 + 0.4, 4)]
SX, SY = 780, 1150     # 선배 위치


def caps(t):
    return (words(t, -2, "옆자리 선배가", 540, 290, 78, ORG, -2) +
            words(t, -2, "갑자기 짐 쌀 때", 540, 400, 80, ORG, -2, hl={"짐": (RED, 1.3)}))


def boxes(t):
    return max(n for a, n in BOXES if t >= a) if t >= 0 else 1


def box_count(t, y=1780):
    return counter_box("짐 상자", f"{boxes(t)}개", 330, y, bump_at(t, [a for a, _ in BOXES if a > 0]), -3, w=380)


def tears_box(t, n, y=1780):
    return counter_box("넵쮜 눈물", f"{n}방울", 790, y, 1.0, 3, w=470, vcol="#3A6FD8", lsize=40, vsize=70)


def senior(t, mood="flat", x=SX, y=SY):
    """선배 (갈색 머리 동료)"""
    return head(x, y, 0.9, mood, "#6B4A3A")


def box(x, y, s=1.0, label=""):
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><rect x="-120" y="-90" width="240" height="160" fill="#D9A066" stroke="{LINE}" stroke-width="7"/>'
            f'<path d="M-120 -90 L-90 -130 L90 -130 L120 -90" fill="#C88E55" stroke="{LINE}" stroke-width="6"/>'
            f'<rect x="-50" y="-60" width="40" height="70" fill="#FFFFFF" stroke="{LINE}" stroke-width="4"/>'
            f'<rect x="0" y="-70" width="60" height="50" fill="#9FC8F0" stroke="{LINE}" stroke-width="4"/>'
            + (f'<text x="0" y="40" font-family="{J}" font-size="34" fill="{LINE}" text-anchor="middle">{label}</text>' if label else "") + '</g>')


def plant(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><path d="M-50 0 L50 0 L40 90 L-40 90 Z" fill="#C8633C" stroke="{LINE}" stroke-width="6"/>'
            + "".join(f'<ellipse cx="{dx}" cy="{-40 - abs(dx) * 0.3:.0f}" rx="22" ry="46" fill="#7DBA6A" stroke="{LINE}" stroke-width="5" transform="rotate({dx * 0.6:.0f} {dx} {-40 - abs(dx) * 0.3:.0f})"/>' for dx in (-40, 0, 40)) + '</g>')


def letter(x, y, s=1.0, rot=-4):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s:.3f})"><rect x="-140" y="-100" width="280" height="200" rx="10" fill="#FFF0F4" stroke="{LINE}" stroke-width="6"/>'
            f'<text x="0" y="-40" font-family="{J}" font-size="34" fill="{RED}" text-anchor="middle">선배에게</text>'
            + "".join(f'<path d="M-100 {k * 34} H{100 - k * 20}" stroke="#C9A2B0" stroke-width="7" stroke-linecap="round"/>' for k in range(3)) + '</g>')


def calendar_card(t, t0):
    s = pop(t, t0)
    if s <= 0:
        return ""
    days = "".join(f'<rect x="{180 + (d % 7) * 104}" y="{900 + (d // 7) * 96}" width="92" height="84" rx="8" fill="{"#FFD6E0" if 3 <= d <= 16 else "#F4F5F7"}" stroke="{LINE}" stroke-width="3"/>'
                   f'<text x="{226 + (d % 7) * 104}" y="{955 + (d // 7) * 96}" font-family="{J}" font-size="34" fill="{LINE}" text-anchor="middle">{d + 1}</text>' for d in range(28))
    return (f'<g transform="translate(540 1100) scale({s:.3f}) translate(-540 -1100)">'
            f'<rect x="140" y="660" width="800" height="900" rx="20" fill="#FFFFFF" stroke="{LINE}" stroke-width="10"/>'
            f'<text x="540" y="760" font-family="{J}" font-size="56" fill="{LINE}" text-anchor="middle">팀 일정표 12월</text>'
            f'<text x="540" y="840" font-family="{J}" font-size="48" fill="{RED}" text-anchor="middle">선배 휴가 (4일~17일)</text>{days}</g>')


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    pack = abs(math.sin(t * 5))
    if t < S2:  # 1. 선배 짐 싸는 중, 넵쮜 화들짝
        s += [bg_office(), senior(t)]
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX, mo=0.4, eye_s=1.3, head_rot=12, head_dx=20), 260, 1640, 0.78))
        ov.append(desk_front())
        ov.append(box(780, 1430 - 30 * pack, 1.0))
        top.append(box_count(t))
    elif t < S3:  # 2. 상자 3개 "(퇴사...?)"
        s += [bg_office(), senior(t), box(560, 1300, 0.7)]
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=EX + ("tear",), head_rot=12), 260, 1640, 0.78))
        ov.append(desk_front())
        ov.append(box(800, 1430, 1.0))
        top.append(sub(t, S2 + 0.3, "(설마 퇴사...?)", 300, 1000, 70, MNT, -4, shake=2))
        top.append(box_count(t)); top.append(tears_box(t, 3))
    elif t < S4:  # 3. 몰래 편지 쓰며 눈물
        s += [bg_office(), senior(t)]
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=EX + ("tear",), up_r=0.4 + 0.2 * abs(math.sin(t * 18))), 260, 1640, 0.78))
        ov.append(desk_front())
        ov.append(box(800, 1430, 1.0))
        ov.append(letter(420, 1470, 0.9))
        top.append(sub(t, S3 + 0.2, "(몰래 편지)", 300, 1000, 70, MNT, -4))
        top.append(box_count(t)); top.append(tears_box(t, 12))
    elif t < S5:  # 4. 화분까지 챙김
        s += [bg_office(), senior(t), plant(SX + 160, SY + 160, 1.0)]
        ch.append(place(sq(t, eyes="spiral", mouth="sad", tail="droop", extras=EX + ("tear",)), 260, 1640, 0.78))
        ov.append(desk_front())
        ov.append(box(780, 1430, 1.0))
        top.append(sub(t, S4 + 0.3, "(화분까지...)", 760, 940, 68, MNT, 4))
        top.append(box_count(t)); top.append(tears_box(t, 31))
    elif t < S6:  # 5. "선배... 그동안 감사했습니다!"
        s += [bg_office(), senior(t, "stare")]
        ch.append(place(sq(t, eyes="sad", mouth="o", tail="droop", extras=EX + ("tear",), mo=0.6, up_l=0.8, up_r=0.8), 300, 1640, 0.78))
        ov.append(desk_front())
        ov.append(letter(520, 1380, 0.9, 6))
        top.append(my_bubble(t, S5 + 0.1, "선배... 그동안 감사했어요!", 480, 950, 50))
        top.append(tears_box(t, 58))
    elif t < S7:  # 6. 반전: 선배 "나 휴가 2주인데?"
        s.append(bg_office())
        top.append(calendar_card(t, S6 + 0.4))
        top.append(sub(t, S6, "선배: 나 휴가 2주인데?", 540, 1670 if t > S6 + 0.4 else 1000, 64, YEL, -2))
    else:  # 7. 반전 한 컷
        s += [bg_office(), senior(t, "happy"), boss_happy(t, 560, 1180, 0.65)]
        ch.append(place(sq(t, eyes="blank", mouth="o", tail="droop", extras=EX + ("tear",), mo=0.4), 260, 1640, 0.78))
        ov.append(desk_front())
        ov.append(letter(420, 1470, 0.9))
        top.append(sub(t, S7 + 0.05, "(큭) 편지는 받을게", 760, 880, 58, YEL, 4))
        top.append(banner(t, S7 + 0.25, "선배 휴가 2주"))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(N))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, N, "leave", (1.3, 2.9, 4.2, 5.6, 7.0, 8.8, 10.5), DUR)
