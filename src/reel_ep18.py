"""EP.18 「퇴근 인사했는데 팀장님이랑 방향이 같을 때」 (약 11초)
0초: 회사 앞, 넵쮜 "들어가세요~!" 꾸벅 + 팀장님 바로 옆에서 같은 방향으로 걷는 중 + 같이 걸은 거리 카운터
→ 천천히 걸어봄(팀장님도 느려짐) → 빨리 걸어봄(팀장님도 빨라짐) → 지하철 승강장 같은 문, 대화 소재 고갈
→ 팀장님 "어... 그럼 들어가~" 되돌아감
→ 반전: 팀장님 차는 회사 주차장에 (어색해서 1.2km 같이 걸어줌)"""
import math, os, sys
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, RED, MNT
from captions import sub, words, pop
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam
from reel_ep4 import boss_bubble
from reel_ep7 import boss, run_pose, bg_subway
from reel_ep8 import boss_happy
from reel_ep17 import my_bubble
from parts_daily import EPN, series_tag, counter_box, bump_at, banner, sweat, run

N = EPN or 18
DUR = 11.0
S2, S3, S4, S5, S6, S7 = 1.9, 3.3, 4.7, 6.3, 7.8, 9.4
NX, NY, NS = 290, 1470, 0.72
BX, BY, BS = 760, 1090, 0.9
EX = ("phones", "noacorn", "nonotes")


def caps(t):
    return (words(t, -2, "퇴근 인사했는데", 540, 290, 74, ORG, -2) +
            words(t, -2, "팀장님이랑 방향이 같을 때", 540, 400, 70, ORG, -2, hl={"방향이": (RED, 1.2)}))


def dist(t):
    """같이 걸은 거리(m)"""
    pts = [(0, 30), (S2, 250), (S3, 600), (S4, 1200), (S5, 1200)]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if t < b:
            return int(va + (vb - va) * (t - a) / (b - a))
    return 1200


def dist_box(t, y=640):
    d = dist(t)
    v = f"{d / 1000:.1f}km" if d >= 1000 else f"{d}m"
    return counter_box("같이 걸은 거리", v, 540, y, 1.0, -3, w=600, lsize=46)


def bg_street(t, speed=300, sign=False):
    """퇴근길 인도 (건물 스크롤)"""
    off = (t * speed) % 360
    s = [f'<rect width="{W}" height="{H}" fill="#F6D9B8"/>',
         f'<circle cx="860" cy="760" r="90" fill="#FFB36B" opacity="0.8"/>']
    for i in range(-1, 5):
        x = i * 360 - off
        h = 420 + (i * 97) % 260
        s.append(f'<rect x="{x:.0f}" y="{1180 - h}" width="300" height="{h}" fill="{("#B9C2CE", "#C9B8A8", "#A8B8C9")[i % 3]}" stroke="{LINE}" stroke-width="7"/>')
        for r in range(int(h // 120)):
            for c in range(3):
                s.append(f'<rect x="{x + 30 + c * 90:.0f}" y="{1180 - h + 40 + r * 120}" width="54" height="64" rx="6" fill="#FFE9A8" stroke="{LINE}" stroke-width="4"/>')
    if sign:
        s.append(f'<rect x="60" y="560" width="380" height="110" rx="14" fill="#2F3346" stroke="{LINE}" stroke-width="8"/>'
                 f'<text x="250" y="635" font-family="{J}" font-size="56" fill="#FFFFFF" text-anchor="middle">(주)도토리</text>')
    s.append(f'<rect x="0" y="1180" width="{W}" height="740" fill="#C9C3B8" stroke="{LINE}" stroke-width="8"/>')
    for i in range(-1, 6):
        x = i * 240 - (t * speed * 1.4) % 240
        s.append(f'<path d="M{x:.0f} 1180 L{x - 120:.0f} 1920" stroke="#B3AC9F" stroke-width="6"/>')
    return "".join(s)


def hedge():
    """앞쪽 화단 (하반신 가림)"""
    bumps = "".join(f'<circle cx="{x}" cy="1560" r="70" fill="#7DBA6A" stroke="{LINE}" stroke-width="7"/>' for x in range(-20, W + 80, 110))
    return bumps + f'<rect x="-20" y="1560" width="{W + 40}" height="400" fill="#7DBA6A" stroke="{LINE}" stroke-width="7"/><rect x="-20" y="1570" width="{W + 40}" height="400" fill="#7DBA6A"/>'


def boss_walk(t, happy=False, phone=False, sw=False, bob_f=3.0):
    y = BY - abs(math.sin(t * math.pi * bob_f)) * 18
    b = (boss_happy(t, BX, y, BS) if happy else boss(t, BX, y, BS, cry=False, stare=False))
    if phone:
        b += f'<g transform="translate({BX - 70} {y + 150}) rotate(-10)"><rect x="-38" y="-62" width="76" height="124" rx="14" fill="#2E3047" stroke="{LINE}" stroke-width="6"/></g>'
    if sw:
        b += sweat(t, BX + 120, y - 120)
    return b


def car(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s:.3f})">'
            f'<path d="M-300 40 L-280 -40 Q-260 -70 -200 -80 L-140 -170 Q-120 -190 -80 -190 L110 -190 Q150 -190 170 -165 L240 -80 Q300 -70 310 -30 L310 40 Z" fill="#E2453C" stroke="{LINE}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="M-120 -90 L-80 -160 L20 -160 L20 -90 Z M50 -90 L50 -160 L120 -160 L180 -90 Z" fill="#BFE0F7" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="-170" cy="50" r="62" fill="#3A3F55" stroke="{LINE}" stroke-width="9"/><circle cx="-170" cy="50" r="24" fill="#B9C2CE"/>'
            f'<circle cx="190" cy="50" r="62" fill="#3A3F55" stroke="{LINE}" stroke-width="9"/><circle cx="190" cy="50" r="24" fill="#B9C2CE"/>'
            f'<rect x="270" y="-50" width="40" height="26" rx="8" fill="#FFE04D" stroke="{LINE}" stroke-width="5"/></g>')


def bg_parking():
    s = [f'<rect width="{W}" height="{H}" fill="#3A3F55"/>',
         f'<rect x="0" y="1180" width="{W}" height="740" fill="#5A6075" stroke="{LINE}" stroke-width="8"/>',
         f'<rect x="300" y="560" width="480" height="110" rx="14" fill="#FFE04D" stroke="{LINE}" stroke-width="8"/>',
         f'<text x="540" y="638" font-family="{J}" font-size="60" fill="{LINE}" text-anchor="middle">회사 주차장 B2</text>']
    for x in (120, 420, 720, 1020):
        s.append(f'<path d="M{x} 1250 L{x - 60} 1900" stroke="#FFFFFF" stroke-width="10"/>')
    for x in (160, 540, 920):
        s.append(f'<circle cx="{x}" cy="760" r="34" fill="#FFF3B0" opacity="0.9"/>')
    return "".join(s)


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 회사 앞 "들어가세요~!" → 같이 걷는 중
        s += [bg_street(t, 140, sign=True), boss_walk(t)]
        bow = 1 if t < 0.9 else 0
        pose, hop = run_pose(t, 2.0)
        if bow:
            ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=EX, head_rot=-14, head_dy=30), NX, NY, NS))
        else:
            ch.append(place(sq(t, eyes="blank", mouth="flat", tail="normal", extras=EX, **pose), NX, NY - hop * 0.4, NS))
        ov.append(hedge())
        top.append(my_bubble(t, -2, "들어가세요~!", 400, 880, 60))
        top.append(boss_bubble(t, 0.7, "어~ 나도 이쪽이야", cps=22, angry=False))
        top.append(dist_box(t, 1760))
    elif t < S3:  # 2. 천천히 → 팀장님도 천천히
        s += [bg_street(t, 60), boss_walk(t, phone=True, bob_f=1.2)]
        ch.append(place(sq(t, eyes="shine", mouth="pout", tail="normal", extras=EX + ("phone",)), NX, NY, NS))
        ov.append(hedge())
        top.append(sub(t, S2 + 0.05, "(천천히 걸어봄)", 290, 900, 66, MNT, -3))
        top.append(sub(t, S2 + 0.6, "(팀장님도 천천히)", 720, 760, 56, MNT, 3))
        top.append(dist_box(t, 1760))
    elif t < S4:  # 3. 빨리 → 팀장님도 빨리
        pose, hop = run_pose(t, 4.5)
        s += [bg_street(t, 700), boss_walk(t, sw=True, bob_f=6)]
        ch.append(place(sq(t, eyes="angry", mouth="pout", tail="puff", extras=EX + ("speed",), **pose), NX, NY - hop * 0.6, NS))
        ov.append(hedge())
        top.append(sub(t, S3 + 0.05, "(빨리 걸어봄)", 290, 900, 66, MNT, -3))
        top.append(sub(t, S3 + 0.5, "(팀장님도 빨리)", 740, 760, 58, MNT, 3))
        top.append(dist_box(t, 1760))
    elif t < S5:  # 4. 지하철 승강장, 같은 문, 대화 고갈
        s += [bg_subway(0), boss(t, BX, BY, BS, cry=False, stare=False), sweat(t, BX + 120, BY - 120)]
        ch.append(place(sq(t, eyes="blank", mouth="flat", tail="droop", extras=EX + ("tear",)), NX, NY, NS))
        top.append(sub(t, S4 + 0.1, "(대화 소재 고갈)", 540, 900, 76, MNT, -3))
        top.append(sub(t, S4 + 0.6, ". . .", 540, 1660, 110, "#FFFFFF", 0))
        top.append(dist_box(t, 1800))
    elif t < S6:  # 5. 팀장님 "어... 그럼 들어가~" 되돌아감
        s += [bg_subway(0)]
        p = ease((t - S5 - 0.6) / 0.8)
        s.append(boss_happy(t, BX + p * 500, BY - abs(math.sin(t * 9)) * 14 * (p > 0), BS))
        ch.append(place(sq(t, eyes="shine", mouth="omega", tail="normal", extras=EX + ("question",), head_rot=12 * p), NX, NY, NS))
        top.append(boss_bubble(t, S5, "어... 그럼 들어가~", cps=20, angry=False))
        top.append(sub(t, S5 + 0.8, "(왔던 길로 감)", 760, 1660, 66, MNT, 3))
    elif t < S7:  # 6. 반전 직전: 회사 주차장
        s.append(bg_parking())
        s.append(car(540, 1330, 1.1))
        top.append(sub(t, S6 + 0.1, "(그 시각 회사 주차장)", 540, 900, 70, "#FFFFFF", -3))
        top.append(f'<g transform="translate(540 1600) scale({pop(t, S6 + 0.6):.3f})"><rect x="-150" y="-50" width="300" height="100" rx="30" fill="#FFFFFF" stroke="#22201C" stroke-width="8"/>'
                   f'<text x="0" y="20" font-family="{J}" font-size="56" fill="{LINE}" text-anchor="middle">팀장님 차</text></g>' if t > S6 + 0.6 else "")
    else:  # 7. 반전 한 컷
        s += [bg_street(0, 0, sign=False)]
        s.append(boss_happy(t, BX, BY, BS) + sweat(t, BX + 120, BY - 120))
        ch.append(place(sq(t, eyes="shine", mouth="grin", tail="wag", extras=EX + ("sparkle",)), NX, NY, NS))
        ov.append(hedge())
        top.append(sub(t, S7 + 0.05, "(큭...)", 800, 830, 70, MNT, 6))
        top.append(banner(t, S7 + 0.25, "팀장님은 차 타고 다님", size=86))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(N))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, N, "commute", (1.5, 2.9, 4.2, 5.8, 7.4, 8.9, 10.5), DUR)
