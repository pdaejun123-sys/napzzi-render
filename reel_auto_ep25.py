"""자동 EP.25 「탕비실 전자레인지 돌리는데 뒤에 줄이 생길 때」 (11초)
0초: 전자레인지 3:00 돌아가는 중, 넵쮜 신남 vs 뒤에서 쳐다보는 동료 + 남은 시간·줄 카운터
→ 줄이 늘어남, 뒤통수 따가움 → 전자레인지 숫자 클로즈업 → 팀장님까지 줄 끝에 합류
→ 1분 30초 남기고 꽁꽁 언 도시락 꺼내며 "먼저 쓰세요!!" → 아무도 안 움직임
→ 반전(7.02초, 노래 「연애의 조건」): 카메라가 넓어지면 줄은 옆 커피머신 줄 → '커피 줄이었음'"""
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
from reel_ep12 import head
from reel_ep17 import my_bubble
from parts_daily import EPN, series_tag, counter_box, bump_at, banner, sweat, think, run

N = EPN or 25
DUR = 11.0
S2, S3, S4, S5, S6, S7 = 1.1, 2.2, 3.3, 4.5, 5.8, 7.02  # S7 = 「연애의 조건」 reveal_at 7.02
NX, NY, NS = 230, 1560, 0.7
EX = ("phones", "noacorn", "nonotes")
ZC = (1.35, 0, 1300)  # 가까이 잡은 카메라 (커피머신은 화면 밖)
QT = [0.15, 1.15, 1.5, 2.4, 3.4]  # 줄 서는 시각 (마지막 = 팀장님)
# 줄: 맨 앞(커피머신 쪽, 오른쪽) → 맨 끝(넵쮜 바로 뒤)
SLOTS = [(780, 1150, 0.6, "#2B2F40", "#D9C2A6"), (690, 1170, 0.62, "#5A3C2E", "#E8C8A8"),
         (600, 1190, 0.64, "#4A4F5E", "#C7CCD6"), (515, 1210, 0.66, "#6B4A3A", "#E3C4A0")]
BOSS_AT = (455, 1140, 0.6)


def caps(t):
    return (words(t, -2, "탕비실 전자레인지 돌리는데", 540, 290, 70, ORG, -2) +
            words(t, -2, "뒤에 줄이 생길 때", 540, 400, 78, ORG, -2, hl={"줄이": (RED, 1.25)}))


def remain(t):
    return int(max(90, 180 - min(t, S5) * 20))


def mmss(v):
    return f"{v // 60}:{v % 60:02d}"


def qn(t):
    return sum(1 for q in QT if t >= q)


def counters(t):
    return (counter_box("남은 시간", mmss(remain(t)), 285, 1800, 1.0, -3, w=470, lsize=44, vsize=70) +
            counter_box("뒤에 줄", f"{qn(t)}명", 800, 1790, bump_at(t, QT), 3, w=400, lsize=44, vsize=70))


def bg_pantry():
    return (f'<rect width="{W}" height="{H}" fill="#F3E9D8"/>'
            f'<rect x="0" y="470" width="{W}" height="170" fill="#E3D2B8" stroke="{LINE}" stroke-width="8"/>'
            + "".join(f'<rect x="{20 + i * 265}" y="485" width="245" height="140" rx="10" fill="#EBDDC6" stroke="{LINE}" stroke-width="6"/>'
                      f'<circle cx="{142 + i * 265}" cy="610" r="8" fill="{LINE}"/>' for i in range(4)) +
            f'<rect x="0" y="1400" width="{W}" height="520" fill="#CDBBA2" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="-10" y="1060" width="{W + 20}" height="44" rx="10" fill="#B9C2CE" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="10" y="1104" width="{W - 20}" height="296" fill="#D8C2A0" stroke="{LINE}" stroke-width="8"/>'
            + "".join(f'<rect x="{30 + i * 265}" y="1124" width="240" height="256" rx="8" fill="#E2CFB0" stroke="{LINE}" stroke-width="5"/>' for i in range(4)))


def microwave(rem, x=60, y=820, s=1.0, door_open=False, glow=True):
    disp = mmss(rem)
    win = ('<rect x="30" y="30" width="270" height="180" rx="12" fill="#2F3346" stroke="#22201C" stroke-width="7"/>'
           if door_open else
           f'<rect x="30" y="30" width="270" height="180" rx="12" fill="{"#F7D774" if glow else "#5A6070"}" stroke="#22201C" stroke-width="7"/>'
           '<ellipse cx="165" cy="175" rx="90" ry="18" fill="#E7B84A" stroke="#22201C" stroke-width="4"/>')
    return (f'<g transform="translate({x} {y}) scale({s:.3f})">'
            f'<rect x="0" y="0" width="400" height="240" rx="22" fill="#E9ECEF" stroke="{LINE}" stroke-width="9"/>{win}'
            f'<rect x="318" y="30" width="66" height="180" rx="10" fill="#C9D0D8" stroke="{LINE}" stroke-width="5"/>'
            f'<rect x="300" y="-56" width="130" height="58" rx="10" fill="#22252E" stroke="{LINE}" stroke-width="6"/>'
            f'<text x="365" y="-12" font-family="{J}" font-size="46" fill="#7CF0A0" text-anchor="middle">{disp}</text>'
            + "".join(f'<circle cx="{336 + (i % 2) * 30}" cy="{70 + (i // 2) * 34}" r="10" fill="#FFFFFF" stroke="{LINE}" stroke-width="4"/>' for i in range(8))
            + '</g>')


def coffee_machine(t, sign=False):
    st = "".join(f'<path d="M{930 + k * 26} {760 - ((t * 60 + k * 30) % 60):.0f} q-14 -26 0 -52" fill="none" stroke="#B0B6C0" stroke-width="7" stroke-linecap="round"/>' for k in range(3))
    return (f'<rect x="850" y="780" width="210" height="280" rx="18" fill="#3B3F4C" stroke="{LINE}" stroke-width="9"/>'
            f'<rect x="875" y="810" width="160" height="70" rx="10" fill="#7CC4F0" stroke="{LINE}" stroke-width="5"/>'
            f'<text x="955" y="860" font-family="{J}" font-size="40" fill="{LINE}" text-anchor="middle">커피</text>'
            f'<rect x="920" y="960" width="70" height="80" rx="8" fill="#FFFFFF" stroke="{LINE}" stroke-width="5"/>'
            + (f'<g transform="translate(600 730) rotate(4)"><rect x="0" y="0" width="190" height="92" rx="6" fill="#FFF4A8" stroke="{LINE}" stroke-width="5"/>'
            f'<text x="95" y="38" font-family="{J}" font-size="30" fill="{RED}" text-anchor="middle">오늘 새 원두</text>'
            f'<text x="95" y="76" font-family="{J}" font-size="30" fill="{LINE}" text-anchor="middle">입고!</text></g>' if sign else "") + st)


def queue(t, mood="stare", sw=False, boss_mode="stare"):
    out = []
    for i, (x, y, s, hair, skin) in enumerate(SLOTS):
        if t >= QT[i]:
            out.append(head(x, y, s, mood, hair, skin))
            if sw:
                out.append(sweat(t, x + 40, y - 80, 0.5, 1))
    if t >= QT[4]:
        bx, by, bs = BOSS_AT
        if boss_mode == "happy":
            out.append(boss_happy(t, bx, by, bs))
        else:
            out.append(boss(t, bx, by, bs, cry=False, stare=(boss_mode == "stare")))
    return "".join(out)


def lunchbox(x, y, frost=True):
    fr = "".join(f'<path d="M{x + dx} {y - 30} l0 -36 M{x + dx - 16} {y - 48} l32 0" stroke="#9FD3F0" stroke-width="7" stroke-linecap="round"/>' for dx in (-60, 0, 60)) if frost else ""
    return (f'<rect x="{x - 110}" y="{y}" width="220" height="110" rx="16" fill="#8FC7A0" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="{x - 120}" y="{y - 18}" width="240" height="34" rx="12" fill="#5FA877" stroke="{LINE}" stroke-width="7"/>{fr}')


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = ZC
    rem = remain(t)
    if t < S2:  # 1. 전자레인지 돌아가는 중, 넵쮜 신남 vs 뒤에서 쳐다봄
        s += [bg_pantry(), microwave(rem), coffee_machine(t), queue(t)]
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=EX + ("sparkle",), head_rot=-6), NX, NY, NS))
        top.append(sub(t, 0.2, "위이이잉~", 330, 590, 66, YEL, -5, shake=2))
        top.append(sub(t, 0.5, "(도시락 3분)", 830, 820, 60, MNT, -4))
    elif t < S3:  # 2. 줄이 늘어남, 뒤통수 따가움
        s += [bg_pantry(), microwave(rem), coffee_machine(t), queue(t)]
        ch.append(place(sq(t, eyes="side", mouth="flat", tail="puff", extras=EX), NX, NY, NS))
        top.append(sweat(t, 290, 1000, 1.0))
        top.append(sub(t, S2 + 0.1, "(뒤통수 따가움)", 840, 820, 56, MNT, -4))
    elif t < S4:  # 3. 전자레인지 숫자 클로즈업
        z = 1.0
        s += [bg_pantry()]
        sh = math.sin(t * 40) * 3
        top.append(microwave(rem, 140 + sh, 820, 2.0))
        top.append(think(t, S3 + 0.1, ["제발 빨리..."], 540, 1500, 64))
        top.append(sub(t, S3 + 0.35, "(1초가 1분 같음)", 540, 1680, 58, MNT, -3))
    elif t < S5:  # 4. 팀장님까지 줄 끝에 합류
        s += [bg_pantry(), microwave(rem), coffee_machine(t), queue(t, sw=False)]
        ch.append(place(sq(t, eyes="spiral", mouth="o", tail="droop", extras=EX + ("tear",), mo=0.5, eye_s=1.15), NX, NY, NS))
        top.append(sweat(t, 290, 1000, 1.1))
        top.append(sub(t, QT[4] + 0.1, "(팀장님까지)", 830, 820, 64, MNT, -4))
    elif t < S6:  # 5. 1분 30초 남기고 꺼냄 "먼저 쓰세요!!"
        s += [bg_pantry(), microwave(rem, door_open=True), coffee_machine(t), queue(t)]
        ch.append(place(sq(t, eyes="shine", mouth="grin", tail="droop", extras=EX + ("tear",), up_l=0.5, up_r=0.5), NX, NY, NS))
        ov.append(lunchbox(NX, 1420))
        top.append(my_bubble(t, S5 + 0.05, "먼저 쓰세요!!", 795, 790, 54))
        top.append(sub(t, S5 + 0.4, "(1분 30초 남기고 꺼냄)", 540, 1655, 52, MNT, -3))
    elif t < S7:  # 6. 아무도 안 움직임
        s += [bg_pantry(), microwave(rem, door_open=True), coffee_machine(t), queue(t)]
        ch.append(place(sq(t, eyes="blank", mouth="flat", tail="droop", extras=EX, up_l=0.5, up_r=0.5), NX, NY, NS))
        ov.append(lunchbox(NX, 1420))
        top.append(sub(t, S6 + 0.1, "(정적)", 840, 800, 80, "#FFFFFF", -3))
        top.append(sub(t, S6 + 0.45, "(아무도 안 움직임)", 540, 1655, 56, MNT, -3))
    else:  # 7. 반전: 카메라가 넓어지면 커피머신 줄
        k = ease(min(1.0, (t - S7) / 0.25))
        z = ZC[0] + (1.0 - ZC[0]) * k
        s += [bg_pantry(), microwave(rem, door_open=True), coffee_machine(t, sign=True), queue(t, boss_mode="happy")]
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=EX + ("tear",), up_l=0.5, up_r=0.5), NX, NY, NS))
        ov.append(lunchbox(NX, 1420))
        top.append(f'<path d="M520 1000 Q700 900 830 900" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round" opacity="{k:.2f}"/>'
                   f'<path d="M800 870 L846 902 L800 930" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" opacity="{k:.2f}"/>')
        top.append(boss_bubble(t, S7 + 0.15, "(큭) 이거 커피 줄인데?", cps=26, angry=False))
        top.append(banner(t, S7 + 0.3, "커피 줄이었음", size=96))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    if t < S7:
        top.append(counters(t))
    top.append(caps(t))
    top.append(series_tag(N))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, N, "microwave", (0.8, 1.9, 2.9, 4.0, 5.2, 6.6, 9.0), DUR)
