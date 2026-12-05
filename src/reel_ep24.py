"""트렌드 후보 1 「바빠 보이려고 가짜 회의 잡았을 때」 (약 11초) — '바쁜 척 직장인·가짜 회의' 화제(2026-11-30 보도)
0초: 넵쮜가 캘린더에 '회의' 블록을 쭉쭉 끌어다 채우는 중 + 가짜 회의 카운터
→ 노트북 끼고 "회의 가요~" 바쁜 척 → 빈 회의실 B '사용 중: 넵쮜' → 혼자 쉬려고 문 열었는데 어둠 속 폰 불빛
→ 불 켜니 의자 붙여 누워 있던 팀장님 → 반전: 팀장님 캘린더도 가짜 회의로 꽉 → '팀장님도 가짜 회의'"""
import math, os, re, sys
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, RED, MNT
from captions import sub, words, pop
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam
from reel_ep2 import bg_office
from reel_ep4 import boss_bubble
from reel_ep7 import boss
from reel_ep8 import boss_happy
from reel_ep12 import head
from reel_ep14b import monitor, desk_front, MX, MY, MW, MH
from parts_daily import EPN, series_tag, counter_box, bump_at, banner, sweat, run

TAG = EPN or 21
DUR = 11.0
S2, S3, S4, S5, S6, S7 = 1.9, 3.3, 4.7, 6.2, 7.6, 9.3
EX = ("phones", "noacorn", "nonotes")
FAKE = [(0, 3), (0.5, 4), (1.0, 5), (1.5, 6)]


def caps(t):
    return (words(t, -2, "바빠 보이려고", 540, 290, 78, ORG, -2) +
            words(t, -2, "가짜 회의 잡았을 때", 540, 400, 76, ORG, -2, hl={"가짜": (RED, 1.25)}))


def fake_n(t):
    return max(n for a, n in FAKE if t >= a) if t >= 0 else 3


def fake_box(t, y=1780):
    return counter_box("가짜 회의", f"{fake_n(t)}개", 540, y, bump_at(t, [a for a, _ in FAKE if a > 0]), -3, w=440)


def cal_screen(n, x=MX, y=MY, w=MW, h=MH, who="넵쮜"):
    """주간 캘린더: n개 '회의' 블록"""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FFFFFF"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="44" fill="#3A6FD8"/>',
           f'<text x="{x + 14}" y="{y + 31}" font-family="{J}" font-size="26" fill="#FFFFFF">{who} 캘린더</text>']
    cw = w / 5
    for d, day in enumerate("월화수목금"):
        out.append(f'<text x="{x + cw * d + cw / 2:.0f}" y="{y + 72}" font-family="{J}" font-size="22" fill="#7A6A50" text-anchor="middle">{day}</text>')
    slots = [(0, 0), (2, 1), (4, 0), (1, 2), (3, 1), (0, 3), (2, 3), (4, 2), (1, 0), (3, 3)]
    for i in range(min(n, len(slots))):
        d, r = slots[i]
        out.append(f'<rect x="{x + cw * d + 6:.0f}" y="{y + 86 + r * 70}" width="{cw - 12:.0f}" height="60" rx="8" fill="#FFB347" stroke="{LINE}" stroke-width="3"/>'
                   f'<text x="{x + cw * d + cw / 2:.0f}" y="{y + 124 + r * 70}" font-family="{J}" font-size="22" fill="{LINE}" text-anchor="middle">회의</text>')
    return "".join(out)


def bg_hall(dark=0.0, lights=False):
    out = [f'<rect width="{W}" height="{H}" fill="#E9ECEF"/>',
           f'<rect x="0" y="1500" width="{W}" height="420" fill="#C7CCD2" stroke="{LINE}" stroke-width="8"/>',
           f'<rect x="380" y="640" width="560" height="860" fill="{"#F4EDE0" if lights else "#1E2233"}" stroke="{LINE}" stroke-width="10"/>',
           f'<rect x="420" y="560" width="300" height="70" rx="12" fill="#2F3346" stroke="{LINE}" stroke-width="6"/>'
           f'<text x="570" y="608" font-family="{J}" font-size="38" fill="#FFFFFF" text-anchor="middle">회의실 B</text>',
           f'<rect x="200" y="860" width="150" height="120" rx="12" fill="{RED}" stroke="{LINE}" stroke-width="6"/>'
           f'<text x="275" y="912" font-family="{J}" font-size="28" fill="#FFFFFF" text-anchor="middle">사용 중</text>'
           f'<text x="275" y="952" font-family="{J}" font-size="28" fill="#FFFFFF" text-anchor="middle">넵쮜</text>']
    return "".join(out)


def phone_glow(t, x, y):
    a = 0.6 + 0.3 * math.sin(t * 6)
    return (f'<circle cx="{x}" cy="{y}" r="120" fill="#9FD3F0" opacity="{a * 0.35:.2f}"/>'
            f'<rect x="{x - 26}" y="{y - 46}" width="52" height="92" rx="10" fill="#BFE0F7" stroke="{LINE}" stroke-width="4"/>'
            f'<circle cx="{x - 40}" cy="{y - 110}" r="12" fill="#FFFFFF"/><circle cx="{x + 40}" cy="{y - 110}" r="12" fill="#FFFFFF"/>')


def lying_boss(t, x, y, s=1.0, shock=True):
    """의자 3개 붙여 누운 팀장님 (옆으로 기울인 상반신)"""
    chairs = "".join(f'<rect x="{x - 260 + i * 180}" y="{y + 150}" width="160" height="40" rx="10" fill="#4A5068" stroke="{LINE}" stroke-width="6"/>'
                     f'<rect x="{x - 200 + i * 180}" y="{y + 190}" width="30" height="80" fill="#4A5068" stroke="{LINE}" stroke-width="5"/>' for i in range(3))
    b = boss(t, 0, 0, 1.0, cry=False, stare=shock) if shock else boss_happy(t, 0, 0, 1.0)
    # 머리 이름표는 누우면 세로로 돌아가 안 읽힘 → 빼고, 세워진 이름표를 머리 위에 따로 붙임 (12/4 콘티 점검)
    b = re.sub(r'<rect x="-60" y="-150" width="120" height="44"[^>]*/>\s*<text[^>]*>팀장님</text>', '', b)
    hx, hy = x - 150, y + 40 - 175
    tag = (f'<rect x="{hx - 70}" y="{hy - 26}" width="140" height="52" rx="20" fill="#7A8A9A" stroke="{LINE}" stroke-width="6"/>'
           f'<text x="{hx}" y="{hy + 12}" font-family="{J}" font-size="34" fill="#FFF" text-anchor="middle">팀장님</text>')
    return chairs + f'<g transform="translate({x - 150} {y + 40}) rotate(-72) scale({0.95 * s:.3f})">{b}</g>' + tag


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    drag = abs(math.sin(t * 5))
    if t < S2:  # 1. 캘린더에 가짜 회의 채우는 중
        s += [bg_office(), monitor(cal_screen(fake_n(t)))]
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=EX, up_r=0.4 + 0.3 * drag), 215, 1640, 0.82))
        ov.append(desk_front())
        top.append(sub(t, 0.4, "쓱 쓱", 760, 840, 64, YEL, 6))
        top.append(fake_box(t))
    elif t < S3:  # 2. 노트북 끼고 바쁜 척
        s += [bg_office(), head(820, 1240, 0.75, "flat", "#6B4A3A")]
        bob = abs(math.sin(t * 9)) * 16
        ch.append(place(sq(t, eyes="cool", mouth="omega", tail="wag", extras=EX + ("sunglasses",), up_l=0.5), 360, 1640 - bob, 0.8))
        ov.append(f'<rect x="200" y="{1380 - bob:.0f}" width="190" height="130" rx="10" fill="#B9C2CE" stroke="{LINE}" stroke-width="6" transform="rotate(-10 295 1445)"/>')
        top.append(sub(t, S2 + 0.1, "회의 가요~", 520, 980, 70, "#FFFFFF", -4))
        top.append(sub(t, S2 + 0.6, "(바쁜 척 완료)", 760, 1160, 58, MNT, 4))
        top.append(fake_box(t))
    elif t < S4:  # 3. 빈 회의실에서 혼자 쉬어야지
        s.append(bg_hall())
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=EX + ("sparkle",)), 200, 1660, 0.72))
        top.append(sub(t, S3 + 0.2, "(혼자 쉬어야지~)", 600, 1100, 66, MNT, -3))
    elif t < S5:  # 4. 문 열었는데 어둠 속 폰 불빛
        s += [bg_hall(), phone_glow(t, 720, 1250)]
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX, mo=0.6, eye_s=1.35), 200, 1660, 0.72))
        top.append(sub(t, S4 + 0.3, "(누가 있다)", 660, 1000, 76, MNT, 3, shake=4))
    elif t < S6:  # 5. 불 켜니 누워 있던 팀장님
        s += [bg_hall(lights=True), lying_boss(t, 720, 1200)]
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX, mo=0.7, eye_s=1.4), 170, 1660, 0.64))
        top.append(sub(t, S5 + 0.05, "딸깍", 300, 900, 70, YEL, -6, until=S5 + 0.6))
        top.append(counter_box("어색함", "100%", 540, 1780, bump_at(t, [S5 + 0.3]), -3, w=420))
    elif t < S7:  # 6. 반전: 팀장님 캘린더도 가짜 회의로 꽉
        s.append(bg_hall(lights=True))
        k = pop(t, S6)
        top.append(f'<g transform="translate(540 1100) scale({1.55 * k:.3f}) translate(-260 -190)">'
                   f'<rect x="-20" y="-20" width="560" height="420" rx="16" fill="#2F3346" stroke="{LINE}" stroke-width="7"/>{cal_screen(10, 0, 0, 520, 380, "팀장님")}</g>')
        top.append(sub(t, S6 + 0.7, "(팀장님 캘린더)", 540, 1520, 70, MNT, -3))
    else:  # 7. 반전 한 컷
        s += [bg_hall(lights=True), lying_boss(t, 720, 1200, shock=False)]
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=EX), 205, 1660, 0.64))
        top.append(sub(t, S7 + 0.05, "(큭) 못 본 걸로 하자", 680, 880, 58, YEL, 4))
        top.append(banner(t, S7 + 0.25, "팀장님도 가짜 회의"))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(TAG))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, 24, "fakemeeting", (1.6, 2.8, 4.2, 5.6, 7.0, 8.8, 10.5), DUR)
