"""EP.24 「회사 마니또 선물 몰래 준비할 때」 (약 11초) — 연말 사무실 마니또
0초: 책상 아래서 몰래 선물 포장 중, 쪽지 '내 마니또: 팀장님' + 들킬 뻔 카운터
→ 팀장님 지나감, 등 뒤로 숨김 → 점심시간 빈 팀장님 자리에 몰래 놓기 → 17:00 공개, 팀장님 상자 열기
→ "오~ 수면양말이네!" 넵쮜 뿌듯 → 넵쮜도 내 선물 열기(두근)
→ 반전(7.08초, 노래 가사 시작): 똑같은 수면양말 + 'From. 팀장님' → '같은 양말 주고받음' 팀장님 (큭)"""
import math, os, sys
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, RED, MNT
from captions import sub, words, pop
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam
from reel_ep2 import bg_office
from reel_ep4 import boss_bubble
from reel_ep7 import boss, clock
from reel_ep8 import boss_happy
from reel_ep12 import head
from reel_ep14b import desk_front
from reel_ep17 import my_bubble
from parts_daily import EPN, series_tag, counter_box, bump_at, banner, sweat, run

N = EPN or 24
DUR = 11.0
S2, S3, S4, S5, S6, S7 = 1.4, 2.5, 3.6, 4.7, 5.8, 7.08  # S7 = Jingle Bell Rock(aespa) 7.08초 가사 시작
NX, NY, NS = 290, 1600, 0.78
EX = ("phones", "noacorn", "nonotes")
CLOSE = [S2 + 0.1, S3 + 0.5]  # 들킬 뻔 순간


def caps(t):
    return (words(t, -2, "회사 마니또 선물", 540, 290, 76, ORG, -2) +
            words(t, -2, "몰래 준비할 때", 540, 400, 74, ORG, -2, hl={"몰래": (RED, 1.25)}))


def close_count(t):
    n = sum(1 for c in CLOSE if t >= c)
    return counter_box("들킬 뻔", f"{n}회", 790, 1780, bump_at(t, CLOSE), 4, w=380)


def bg_xmas():
    """사무실 + 연말 장식 (작은 트리, 마니또 안내판)"""
    return (bg_office() +
            f'<rect x="700" y="430" width="270" height="170" rx="12" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
            f'<text x="835" y="502" font-family="{J}" font-size="44" fill="#2E8B57" text-anchor="middle">연말 마니또</text>'
            f'<text x="835" y="566" font-family="{J}" font-size="46" fill="{RED}" text-anchor="middle">오늘 공개</text>'
            f'<path d="M430 640 L500 790 L360 790 Z M430 700 L520 880 L340 880 Z" fill="#3E9B5A" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="412" y="880" width="36" height="40" fill="#8A5A3A" stroke="{LINE}" stroke-width="5"/>'
            f'<circle cx="430" cy="636" r="14" fill="{YEL}" stroke="{LINE}" stroke-width="4"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{c}"/>' for x, y, c in
                      ((410, 760, RED), (455, 735, "#5BA8E0"), (395, 850, YEL), (470, 840, RED), (430, 800, "#FFFFFF"))))


def gift(x, y, s=1.0, rot=0.0, lid=0.0):
    """빨간 포장 상자 + 초록 리본. lid>0 이면 뚜껑이 위로 날아감"""
    ly = -lid * 160
    lr = lid * 25
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s:.3f})">'
            f'<rect x="-100" y="-70" width="200" height="150" rx="8" fill="{RED}" stroke="{LINE}" stroke-width="7"/>'
            f'<rect x="-16" y="-70" width="32" height="150" fill="#3E9B5A" stroke="{LINE}" stroke-width="5"/>'
            f'<g transform="translate(0 {ly:.0f}) rotate({lr:.1f})">'
            f'<rect x="-112" y="-100" width="224" height="40" rx="8" fill="#F0605A" stroke="{LINE}" stroke-width="7"/>'
            f'<rect x="-16" y="-100" width="32" height="40" fill="#3E9B5A" stroke="{LINE}" stroke-width="5"/>'
            f'<path d="M0 -100 Q-60 -160 -70 -110 Q-60 -90 0 -100 Q60 -160 70 -110 Q60 -90 0 -100 Z" fill="#3E9B5A" stroke="{LINE}" stroke-width="6"/></g></g>')


def sock(x, y, s=1.0, rot=0.0):
    """빨강·흰 줄무늬 수면양말 (눈꽃 하나)"""
    body = "M-40 -110 H40 V40 Q40 90 0 100 H-80 Q-120 95 -120 60 Q-120 25 -80 25 H-40 Z"
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s:.3f})">'
            f'<path d="{body}" fill="{RED}" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>'
            f'<rect x="-48" y="-130" width="96" height="44" rx="12" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
            f'<path d="M-40 -40 H40 M-40 0 H40" stroke="#FFFFFF" stroke-width="16"/>'
            f'<path d="M-100 62 Q-100 48 -84 46" stroke="#FFFFFF" stroke-width="12" fill="none" stroke-linecap="round"/>'
            f'<g stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"><path d="M0 34 V74 M-18 44 L18 64 M18 44 L-18 64"/></g></g>')


def note(t, t0, x, y, s=1.0):
    k = pop(t, t0)
    if k <= 0:
        return ""
    return (f'<g transform="translate({x} {y}) rotate(-6) scale({k * s:.3f})">'
            f'<rect x="-190" y="-80" width="380" height="160" rx="10" fill="#FFF7C2" stroke="{LINE}" stroke-width="7"/>'
            f'<text x="0" y="-18" font-family="{J}" font-size="40" fill="{LINE}" text-anchor="middle">내 마니또:</text>'
            f'<text x="0" y="48" font-family="{J}" font-size="58" fill="{RED}" text-anchor="middle">팀장님</text></g>')


def boss_desk():
    """비어 있는 팀장님 자리 (모니터 + 명패)"""
    return (f'<rect x="540" y="980" width="380" height="270" rx="16" fill="#2F3346" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="562" y="1002" width="336" height="226" fill="#3D4460"/>'
            f'<rect x="705" y="1250" width="50" height="270" fill="#4A5068" stroke="{LINE}" stroke-width="6"/>'
            f'<path d="M560 1000 L640 1000 L640 1180" stroke="#59607A" stroke-width="0"/>')


def nameplate():
    return (f'<rect x="590" y="1440" width="240" height="78" rx="8" fill="#C8A44A" stroke="{LINE}" stroke-width="6"/>'
            f'<text x="710" y="1494" font-family="{J}" font-size="44" fill="{LINE}" text-anchor="middle">팀장</text>')


def coworkers(t, mood="flat"):
    return "".join(head(x, 1300, 0.6, mood, hair=h) for x, h in ((840, "#6B4A3A"), (990, "#2E3047")))


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 책상 아래서 몰래 포장 중 + 쪽지
        s += [bg_xmas(), clock("11:58", 820, 760, s=0.7)]
        wig = math.sin(t * 22) * 5
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX, mo=0.35, up_l=0.5, up_r=0.5, eye_s=1.15), NX, NY, NS))
        ov.append(desk_front())
        ov.append(gift(560 + wig, 1410, 0.85, wig))
        top.append(note(t, 0.0, 750, 1070, 0.95))
        top.append(sub(t, 0.35, "(쉿)", 220, 1000, 70, MNT, -5))
        top.append(close_count(t))
    elif t < S3:  # 2. 팀장님 지나감 → 등 뒤로 숨김
        bx = 1000 - (t - S2) * 260
        s += [bg_xmas(), clock("11:59", 820, 760, s=0.7), boss(t, bx, 1060, 0.7, cry=False, stare=True)]
        ch.append(place(sq(t, eyes="spiral", mouth="grin", tail="puff", extras=EX + ("tear",), up_l=0.1, up_r=0.1), NX, NY, NS))
        ov.append(gift(120, 1470, 0.7, -12))
        ov.append(desk_front())
        ov.append(sweat(t, NX + 60, 1180, 0.8, 2))
        top.append(sub(t, S2 + 0.1, "휙!", 160, 1260, 90, YEL, -6, shake=5))
        top.append(sub(t, S2 + 0.25, "(등 뒤로 숨김)", 330, 1020, 58, MNT, -3))
        top.append(close_count(t))
    elif t < S3 + 1.1:  # 3. 점심시간, 빈 팀장님 자리에 살금살금
        step = math.sin(t * 16)
        s += [bg_xmas(), clock("12:01", 230, 760, s=0.7), boss_desk(), coworkers(t, "stare" if t > S3 + 0.5 else "flat")]
        ch.append(place(sq(t, eyes="side", mouth="omega", tail="wag", extras=EX, up_l=0.7, up_r=0.7, foot_l=8 * step, foot_r=-8 * step),
                        290 + (t - S3) * 120, NY, NS))
        ov.append(desk_front())
        ov.append(gift(700, 1380, 0.75, 0))
        ov.append(nameplate())
        top.append(sub(t, S3 + 0.1, "살금살금", 330, 1040, 66, "#FFFFFF", -4))
        if t > S3 + 0.5:
            top.append(sub(t, S3 + 0.5, "(동료 눈빛)", 880, 940, 52, MNT, 4))
        top.append(close_count(t))
    elif t < S5:  # 4. 17:00 공개, 팀장님이 상자 열기
        u = min(1.0, max(0.0, (t - (S4 + 0.35)) / 0.35))
        s += [bg_xmas(), clock("17:00", 230, 760, s=0.7), boss(t, 720, 1040, 0.7, cry=False, stare=True)]
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="wag", extras=EX, mo=0.4, eye_s=1.2), NX - 60, NY, NS))
        ov.append(desk_front())
        ov.append(gift(720, 1400, 0.9, 0, lid=ease(u)))
        top.append(sub(t, S4 + 0.05, "마니또 공개~!", 760, 870, 72, YEL, -3))
        top.append(sub(t, S4 + 0.3, "(두근두근)", 200, 1010, 56, MNT, -4))
    elif t < S6:  # 5. 수면양말 → 팀장님 좋아함, 넵쮜 뿌듯
        rise = ease(min(1.0, (t - S5) / 0.3))
        s += [bg_xmas(), clock("17:00", 230, 760, s=0.7), boss_happy(t, 720, 1040, 0.7)]
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=EX + ("sparkle",), up_r=0.8), NX - 60, NY, NS))
        ov.append(desk_front())
        ov.append(gift(720, 1400, 0.9, 0, lid=1.0))
        ov.append(sock(740, 1330 - 120 * rise, 0.85, 8))
        top.append(boss_bubble(t, S5, "오~ 수면양말이네!", cps=24, angry=False))
        top.append(sub(t, S5 + 0.5, "(뿌듯)", 230, 1120, 66, MNT, -4))
    elif t < S7:  # 6. 넵쮜도 내 선물 열기
        tug = math.sin(t * 18) * 6
        s += [bg_xmas()]
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="wag", extras=EX + ("sparkle",), mo=0.5, eye_s=1.25, up_l=0.4, up_r=0.4), 260, NY, NS))
        ov.append(desk_front())
        ov.append(gift(700 + tug, 1330, 1.25, tug * 0.5))
        top.append(sub(t, S6 + 0.1, "내 마니또는 누굴까?", 540, 1000, 68, "#FFFFFF", -3))
        top.append(sub(t, S6 + 0.5, "스르륵", 820, 1130, 60, YEL, 5, shake=2))
    else:  # 7. 반전 한 컷
        s += [bg_xmas(), boss_happy(t, 820, 1000, 0.62)]
        ch.append(place(sq(t, eyes="blank", mouth="o", tail="droop", extras=EX, mo=0.4), 250, NY, NS))
        ov.append(desk_front())
        ov.append(sock(560, 1370, 0.85, -8))
        ov.append(sock(840, 1370, 0.85, 8))
        ov.append(f'<g transform="translate(560 1490) rotate(-4)"><rect x="-120" y="-30" width="240" height="60" rx="10" fill="#FFF7C2" stroke="{LINE}" stroke-width="5"/>'
                  f'<text x="0" y="16" font-family="{J}" font-size="40" fill="{LINE}" text-anchor="middle">From. 팀장님</text></g>')
        top.append(boss_bubble(t, S7 + 0.1, "(큭) 서로 마니또네", cps=30, angry=False))
        top.append(sub(t, S7 + 0.2, "똑같음", 700, 1250, 60, YEL, 4))
        top.append(banner(t, S7 + 0.35, "같은 양말 주고받음"))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(N))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, N, "manitto", (0.9, 2.1, 3.4, 4.3, 5.4, 6.6, 8.8), DUR)
