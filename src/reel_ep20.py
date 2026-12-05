"""EP.20 「옆자리 키보드 소리가 갑자기 빨라질 때」 (약 11초)
0초: 옆자리 팀장님 키보드 폭주 + 분당 타수 카운터 급상승, 넵쮜 화들짝
→ 넵쮜도 바쁜 척 따라 침 → 사무실 전체 전염 → 13:59:58 팀장님 눈빛 → "제가 도와드릴까요?!" "잠깐만!!"
→ 반전: 팀장님 모니터 '예매 완료 R석 2매' → 사무실 전체가 티켓팅 응원단이었음"""
import math, os, sys
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, star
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

N = EPN or 20
DUR = 11.0
S2, S3, S4, S5, S6, S7 = 2.0, 3.4, 4.8, 6.2, 7.6, 9.3
NX, NY, NS = 270, 1560, 0.78
EX = ("phones", "noacorn", "nonotes")


def caps(t):
    return (words(t, -2, "옆자리 키보드 소리가", 540, 290, 74, ORG, -2) +
            words(t, -2, "갑자기 빨라질 때", 540, 400, 76, ORG, -2, hl={"빨라질": (RED, 1.2)}))


def taps(t, x, y, size=62, col=YEL, rot=4):
    """타다닥 의성어 (흔들림)"""
    k = int(t * 12) % 3
    txt = ("타다닥", "다다닥", "타닥타닥")[k]
    return sub(t, -2, txt, x, y, size, col, rot, shake=5)


def bg_two_desks():
    """넵쮜(왼쪽) · 팀장님(오른쪽) 나란히 앉은 사무실"""
    return (f'<rect width="{W}" height="{H}" fill="#EEF2F5"/>'
            f'<rect x="0" y="1380" width="{W}" height="540" fill="#C9D3DB" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="80" y="560" width="300" height="200" rx="10" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
            f'<path d="M110 730 L180 640 L230 690 L270 660 L350 730 Z" fill="#9FC8F0"/>'
            f'<rect x="530" y="1000" width="20" height="520" fill="#AEB8C4" stroke="{LINE}" stroke-width="6"/>')   # 파티션


def monitor_back(x, y, s=1.0):
    """모니터 뒷면 (화면 안 보임)"""
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><rect x="-150" y="-110" width="300" height="200" rx="16" fill="#2F3346" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="-20" y="90" width="40" height="70" fill="#4A5068" stroke="{LINE}" stroke-width="6"/></g>')


def desk_long():
    return (f'<rect x="-20" y="1500" width="{W + 40}" height="60" rx="10" fill="#C9A27A" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="20" y="1560" width="{W - 40}" height="360" fill="#B58B62" stroke="{LINE}" stroke-width="8"/>')


def keyboard(x, y, t, s=1.0, fast=True):
    k = int(t * (24 if fast else 6))
    keys = "".join(f'<rect x="{-130 + c * 44}" y="{-24 + r * 26}" width="38" height="22" rx="5" fill="{"#FFE04D" if (c * 3 + r * 5 + k) % 7 == 0 else "#FFFFFF"}" stroke="{LINE}" stroke-width="3"/>'
                   for r in range(2) for c in range(6))
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><rect x="-150" y="-40" width="300" height="84" rx="12" fill="#D5DAE2" stroke="{LINE}" stroke-width="6"/>{keys}</g>')


def wpm_boss(t):
    """팀장님 분당 타수: 0초부터 이미 높고 계속 오름"""
    return int(320 + 140 * t) if t < S4 else int(320 + 140 * S4 + 300 * (t - S4))


def office_wide(t):
    """사무실 전체: 동료 3명 + 넵쮜, 모두 타다닥"""
    out = [f'<rect width="{W}" height="{H}" fill="#E8EDF2"/>',
           f'<rect x="0" y="1300" width="{W}" height="620" fill="#C9D3DB" stroke="{LINE}" stroke-width="8"/>']
    for i, (x, y) in enumerate(((200, 820), (540, 820), (880, 820))):
        bob = abs(math.sin(t * 22 + i)) * 8
        out.append(head(x, y - bob, 0.9, "stare", hair=("#4A4F5E", "#6B4A3A", "#2E3047")[i]))
        out.append(f'<rect x="{x - 170}" y="1030" width="340" height="50" rx="10" fill="#C9A27A" stroke="{LINE}" stroke-width="7"/>')
        out.append(monitor_back(x, 960, 0.85))
    return "".join(out)


def ticket_screen(t, t0):
    s = pop(t, t0)
    if s <= 0:
        return ""
    conf = "".join(star((150 + (i * 53) % 90) if i % 2 else (850 + (i * 41) % 90), 800 + (i * 89) % 600 + 30 * math.sin(t * 6 + i), 22 + (i % 3) * 8,
                        ("#FFD25A", "#FF7FA8", "#7FE3C4", "#9FC8F0")[i % 4]) for i in range(12))
    return (f'<g transform="translate(540 1100) scale({s:.3f}) translate(-540 -1100)">'
            f'<rect x="90" y="640" width="900" height="900" rx="30" fill="#2F3346" stroke="{LINE}" stroke-width="10"/>'
            f'<rect x="120" y="670" width="840" height="780" rx="12" fill="#FFFFFF"/>'
            f'<rect x="120" y="670" width="840" height="80" fill="#7A5AF0"/>'
            f'<text x="160" y="726" font-family="{J}" font-size="40" fill="#FFFFFF">티켓 예매</text>'
            f'<text x="540" y="930" font-family="{J}" font-size="110" fill="{RED}" text-anchor="middle">예매 완료!</text>'
            f'<rect x="230" y="1010" width="620" height="200" rx="26" fill="#F3EEFF" stroke="{LINE}" stroke-width="6"/>'
            f'<text x="540" y="1095" font-family="{J}" font-size="58" fill="{LINE}" text-anchor="middle">연말 콘서트</text>'
            f'<text x="540" y="1175" font-family="{J}" font-size="66" fill="#7A5AF0" text-anchor="middle">R석 2매</text>'
            f'<text x="540" y="1330" font-family="{J}" font-size="44" fill="#7A6A50" text-anchor="middle">대기 38,201명 뚫고 성공</text>'
            f'{conf}</g>')


def wclock(txt, x, y, s=1.0, col="#FF8F8F"):
    """넓은 디지털 시계 (초까지)"""
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><rect x="-230" y="-70" width="460" height="140" rx="26" fill="#2F3346" stroke="{LINE}" stroke-width="8"/>'
            f'<text x="0" y="36" font-family="{J}" font-size="92" fill="{col}" text-anchor="middle">{txt}</text></g>')


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    typing = abs(math.sin(t * 34))
    if t < S2:  # 1. 옆자리 키보드 폭주
        s += [bg_two_desks(), boss(t, 800, 1190, 0.85, cry=False, stare=True), monitor_back(260, 1330, 0.9)]
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX, mo=0.4, eye_s=1.25, head_rot=10, head_dx=20), NX, NY, NS))
        ov += [desk_long(), keyboard(800, 1470, t), keyboard(270, 1470, t, fast=False)]
        top.append(taps(t, 820, 870))
        top.append(counter_box("팀장님 타수", f"{wpm_boss(t)}타", 540, 640, 1 + 0.06 * typing, -3, w=560))
        top.append(sub(t, 1.0, "(무슨 사고 터졌나?)", 350, 1700, 66, MNT, -3))
    elif t < S3:  # 2. 넵쮜도 바쁜 척
        s += [bg_two_desks(), boss(t, 800, 1190, 0.85, cry=False, stare=True), monitor_back(260, 1330, 0.9)]
        ch.append(place(sq(t, eyes="angry", mouth="pout", tail="puff", extras=EX + ("speed",),
                           up_l=0.2 + 0.35 * typing, up_r=0.2 + 0.35 * (1 - typing)), NX, NY - 10 * typing, NS))
        ov += [desk_long(), keyboard(800, 1470, t), keyboard(270, 1470, t)]
        top.append(taps(t, 820, 980))
        top.append(taps(t + 0.13, 260, 900, 56, "#FFFFFF", -4))
        top.append(counter_box("팀장님", f"{wpm_boss(t)}타", 540, 600, 1.0, -3, w=460))
        top.append(counter_box("넵쮜", f"{int(120 + 260 * (t - S2))}타", 540, 750, 1.0, 3, w=460, vcol="#E08A2E"))
        top.append(sub(t, S2 + 0.1, "(일단 나도 바쁜 척)", 540, 1700, 70, MNT, -3))
    elif t < S4:  # 3. 사무실 전체 전염
        s.append(office_wide(t))
        ch.append(place(sq(t, eyes="angry", mouth="pout", tail="puff", extras=EX + ("speed",),
                           up_l=0.2 + 0.35 * typing, up_r=0.2 + 0.35 * (1 - typing)), 540, 1640, 0.6))
        ov.append(f'<rect x="300" y="1560" width="480" height="60" rx="10" fill="#C9A27A" stroke="{LINE}" stroke-width="7"/>')
        for i, (x, y) in enumerate(((200, 1130), (880, 1130), (540, 1180))):
            top.append(taps(t + i * 0.21, x, y, 54, ("#FFFFFF", YEL, "#C9F0E0")[i], (4, -4, 2)[i]))
        n = int(1400 + 900 * (t - S3))
        top.append(counter_box("사무실 전체", f"{n:,}타", 540, 620, bump_at(t, [S3 + 0.4, S3 + 0.8]), -3, w=600))
        top.append(sub(t, S3 + 0.2, "(전염됨)", 540, 1820, 70, MNT, 3))
    elif t < S5:  # 4. 13:59:5x 팀장님 눈빛
        sec = min(59, 57 + int((t - S4) / 0.5))
        zz = 1 + 0.25 * ease((t - S4) / 1.2)
        s.append(f'<rect width="{W}" height="{H}" fill="#EEF2F5"/>')
        s.append(f'<g transform="translate(540 1150) scale({zz:.3f}) translate(-540 -1150)">' + boss(t, 540, 1150, 1.3, cry=False, stare=True) + '</g>')
        s.append(sweat(t, 700, 900, 1.2))
        top.append(wclock(f"13:59:{sec}", 540, 640))
        top.append(taps(t, 820, 1700, 80))
        top.append(sub(t, S4 + 0.2, "(눈빛이 심상치 않다)", 380, 1820, 66, MNT, -3))
    elif t < S6:  # 5. "제가 도와드릴까요?!" → "잠깐만!!"
        s += [bg_two_desks(), boss(t, 800, 1190, 0.85, cry=False, stare=True), monitor_back(260, 1330, 0.9)]
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="wag", extras=EX, mo=0.5, up_r=0.9, head_rot=10, head_dx=20), NX, NY, NS))
        ov += [desk_long(), keyboard(800, 1470, t), keyboard(270, 1470, t, fast=False)]
        top.append(my_bubble(t, S5, "제가 도와드릴까요?!", 520, 900, 58))
        top.append(boss_bubble(t, S5 + 0.7, "잠깐만!!!", cps=20, angry=True))
        top.append(wclock("14:00:00", 800, 1700, 0.7))
    elif t < S7:  # 6. 반전: 팀장님 모니터
        s.append(f'<rect width="{W}" height="{H}" fill="#EEF2F5"/>')
        top.append(ticket_screen(t, S6))
        top.append(sub(t, S6 + 0.4, "(팀장님 모니터)", 540, 1680, 70, MNT, -3))
    else:  # 7. 반전 한 컷
        s += [bg_two_desks(), boss_happy(t, 800, 1190 - abs(math.sin(t * 9)) * 20, 0.85), monitor_back(260, 1330, 0.9)]
        ch.append(place(sq(t, eyes="spiral", mouth="sad", tail="droop", extras=EX + ("tear",)), NX, NY, NS))
        ov += [desk_long(), keyboard(800, 1470, t, fast=False), keyboard(270, 1470, t, fast=False)]
        top.append(sub(t, S7 + 0.05, "(아싸!)", 830, 830, 76, YEL, 6))
        top.append(sub(t, S7 + 0.1, "(우리는 왜 같이 쳤나)", 330, 930, 54, MNT, -3))
        top.append(banner(t, S7 + 0.3, "팀장님 티켓팅 성공"))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(N))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, N, "typing", (1.5, 2.9, 4.3, 5.8, 7.2, 8.8, 10.5), DUR)
