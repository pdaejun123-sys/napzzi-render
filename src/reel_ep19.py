"""EP.19 후보 2 「연말 시상식에서 내 이름 기다릴 때」 (약 11초)
0초: 송년회 시상식 무대, 수상자 박수 중 + 남은 상 카운터, 넵쮜 수상 소감 쪽지 꼭 쥐고 두근
→ 다른 사람 호명(3개) → 소감 쪽지 몰래 연습 → 마지막 1개 남음, 두 손 모아 기도 → "마지막 상은... 넵쮜!" 벌떡
→ 반전: 상장 '최다 넵 상 (올해 3,412회)' → '최다 넵 상 3,412회' (팀장님 (큭) 박수)"""
import math, os, sys
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, star
from reel_hwacance import YEL, ORG, RED, MNT
from captions import sub, words, pop
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam
from reel_ep7 import boss
from reel_ep8 import boss_happy
from reel_ep12 import head
from reel_ep17 import my_bubble
from parts_daily import EPN, series_tag, counter_box, bump_at, banner, sweat, run

N = EPN or 19
DUR = 11.0
S2, S3, S4, S5, S6, S7 = 1.9, 3.3, 4.7, 6.2, 7.6, 9.3
EX = ("phones", "noacorn", "nonotes")
HAIR = ("#4A4F5E", "#6B4A3A", "#2E3047")
AWARDS = [(0, 4), (S2 + 0.3, 3), (S3 + 0.4, 2), (S4 + 0.3, 1), (S6, 0)]


def caps(t):
    return (words(t, -2, "연말 시상식에서", 540, 290, 78, ORG, -2) +
            words(t, -2, "내 이름 기다릴 때", 540, 400, 78, ORG, -2, hl={"이름": (RED, 1.2)}))


def left(t):
    return min(n for a, n in AWARDS if t >= a) if t >= 0 else 4


def left_box(t, y=1780):
    return counter_box("남은 상", f"{left(t)}개", 540, y, bump_at(t, [a for a, _ in AWARDS if a > 0]), -3, w=420)


def bg_stage(t):
    out = [f'<rect width="{W}" height="{H}" fill="#2C3045"/>',
           f'<path d="M0 560 Q270 640 540 560 Q810 640 1080 560 V600 H0 Z" fill="#C8352E" stroke="{LINE}" stroke-width="6"/>',
           f'<rect x="200" y="640" width="680" height="120" rx="14" fill="#FFD25A" stroke="{LINE}" stroke-width="8"/>',
           f'<text x="540" y="722" font-family="{J}" font-size="60" fill="{LINE}" text-anchor="middle">2026 송년 시상식</text>',
           f'<rect x="0" y="1180" width="{W}" height="120" fill="#8E5A3C" stroke="{LINE}" stroke-width="8"/>',
           f'<rect x="0" y="1300" width="{W}" height="620" fill="#3A3F55"/>']
    for i in range(6):
        out.append(star(120 + i * 170, 860 + (i % 2) * 60, 18 + 6 * math.sin(t * 6 + i), "#FFE9A8"))
    return "".join(out)


def audience(t, mood="happy", clap=True):
    out = []
    for i, x in enumerate((560, 760, 960)):
        bob = abs(math.sin(t * 10 + i)) * 10 if clap else 0
        out.append(head(x, 1420 - bob, 0.7, mood, HAIR[i]))
    return "".join(out)


def clap_fx(t, x=760, y=1240):
    return sub(t, -2, "짝짝짝", x, y, 56, YEL, 4, shake=3) if int(t * 4) % 2 == 0 else ""


def note(x, y, s=1.0, rot=-6):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s:.3f})"><rect x="-90" y="-110" width="180" height="220" rx="8" fill="#FFFDF0" stroke="{LINE}" stroke-width="5"/>'
            f'<text x="0" y="-60" font-family="{J}" font-size="30" fill="{RED}" text-anchor="middle">수상 소감</text>'
            + "".join(f'<path d="M-60 {-20 + k * 34} H{60 - k * 12}" stroke="#9AA0AA" stroke-width="8" stroke-linecap="round"/>' for k in range(4)) + '</g>')


def winner(t, name, t0):
    s = pop(t, t0)
    if s <= 0:
        return ""
    return (f'<g transform="translate(540 960) scale({s:.3f})"><rect x="-260" y="-60" width="520" height="120" rx="30" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
            f'<text x="0" y="22" font-family="{J}" font-size="56" fill="{LINE}" text-anchor="middle">{name}</text></g>')


def certificate(t, t0):
    s = pop(t, t0)
    if s <= 0:
        return ""
    return (f'<g transform="translate(540 1120) rotate(-2) scale({s:.3f}) translate(-540 -1120)">'
            f'<rect x="120" y="620" width="840" height="1000" rx="12" fill="#FFF8E1" stroke="#C9A227" stroke-width="16"/>'
            f'<rect x="150" y="650" width="780" height="940" fill="none" stroke="#C9A227" stroke-width="4"/>'
            f'<text x="540" y="780" font-family="{J}" font-size="90" fill="{LINE}" text-anchor="middle">상  장</text>'
            f'<text x="540" y="930" font-family="{J}" font-size="80" fill="{RED}" text-anchor="middle">최다 &apos;넵&apos; 상</text>'
            f'<text x="540" y="1040" font-family="{J}" font-size="48" fill="{LINE}" text-anchor="middle">신입사원 넵쮜</text>'
            f'<text x="540" y="1170" font-family="{J}" font-size="44" fill="#7A6A50" text-anchor="middle">위 사람은 올 한 해</text>'
            f'<text x="540" y="1240" font-family="{J}" font-size="44" fill="#7A6A50" text-anchor="middle">&apos;넵&apos;을 3,412회 하였기에</text>'
            f'<text x="540" y="1310" font-family="{J}" font-size="44" fill="#7A6A50" text-anchor="middle">이 상을 드립니다</text>'
            f'<circle cx="780" cy="1460" r="70" fill="none" stroke="{RED}" stroke-width="8"/>'
            f'<text x="780" y="1475" font-family="{J}" font-size="36" fill="{RED}" text-anchor="middle">대표</text></g>')


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 시상 중, 넵쮜 쪽지 꼭 쥐고 두근
        s += [bg_stage(t), audience(t)]
        beat = 1 + 0.04 * max(0, math.sin(t * 14))
        ch.append(place(sq(t, eyes="shine", mouth="pout", tail="wag", extras=EX, up_r=0.6, sx=beat, sy=beat), 260, 1740, 0.75))
        ov.append(note(420, 1600, 0.7))
        top.append(winner(t, "올해의 영업왕: 김 과장", -2))
        top.append(clap_fx(t))
        top.append(sub(t, 0.6, "(두근두근)", 300, 1140, 60, MNT, -4))
        top.append(left_box(t))
    elif t < S3:  # 2. 다른 사람 호명
        s += [bg_stage(t), audience(t)]
        ch.append(place(sq(t, eyes="sad", mouth="pout", tail="normal", extras=EX, up_r=0.6), 260, 1740, 0.75))
        ov.append(note(420, 1600, 0.7))
        top.append(winner(t, "베스트 협업상: 이 대리", S2 + 0.3))
        top.append(clap_fx(t))
        top.append(left_box(t))
    elif t < S4:  # 3. 소감 몰래 연습
        s += [bg_stage(t), audience(t, "flat", False)]
        ch.append(place(sq(t, eyes="closed", mouth="o", tail="wag", extras=EX, mo=0.3 + 0.3 * abs(math.sin(t * 12)), up_l=0.7, up_r=0.7), 300, 1740, 0.75))
        ov.append(note(300, 1300, 1.0, 0))
        top.append(sub(t, S3 + 0.2, "(소감 몰래 연습)", 640, 1000, 66, MNT, 4))
        top.append(left_box(t))
    elif t < S5:  # 4. 마지막 1개, 기도
        s += [bg_stage(t), audience(t, "flat", False)]
        ch.append(place(sq(t, eyes="closed", mouth="pout", tail="puff", extras=EX + ("tear",), up_l=0.85, up_r=0.85), 300, 1740, 0.75))
        top.append(sub(t, S4 + 0.3, "(제발 제발)", 640, 1000, 70, MNT, 4))
        top.append(left_box(t))
    elif t < S6:  # 5. "마지막 상은... 넵쮜!" 벌떡
        s += [bg_stage(t), audience(t)]
        jump = ease((t - S5 - 0.6) / 0.25) * 80 if t > S5 + 0.6 else 0
        ch.append(place(sq(t, eyes="shock" if t < S5 + 0.6 else "happy", mouth="o" if t < S5 + 0.6 else "grin", tail="wag",
                           extras=EX + (("sparkle",) if t > S5 + 0.6 else ()), mo=0.6, up_l=0.9 if jump else 0, up_r=0.9 if jump else 0), 300, 1740 - jump, 0.75))
        top.append(winner(t, "마지막 상은...", S5))
        if t > S5 + 0.6:
            top.append(sub(t, S5 + 0.6, "넵쮜!", 760, 1140, 110, YEL, 6))
        top.append(left_box(t))
    elif t < S7:  # 6. 반전: 상장
        s.append(bg_stage(t))
        top.append(certificate(t, S6))
        if t > S6 + 0.6:
            top.append(f'<ellipse cx="540" cy="905" rx="290" ry="75" fill="none" stroke="{RED}" stroke-width="12" transform="rotate(-4 540 905)"/>')
    else:  # 7. 반전 한 컷
        s += [bg_stage(t), boss_happy(t, 820, 1000, 0.75)]
        ch.append(place(sq(t, eyes="spiral", mouth="grin", tail="wag", extras=EX + ("tear",)), 300, 1740, 0.75))
        top.append(sub(t, S7 + 0.05, "(큭) 넵!", 820, 820, 66, YEL, 4))
        top.append(clap_fx(t, 820, 1240))
        top.append(banner(t, S7 + 0.25, "최다 '넵' 상 3,412회", size=84))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(N))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, N, "award", (1.2, 2.8, 4.2, 5.6, 7.1, 8.8, 10.5), DUR)
