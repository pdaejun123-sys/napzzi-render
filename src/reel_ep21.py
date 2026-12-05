"""EP.19 후보 1 「조용한 회의 중에 배에서 꼬르륵 소리 날 때」 (약 11초)
0초: 조용한 회의, 넵쮜 배에서 '꼬르르륵~' + 꼬르륵 횟수 카운터 + 11:52
→ 흠흠! 기침으로 덮기 → 의자 끼이익으로 덮기 → 볼펜 딱딱딱 → 팀장님 "방금 무슨 소리지?" "넵! 제 볼펜이요!"
→ 반전: TV에 회의록 자동 기록 — 꼬르륵까지 전부 적혀 있음 → '회의록에 박제됨'"""
import math, os, sys
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, RED, MNT
from captions import sub, words, pop
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam
from reel_ep4 import boss_bubble
from reel_ep7 import boss, clock
from reel_ep8 import boss_happy
from reel_ep12 import head
from reel_ep17 import my_bubble
from parts_daily import EPN, series_tag, counter_box, bump_at, banner, sweat, run

N = EPN or 19
DUR = 11.0
S2, S3, S4, S5, S6, S7 = 1.8, 2.9, 3.9, 5.0, 6.5, 8.0  # S7 = 노래(Hamster wheel) 8.0초 터지는 순간
NX, NY, NS = 290, 1560, 0.78
EX = ("phones", "noacorn", "nonotes")
GURGLE = [0.15, 2.3, 3.4, 4.1, 4.5, 5.4]


def caps(t):
    return (words(t, -2, "조용한 회의 중에", 540, 290, 74, ORG, -2) +
            words(t, -2, "배에서 꼬르륵 소리 날 때", 540, 400, 70, ORG, -2, hl={"꼬르륵": (RED, 1.2)}))


def gcount(t):
    n = sum(1 for g in GURGLE if t >= g)
    return counter_box("꼬르륵", f"{n}회", 790, 1700, bump_at(t, GURGLE), 4, w=380)


def tv(lines=None):
    """회의실 TV: 기본은 실적 장표, lines가 있으면 회의록 화면"""
    out = [f'<rect x="420" y="560" width="600" height="380" rx="16" fill="#2E3047" stroke="{LINE}" stroke-width="9"/>',
           f'<rect x="442" y="582" width="556" height="336" fill="#FFFFFF"/>']
    if lines is None:
        out.append(f'<text x="466" y="636" font-family="{J}" font-size="38" fill="{LINE}">4분기 실적 보고</text><path d="M466 652 H970" stroke="#3A6FD8" stroke-width="5"/>')
        for i, (h, c) in enumerate([(70, "#9AA6B8"), (110, "#9AA6B8"), (150, "#3A6FD8"), (190, "#E2453C")]):
            out.append(f'<rect x="{520 + i * 110}" y="{890 - h}" width="64" height="{h}" fill="{c}" stroke="{LINE}" stroke-width="4"/>')
    return "".join(out)


def bg_room():
    return (f'<rect width="{W}" height="{H}" fill="#E9ECEF"/>'
            f'<rect x="0" y="1180" width="{W}" height="740" fill="#C7CCD2"/>'
            f'<rect x="80" y="860" width="230" height="160" rx="10" fill="#D9E6D2" stroke="{LINE}" stroke-width="7"/>'
            f'<path d="M100 1000 Q195 860 290 1000" fill="#9BD07A" stroke="{LINE}" stroke-width="5"/>')


def table_front():
    return (f'<rect x="-20" y="1480" width="{W + 40}" height="70" rx="12" fill="#C9A27A" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="20" y="1550" width="{W - 40}" height="380" fill="#B58B62" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="420" y="1420" width="170" height="70" rx="8" fill="#B9C2CE" stroke="{LINE}" stroke-width="6"/>'
            f'<path d="M640 1440 L690 1440 L684 1488 L646 1488 Z" fill="#FFFFFF" stroke="{LINE}" stroke-width="5"/>')


def coworkers(t, mood="flat", sw=False):
    out = []
    for i, (x, y) in enumerate(((560, 1240), (760, 1220), (960, 1240))):
        out.append(head(x, y, 0.75, mood, hair=("#4A4F5E", "#6B4A3A", "#2E3047")[i]))
        if sw:
            out.append(sweat(t, x + 70, y - 70, 0.6, 1))
    return "".join(out)


def gurgle_fx(t, t0, x, y, text="꼬르르륵~", size=72):
    if not (t0 <= t < t0 + 1.2):
        return ""
    return sub(t, t0, text, x, y, size, "#C9F0E0", -6, shake=6)


def minutes_doc(t, t0):
    """회의록 자동 기록 화면 (줄 단위로 쌓임)"""
    rows = [("11:52", "넵쮜", "(꼬르륵)"), ("11:53", "넵쮜", "흠흠!"), ("11:53", "", "(의자 끼이익)"),
            ("11:54", "넵쮜", "(꼬르르르륵)"), ("11:55", "넵쮜", "넵! 제 볼펜이요!")]
    s = pop(t, t0)
    if s <= 0:
        return ""
    out = [f'<rect x="90" y="560" width="900" height="1000" rx="28" fill="#2E3047" stroke="{LINE}" stroke-width="10"/>',
           f'<rect x="118" y="588" width="844" height="944" rx="10" fill="#FFFFFF"/>',
           f'<rect x="118" y="588" width="844" height="90" fill="#3A6FD8"/>',
           f'<circle cx="170" cy="633" r="16" fill="{RED}"/>',
           f'<text x="200" y="650" font-family="{J}" font-size="44" fill="#FFFFFF">회의록 자동 기록 중</text>']
    for i, (tm, who, txt) in enumerate(rows):
        if t < t0 + 0.25 + i * 0.22:
            break
        y = 770 + i * 150
        hl = "(" in txt or "볼펜" in txt
        out.append(f'<text x="150" y="{y}" font-family="{J}" font-size="36" fill="#9AA0AA">{tm}</text>'
                   f'<text x="270" y="{y}" font-family="{J}" font-size="40" fill="#3A6FD8">{who}</text>'
                   f'<text x="150" y="{y + 66}" font-family="{J}" font-size="56" fill="{RED if hl else LINE}">{txt}</text>'
                   f'<path d="M150 {y + 96} H930" stroke="#E3E7EC" stroke-width="3"/>')
    return f'<g transform="translate(540 1060) scale({s:.3f}) translate(-540 -1060)">{"".join(out)}</g>'


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    base = [bg_room(), tv(), boss(t, 760, 1030, 0.62, cry=False, stare=False)]
    if t < S2:  # 1. 꼬르륵 발생
        s += base + [clock("11:52", 190, 700, s=0.75), coworkers(t)]
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX, mo=0.3, eye_s=1.25, sx=1.03), NX, NY, NS))
        ov.append(table_front())
        top.append(gurgle_fx(t, GURGLE[0], 320, 960))
        top.append(gcount(t))
    elif t < S3:  # 2. 흠흠! 으로 덮기
        s += base + [clock("11:53", 190, 700, s=0.75), coworkers(t)]
        ch.append(place(sq(t, eyes="closed", mouth="o", tail="puff", extras=EX, mo=0.5, up_l=0.6), NX, NY, NS))
        ov.append(table_front())
        top.append(sub(t, S2 + 0.05, "흠흠!!", 470, 1010, 84, YEL, 5))
        top.append(gurgle_fx(t, GURGLE[1], 260, 960, "꾸르륵", 64))
        top.append(sub(t, S2 + 0.3, "(기침으로 덮기)", 300, 1720, 60, MNT, -3))
        top.append(gcount(t))
    elif t < S4:  # 3. 의자 끼이익으로 덮기 → 다들 쳐다봄
        s += base + [clock("11:53", 190, 700, s=0.75), coworkers(t, "stare")]
        wob = math.sin(t * 40) * 6
        ch.append(place(sq(t, eyes="angry", mouth="pout", tail="puff", extras=EX), NX + wob, NY, NS, wob * 0.4))
        ov.append(table_front())
        top.append(sub(t, S3 + 0.05, "끼이이익~", 320, 960, 78, "#FFFFFF", -5, shake=4))
        top.append(sub(t, S3 + 0.3, "(의자로 덮기)", 300, 1720, 60, MNT, -3))
        top.append(gcount(t))
    elif t < S5:  # 4. 볼펜 딱딱딱 + 더 큰 꼬르륵
        s += base + [clock("11:54", 190, 700, s=0.75), coworkers(t, "stare", sw=True)]
        tap = abs(math.sin(t * 30))
        ch.append(place(sq(t, eyes="spiral", mouth="sad", tail="puff", extras=EX + ("tear",), up_r=0.15 + 0.3 * tap), NX, NY, NS))
        ov.append(table_front())
        top.append(sub(t, S4 + 0.05, "딱딱딱딱", 560, 1440, 64, YEL, 4, shake=3))
        top.append(gurgle_fx(t, GURGLE[3], 330, 960, "꾸르르르르륵", 70))
        top.append(gurgle_fx(t, GURGLE[4] + 0.25, 120, 1060, "꼬륵", 60))
        top.append(gcount(t))
    elif t < S6:  # 5. 팀장님 "방금 무슨 소리지?" → "넵! 제 볼펜이요!"
        s += [bg_room(), tv(), boss(t, 760, 1030, 0.62, cry=False, stare=True), clock("11:55", 190, 700, s=0.75), coworkers(t, "stare")]
        ch.append(place(sq(t, eyes="shine", mouth="grin", tail="wag", extras=EX + ("tear",), up_r=0.9), NX, NY, NS))
        ov.append(table_front())
        top.append(boss_bubble(t, S5, "방금 무슨 소리지?", cps=20, angry=False))
        top.append(my_bubble(t, S5 + 0.7, "넵! 제 볼펜이요!", 560, 980, 56))
        top.append(gcount(t))
    elif t < S7:  # 6. 반전: 회의록 자동 기록
        s.append(bg_room())
        top.append(minutes_doc(t, S6))
        top.append(sub(t, S6 + 1.0, "(TV 화면)", 540, 1680, 66, MNT, -3))
    else:  # 7. 반전 한 컷
        s += [bg_room(), tv(), boss_happy(t, 760, 1030, 0.62), coworkers(t, "happy")]
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=EX + ("tear",)), NX, NY, NS))
        ov.append(table_front())
        top.append(boss_bubble(t, S7, "(큭) 점심 먹고 하자", cps=30, angry=False))
        top.append(banner(t, S7, "회의록에 박제됨"))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(N))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, N, "gurgle", (1.0, 2.5, 3.5, 4.6, 6.0, 7.7, 9.5), DUR)
