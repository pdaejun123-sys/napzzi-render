"""EP.25 자동 편 「자판기 음료가 걸려서 안 떨어질 때」 (약 11초)
0초: 복도 자판기, 방금 산 캔이 칸 끝에 대롱대롱 + '넣은 돈 1,000원' 카운터, 넵쮜 충격
→ 톡톡 두드림 → "하나 더 사면 밀린대서" 2,000원 → 또 걸림 → 3,000원 또 걸림 → 4,000원
→ 팀장님 "넵쮜 뭐 해?" "넵! 목말라서요!" → 팀장님이 옆구리 쾅!
→ 반전(노래 6.35초): 4캔 와르르 → 팀장님 "(큭) 다들 하나씩~" → '내 돈으로 팀장님이 쏨'"""
import math, os, sys
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, RED, MNT
from captions import sub, words, pop
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam
from reel_ep4 import boss_bubble
from reel_ep7 import boss
from reel_ep8 import boss_happy
from reel_ep17 import my_bubble
from parts_daily import EPN, series_tag, counter_box, bump_at, banner, sweat, run

N = EPN or 25
DUR = 11.0
S2, S3, S4, S5, S6, S7 = 1.3, 2.4, 3.5, 4.6, 5.6, 6.35  # S7 = 노래(All I Want for Christmas Is You) 6.35초
EX = ("phones", "noacorn", "nonotes")
BUY = [0.0, S3 + 0.1, S4 + 0.1, S5 + 0.05]  # 1,000원씩 넣은 시각
CANS = ["#E2453C", "#3A6FD8", "#F2A93B", "#4CAF6A"]


def caps(t):
    return (words(t, -2, "자판기 음료가", 540, 290, 78, ORG, -2) +
            words(t, -2, "걸려서 안 떨어질 때", 540, 400, 76, ORG, -2, hl={"걸려서": (RED, 1.25)}))


def money(t):
    n = sum(1 for b in BUY if t >= b)
    return counter_box("넣은 돈", f"{n},000원", 540, 1780, bump_at(t, BUY), -3, w=560)


def can(x, y, col, rot=0, s=1.0):
    return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({rot:.1f}) scale({s:.2f})">'
            f'<rect x="-24" y="-42" width="48" height="84" rx="10" fill="{col}" stroke="{LINE}" stroke-width="5"/>'
            f'<rect x="-24" y="-10" width="48" height="20" fill="#FFFFFF" opacity="0.8"/>'
            f'<rect x="-16" y="-50" width="32" height="10" rx="4" fill="#C9CED6" stroke="{LINE}" stroke-width="4"/></g>')


def vm(x, y, s=1.0, stuck=1, dropped=0, dx=0.0, wob=0.0):
    """자판기. stuck = 칸 끝에 걸린 캔 수, dropped = 꺼내는 곳에 떨어진 캔 수"""
    out = [f'<rect x="0" y="0" width="420" height="900" rx="24" fill="#D8463E" stroke="{LINE}" stroke-width="10"/>',
           f'<rect x="30" y="24" width="360" height="56" rx="14" fill="#FFFFFF" stroke="{LINE}" stroke-width="6"/>',
           f'<text x="210" y="66" font-family="{J}" font-size="40" fill="{LINE}" text-anchor="middle">음료</text>',
           f'<rect x="30" y="100" width="260" height="580" rx="10" fill="#E8F3FA" stroke="{LINE}" stroke-width="7"/>']
    for r, sy in enumerate((260, 430)):
        out.append(f'<path d="M30 {sy} H290" stroke="{LINE}" stroke-width="6"/>')
        for i in range(4):
            out.append(can(66 + i * 62, sy - 50, CANS[(i + r) % 4]))
    sy = 600
    out.append(f'<path d="M30 {sy} H290" stroke="{LINE}" stroke-width="6"/>')
    for i in range(4):
        if i < stuck and not dropped:  # 칸 끝에 대롱대롱 (앞으로 기울어짐)
            out.append(can(66 + i * 62, sy + 12, CANS[i], 28 + wob * (1 if i % 2 else -1)))
        elif i >= stuck:
            out.append(can(66 + i * 62, sy - 50, CANS[(i + 2) % 4]))
    # 오른쪽 패널: 동전 투입구, 버튼
    out.append(f'<rect x="312" y="140" width="80" height="120" rx="10" fill="#2F3346" stroke="{LINE}" stroke-width="5"/>'
               f'<rect x="346" y="160" width="12" height="44" rx="5" fill="#9AA0AA"/>')
    for k in range(4):
        out.append(f'<circle cx="352" cy="{320 + k * 70}" r="22" fill="#FFE14D" stroke="{LINE}" stroke-width="5"/>')
    # 꺼내는 곳
    out.append(f'<rect x="40" y="730" width="340" height="120" rx="14" fill="#2F3346" stroke="{LINE}" stroke-width="7"/>')
    for i in range(dropped):
        out.append(can(100 + i * 70, 800, CANS[i], 90 + (i % 2) * 14 - 7))
    out.append(f'<path d="M40 760 H380" stroke="#8C93A0" stroke-width="6" opacity="0.7"/>')
    return f'<g transform="translate({x + dx:.1f} {y}) scale({s:.3f})">{"".join(out)}</g>'


def bg_hall():
    return (f'<rect width="{W}" height="{H}" fill="#EDE7DA"/>'
            f'<rect x="0" y="1440" width="{W}" height="480" fill="#C9C0AE"/>'
            f'<path d="M0 1440 H{W}" stroke="{LINE}" stroke-width="7"/>'
            f'<rect x="70" y="620" width="260" height="170" rx="10" fill="#CFE6F5" stroke="{LINE}" stroke-width="7"/>'
            f'<path d="M200 620 V790 M70 705 H330" stroke="{LINE}" stroke-width="5"/>')


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 캔이 걸림
        s += [bg_hall(), vm(600, 560, 1.0, stuck=1, wob=math.sin(t * 9) * 4)]
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX, mo=0.5, eye_s=1.25), 290, 1640, 0.8))
        top.append(sub(t, 0.25, "덜컹", 760, 1260, 76, YEL, 6, shake=4, until=1.0))
        top.append(sub(t, 0.6, "(안 떨어짐)", 300, 1000, 64, MNT, -4))
        top.append(money(t))
    elif t < S3:  # 2. 톡톡 두드리기
        tap = math.sin(t * 34)
        s += [bg_hall(), vm(600, 560, 1.0, stuck=1, dx=tap * 5, wob=tap * 6)]
        ch.append(place(sq(t, eyes="angry", mouth="pout", tail="puff", extras=EX, up_r=0.5 + 0.35 * abs(tap)), 260, 1640, 0.8, 4))
        top.append(sub(t, S2 + 0.05, "톡톡톡", 420, 980, 90, YEL, -5, shake=3))
        top.append(money(t))
    elif t < S4:  # 3. 하나 더 사면 밀린대서 → 2,000원, 또 걸림
        st = 1 if t < S3 + 0.45 else 2
        s += [bg_hall(), vm(600, 560, 1.0, stuck=st)]
        ch.append(place(sq(t, eyes="cool", mouth="grin", tail="wag", extras=EX + ("sparkle",), up_r=0.9), 290, 1640, 0.8))
        top.append(sub(t, S3 + 0.05, "(하나 더 사면 밀린대서)", 540, 510, 58, MNT, -3))
        if st == 2:
            top.append(sub(t, S3 + 0.45, "또 걸림", 790, 1250, 70, RED, 5, shake=3))
        top.append(money(t))
    elif t < S5:  # 4. 3,000원 세 번째도 걸림
        s += [bg_hall(), vm(600, 560, 1.0, stuck=3 if t > S4 + 0.35 else 2, wob=math.sin(t * 9) * 4)]
        ch.append(place(sq(t, eyes="spiral", mouth="sad", tail="droop", extras=EX + ("tear",)), 290, 1640, 0.8))
        if t > S4 + 0.35:
            top.append(sub(t, S4 + 0.35, "또또 걸림", 790, 1250, 70, RED, 5, shake=4))
        top.append(sub(t, S4 + 0.1, "(오기)", 300, 1000, 66, MNT, -4))
        top.append(money(t))
    elif t < S6:  # 5. 4,000원 + 팀장님 등장
        s += [bg_hall(), vm(690, 640, 0.82, stuck=4), boss(t, 500, 1070, 0.7, cry=False, stare=True)]
        ch.append(place(sq(t, eyes="shock", mouth="grin", tail="puff", extras=EX, eye_s=1.2), 210, 1660, 0.7))
        top.append(sweat(t, 250, 1060, 0.8, 2))
        top.append(boss_bubble(t, S5, "넵쮜 뭐 해?", cps=22, angry=False))
        top.append(my_bubble(t, S5 + 0.4, "넵! 목말라서요!", 360, 880, 54))
        top.append(money(t))
    elif t < S7:  # 6. 팀장님이 옆구리 쾅!
        k = max(0.0, 1 - (t - S6 - 0.15) / 0.5) if t > S6 + 0.15 else 0
        sh = math.sin(t * 70) * 14 * k
        s += [bg_hall(), vm(690, 640, 0.82, stuck=4, dx=sh, wob=sh), boss(t, 560, 1070, 0.7, cry=False, stare=True)]
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX, mo=0.6, eye_s=1.3), 210, 1660, 0.7))
        if t > S6 + 0.15:
            top.append(sub(t, S6 + 0.15, "쾅!", 720, 1080, 120, YEL, -8, shake=8))
        top.append(money(t))
    else:  # 7. 반전 한 컷: 와르르 → 팀장님이 나눠 줌
        s += [bg_hall(), vm(690, 640, 0.82, stuck=4, dropped=4), boss_happy(t, 560, 1070, 0.7)]
        s.append("".join(can(470 + i * 56, 1230, CANS[i + 1], -8 + i * 8, 1.1) for i in range(3)))
        ch.append(place(sq(t, eyes="blank", mouth="o", tail="droop", extras=EX + ("tear",), mo=0.4), 210, 1660, 0.7))
        top.append(sub(t, S7 + 0.0, "와르르", 860, 1560, 70, YEL, 5, shake=3, until=S7 + 1.0))
        top.append(boss_bubble(t, S7 + 0.2, "(큭) 다들 하나씩~", cps=26, angry=False))
        top.append(banner(t, S7 + 0.5, "내 돈으로 팀장님이 쏨", size=80))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(N))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, N, "vending", (0.8, 1.9, 3.1, 4.2, 5.3, 6.1, 8.5), DUR)
