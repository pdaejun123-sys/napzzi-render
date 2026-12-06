"""EP.25 자동 편 「전자레인지 돌려놨는데 뒤에 줄이 길어질 때」 (약 10.5초)
0초: 점심 탕비실, 전자레인지 3:00 카운트다운 중 + 넵쮜 앞에서 빤히, 뒤에 대기 1명 생김(대기 카운터)
→ 대기 3명 (땀) → 1:47 '왜 이렇게 길지' → 팀장님 컵라면 들고 합류 "오래 걸려?" "넵! 금방이요!"
→ 0:30 "(1분만 돌릴걸...)" → 0:00 삐삐삐! → 반전(노래 Beep Beep 7.01초): 문 열어 보니 텅 빈 접시만 돎,
   도시락은 아직 넵쮜 손에 → '빈 전자레인지 3분 돌림' + 팀장님 (큭)"""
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
DUR = 10.5
S2, S3, S4, S5, S6, S7 = 1.2, 2.3, 3.4, 4.7, 5.9, 7.01  # S7 = Beep Beep 반전 7.01초
NX, NY, NS = 270, 1640, 0.78
EX = ("phones", "noacorn", "nonotes")
END = 6.1                     # 전자레인지 0:00 되는 시각
QUEUE = [0.45, 1.35, 1.85, 3.45]  # 대기 인원 늘어나는 순간 (4번째 = 팀장님)


def caps(t):
    return (words(t, -2, "전자레인지 돌려놨는데", 540, 290, 72, ORG, -2, hl={"전자레인지": (RED, 1.15)}) +
            words(t, -2, "뒤에 줄이 길어질 때", 540, 400, 72, ORG, -2))


def remain(t):
    r = max(0, math.ceil(180 * (1 - t / END)))
    return f"{r // 60}:{r % 60:02d}"


def bg_pantry():
    return (f'<rect width="{W}" height="{H}" fill="#F3EEE4"/>'
            # 타일 벽
            + "".join(f'<path d="M0 {y} H{W}" stroke="#E2DACB" stroke-width="3"/>' for y in range(560, 1180, 70))
            + f'<rect x="60" y="760" width="250" height="100" rx="12" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
            f'<text x="185" y="826" font-family="{J}" font-size="44" fill="{LINE}" text-anchor="middle">탕비실</text>'
            # 조리대
            f'<rect x="440" y="1160" width="680" height="50" rx="8" fill="#D9D2C3" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="460" y="1210" width="640" height="340" fill="#E9E1D0" stroke="{LINE}" stroke-width="8"/>'
            f'<path d="M780 1210 V1550" stroke="{LINE}" stroke-width="6"/>'
            f'<rect x="700" y="1360" width="20" height="60" rx="8" fill="{LINE}"/><rect x="840" y="1360" width="20" height="60" rx="8" fill="{LINE}"/>'
            f'<rect x="0" y="1550" width="{W}" height="370" fill="#CFC6B4"/>')


def microwave(t, display, open_=False, x=440, y=868, s=0.86, blink=False):
    """전자레인지: 닫힘이면 어두운 망사 창(안 보임), 열리면 불 켜진 안쪽 + 빈 접시"""
    rot = t * 120
    out = [f'<g transform="translate({x} {y}) scale({s:.3f})">',
           f'<rect x="0" y="0" width="500" height="340" rx="26" fill="#ECEFF3" stroke="{LINE}" stroke-width="9"/>']
    if open_:
        out.append(f'<rect x="28" y="30" width="320" height="280" rx="12" fill="#FFE9A8" stroke="{LINE}" stroke-width="7"/>'
                   f'<ellipse cx="188" cy="262" rx="130" ry="30" fill="#FFFFFF" stroke="{LINE}" stroke-width="6"/>'
                   f'<g transform="translate(188 262) scale(1 0.23) rotate({rot:.0f})"><path d="M0 -100 V-60" stroke="#C9C2B0" stroke-width="16"/></g>'
                   # 문짝 (왼쪽으로 활짝)
                   f'<path d="M28 30 L-150 -10 L-150 350 L28 310 Z" fill="#DDE2E8" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/>'
                   f'<path d="M-120 20 L0 40 L0 300 L-120 320 Z" fill="#3B3F4E" stroke="{LINE}" stroke-width="5"/>')
    else:
        dots = "".join(f'<circle cx="{50 + i * 22}" cy="{55 + j * 22}" r="4" fill="#5C6273"/>' for i in range(13) for j in range(11) if (i + j) % 2 == 0)
        glow = 0.25 + 0.1 * math.sin(t * 9)
        out.append(f'<rect x="28" y="30" width="320" height="280" rx="12" fill="#2E3240" stroke="{LINE}" stroke-width="7"/>{dots}'
                   f'<rect x="28" y="30" width="320" height="280" rx="12" fill="#FFD36B" opacity="{glow:.2f}"/>'
                   f'<path d="M60 70 L130 70 L70 160 Z" fill="#FFFFFF" opacity="0.18"/>'
                   f'<rect x="300" y="60" width="20" height="220" rx="8" fill="#B9C2CE" stroke="{LINE}" stroke-width="5"/>')
    dcol = "#FF6B6B" if blink and int(t * 6) % 2 == 0 else "#7CFF9E"
    out.append(f'<rect x="372" y="40" width="104" height="70" rx="10" fill="#1F2A24" stroke="{LINE}" stroke-width="5"/>'
               + f'<text x="424" y="92" font-family="{J}" font-size="46" fill="{dcol}" text-anchor="middle">{display}</text>'
               + "".join(f'<rect x="{382 + c * 50}" y="{135 + r * 50}" width="36" height="34" rx="8" fill="#FFFFFF" stroke="{LINE}" stroke-width="4"/>' for r in range(3) for c in range(2))
               + f'<rect x="382" y="285" width="86" height="34" rx="10" fill="#9BD07A" stroke="{LINE}" stroke-width="4"/>'
               + '</g>')
    return "".join(out)


def queue(t, n, mood="flat", boss_in=False):
    """내 뒤 대기 줄 (오른쪽 아래 앞쪽, 도시락 든 동료들)"""
    spots = [(980, 1470), (800, 1500), (630, 1530)]
    hairs = ("#6B4A3A", "#2E3047", "#4A4F5E")
    out = []
    for i in range(min(n, 3)):
        x, y = spots[i]
        s = pop(t, QUEUE[i]) if i < 3 else 1
        if s <= 0:
            continue
        out.append(f'<g transform="translate({x} {y}) scale({s:.3f}) translate({-x} {-y})">{head(x, y, 0.62, mood, hair=hairs[i])}'
                   f'<rect x="{x - 50}" y="{y + 95}" width="100" height="56" rx="12" fill="#8ED1C6" stroke="{LINE}" stroke-width="5"/></g>')
    return "".join(out)


def qcount(t):
    n = sum(1 for q in QUEUE if t >= q)
    return counter_box("내 뒤 대기", f"{n}명", 540, 1800, bump_at(t, QUEUE), -3, w=470)


def lunchbox(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s:.3f})">'
            f'<rect x="-90" y="-50" width="180" height="110" rx="20" fill="#FF9AB0" stroke="{LINE}" stroke-width="7"/>'
            f'<rect x="-96" y="-66" width="192" height="40" rx="14" fill="#FFD6E0" stroke="{LINE}" stroke-width="7"/>'
            f'<path d="M-30 -66 V60 M30 -66 V60" stroke="#FFFFFF" stroke-width="10" opacity="0.7"/></g>')


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 카운트다운 중 + 대기 1명 생김
        s += [bg_pantry(), microwave(t, remain(t))]
        ch.append(place(sq(t, eyes="shine", mouth="omega", tail="wag", extras=EX), NX, NY, NS))
        ov.append(queue(t, 1))
        top.append(sub(t, 0.55, "(뒤에 누가 왔다)", 300, 1000, 56, MNT, -4))
        top.append(qcount(t))
    elif t < S3:  # 2. 대기 3명, 땀
        s += [bg_pantry(), microwave(t, remain(t))]
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX, mo=0.3, eye_s=1.2), NX, NY, NS))
        ov.append(queue(t, 3))
        ov.append(sweat(t, NX + 120, 1000, 0.8, 2))
        top.append(qcount(t))
    elif t < S4:  # 3. 디스플레이 클로즈업 '왜 이렇게 길지'
        z, fx, fy = 1.9, 760, 980
        s += [bg_pantry(), microwave(t, remain(t))]
        ov.append(queue(t, 3, "stare"))
        top.append(sub(t, S3 + 0.15, "(3분이 왜 이렇게 길지)", 540, 1560, 64, MNT, -3))
        top.append(qcount(t))
    elif t < S5:  # 4. 팀장님 컵라면 들고 합류
        s += [bg_pantry(), microwave(t, remain(t))]
        ch.append(place(sq(t, eyes="spiral", mouth="grin", tail="puff", extras=EX + ("tear",)), NX, NY, NS))
        ov.append(queue(t, 3, "stare"))
        bs = pop(t, QUEUE[3])
        ov.append(f'<g transform="translate(975 1180) scale({bs:.3f}) translate(-975 -1180)">{boss(t, 975, 1090, 0.45, cry=False, stare=False)}'
                  f'<path d="M935 1250 L1015 1250 L1005 1310 L945 1310 Z" fill="#FFFFFF" stroke="{LINE}" stroke-width="5"/>'
                  f'<rect x="929" y="1238" width="92" height="16" rx="6" fill="#E2453C" stroke="{LINE}" stroke-width="4"/></g>')
        top.append(boss_bubble(t, S4 + 0.1, "오래 걸려?", cps=22, angry=False))
        top.append(my_bubble(t, S4 + 0.6, "넵! 금방이요!", 360, 1010, 58))
        top.append(qcount(t))
    elif t < S6:  # 5. 0:30 '1분만 돌릴걸'
        s += [bg_pantry(), microwave(t, remain(t)), boss(t, 975, 1090, 0.45, cry=False, stare=True)]
        wob = math.sin(t * 30) * 5
        ch.append(place(sq(t, eyes="closed", mouth="sad", tail="droop", extras=EX + ("tear",)), NX + wob, NY, NS))
        ov.append(queue(t, 3, "stare"))
        ov.append(sweat(t, NX + 120, 1000, 0.8, 3))
        top.append(think(t, S5 + 0.1, ["1분만 돌릴걸..."], 330, 990, 52))
        top.append(qcount(t))
    elif t < S7:  # 6. 0:00 삐삐삐!
        k = ease((t - S6) / 0.4)
        z, fx, fy = 1 + 0.6 * k, 680, 1000
        s += [bg_pantry(), microwave(t, remain(t), blink=t >= END)]
        ch.append(place(sq(t, eyes="shine", mouth="grin", tail="wag", extras=EX + ("sparkle",), up_r=0.8), NX, NY, NS))
        if t >= END:
            top.append(sub(t, END, "삐- 삐- 삐-", 760, 760, 84, YEL, 4, shake=5))
        top.append(sub(t, S6 + 0.35, "드디어!", 760, 1480, 80, "#FFFFFF", -5))
    else:  # 7. 반전 한 컷: 텅 빈 접시만 돌았음, 도시락은 손에
        s += [bg_pantry(), microwave(t, "0:00", open_=True), boss_happy(t, 975, 1090, 0.45)]
        ch.append(place(sq(t, eyes="blank", mouth="o", tail="droop", extras=EX, mo=0.4), NX, NY, NS))
        ov.append(queue(t, 3, "happy"))
        top.append(lunchbox(NX + 230, 1440, 0.85))
        top.append(sub(t, S7 + 0.1, "(도시락 아직 내 손에)", 660, 1345, 46, MNT, 4))
        top.append(boss_bubble(t, S7 + 0.5, "(큭) 그럼 나 먼저~", cps=24, angry=False))
        top.append(banner(t, S7, "빈 전자레인지 3분 돌림", size=80, w=960))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(N))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, N, "microwave", (0.9, 2.0, 2.9, 4.4, 5.6, 6.5, 8.5), DUR)
