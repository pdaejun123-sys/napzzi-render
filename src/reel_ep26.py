"""트렌드 후보 3 「오후 3시, 우리 팀 셋로그」 (약 11초) — 3분할 '셋로그' 포맷 트렌드(2026-11 릴스)
0초: 화면 3분할(넵쮜 / 대리님 / 팀장님) 같은 시각 15:00, 넵쮜는 타닥타닥 열일, 대리님은 몰래 장바구니, 팀장님은 진지하게 모니터 응시
→ 15:00:05 넵쮜 하품, 대리님 '결제 완료', 팀장님 더 가까이 → 팀장님 입 가리고 (큭) → 팀장님 화면에서 하트가 퐁퐁
→ 반전: 팀장님 모니터 = '신입 넵쮜' 릴스 + [팔로잉] → 넵쮜 폰 알림 '팀장님이 팔로우했습니다' → '팀장님이 이 계정 봄'"""
import math, os, sys
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, RED, MNT
from captions import sub, words, pop
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam
from reel_ep7 import boss
from reel_ep8 import boss_happy
from reel_ep12 import head
from squirrel2 import heart
from parts_daily import EPN, series_tag, counter_box, bump_at, banner, sweat, run

TAG = EPN or 21
DUR = 11.0
S2, S3, S4, S5, S6 = 2.5, 4.5, 6.3, 7.8, 9.3
EX = ("phones", "noacorn", "nonotes")
PY = [540, 920, 1300]          # 패널 위쪽 y
PH = 360
COLS = ["#FFF3D6", "#E3F0FF", "#EEE8F8"]


def caps(t):
    return (words(t, -2, "오후 3시 같은 시간,", 540, 290, 76, ORG, -2, hl={"같은": (RED, 1.2)}) +
            words(t, -2, "우리 팀은 뭐 할까?", 540, 400, 76, ORG, -2))


def clock_box(t, y=1780):
    sec = min(59, int(t * 1.2))
    return counter_box("지금", f"15:00:{sec:02d}", 540, y, 1.0, -3, w=520, vsize=70)


def panel_bg(i, label):
    y = PY[i]
    return (f'<rect x="40" y="{y}" width="1000" height="{PH}" rx="22" fill="{COLS[i]}" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="40" y="{y + PH - 70}" width="1000" height="70" fill="#C9A27A" stroke="{LINE}" stroke-width="6"/>'
            f'<rect x="60" y="{y + 16}" width="170" height="54" rx="18" fill="#2F3346"/>'
            f'<text x="145" y="{y + 54}" font-family="{J}" font-size="34" fill="#FFFFFF" text-anchor="middle">{label}</text>')


def mini_monitor(x, y, inner, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><rect x="-150" y="-110" width="300" height="200" rx="12" fill="#2F3346" stroke="{LINE}" stroke-width="6"/>'
            f'<rect x="-134" y="-94" width="268" height="168" fill="#FFFFFF"/>{inner}'
            f'<rect x="-15" y="90" width="30" height="40" fill="#4A5068" stroke="{LINE}" stroke-width="4"/></g>')


def cart_inner(paid=False):
    if paid:
        return (f'<rect x="-134" y="-94" width="268" height="168" fill="#DFF5D8"/>'
                f'<text x="0" y="0" font-family="{J}" font-size="40" fill="#2F8F3A" text-anchor="middle">결제 완료</text>')
    return (f'<rect x="-134" y="-94" width="268" height="36" fill="#FFD6E0"/>'
            f'<text x="-120" y="-68" font-family="{J}" font-size="24" fill="{LINE}">장바구니 (7)</text>'
            + "".join(f'<rect x="{-110 + i * 80}" y="-40" width="60" height="70" rx="6" fill="{c}" stroke="{LINE}" stroke-width="3"/>' for i, c in enumerate(("#FF8A5B", "#9FC8F0", "#FFE04D"))))


def excel_inner():
    return "".join(f'<path d="M-134 {-60 + r * 30} H134" stroke="#C9D3CC" stroke-width="3"/>' for r in range(5)) + \
           f'<rect x="-134" y="-94" width="268" height="30" fill="#3E8E5E"/>'


def reel_inner(t, big=False):
    """팀장님 화면: 넵쮜 계정 릴스 (일반 SNS 화면)"""
    hb = 1 + 0.2 * abs(math.sin(t * 8))
    return (f'<rect x="-134" y="-94" width="268" height="168" fill="#1E2233"/>'
            f'<rect x="-60" y="-90" width="120" height="160" fill="#FFF6EA"/>'
            f'<circle cx="0" cy="-20" r="34" fill="#E9A867" stroke="{LINE}" stroke-width="3"/>'
            f'<text x="0" y="50" font-family="{J}" font-size="16" fill="{LINE}" text-anchor="middle">신입 넵쮜</text>'
            f'<g transform="translate(95 20) scale({0.5 * hb:.2f})">{heart(0, 0, 40, "#FF4D6D")}</g>')


def nep_panel(t, i, mode):
    x, y = 300, PY[i] + PH - 30
    if mode == "work":
        tap = abs(math.sin(t * 30))
        return place(sq(t, eyes="angry", mouth="pout", tail="normal", extras=EX + ("speed",), up_l=0.3 + 0.3 * tap, up_r=0.3 + 0.3 * (1 - tap)), x, y, 0.36)
    if mode == "yawn":
        return place(sq(t, eyes="closed", mouth="o", tail="normal", extras=EX, mo=0.9, up_r=0.8), x, y, 0.36)
    if mode == "phone":
        return place(sq(t, eyes="shine", mouth="omega", tail="normal", extras=EX + ("phone",)), x, y, 0.36)
    return place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX + ("phone",), mo=0.7, eye_s=1.4), x, y, 0.36)


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    s.append(f'<rect width="{W}" height="{H}" fill="#EEF2F5"/>')
    if t < S5:
        s += [panel_bg(0, "넵쮜"), panel_bg(1, "대리님"), panel_bg(2, "팀장님")]
        # 넵쮜 패널
        nmode = "work" if t < S2 else ("yawn" if t < S3 else "phone")
        s.append(mini_monitor(700, PY[0] + 170, excel_inner(), 0.9))
        ch.append(nep_panel(t, 0, nmode))
        if t < S2:
            top.append(sub(t, -2, "타닥타닥", 520, PY[0] + 120, 48, YEL, 4, shake=3))
        elif t < S3:
            top.append(sub(t, S2, "하암~", 520, PY[0] + 120, 52, "#FFFFFF", -4))
        # 대리님 패널
        s.append(head(300, PY[1] + 190, 0.62, "happy" if t >= S2 else "flat", "#6B4A3A"))
        s.append(mini_monitor(700, PY[1] + 170, cart_inner(paid=t >= S2), 0.9))
        # 팀장님 패널
        lean = 40 * ease((t - S2) / 1.5) if t >= S2 else 0
        if t < S3:
            s.append(boss(t, 320 + lean, PY[2] + 170, 0.5, cry=False, stare=True))
        else:
            s.append(boss_happy(t, 320 + lean, PY[2] + 170, 0.5))
            top.append(sub(t, S3, "(큭)", 180, PY[2] + 110, 52, YEL, -6))
        s.append(mini_monitor(720, PY[2] + 170, reel_inner(t) if t >= S4 else f'<rect x="-134" y="-94" width="268" height="168" fill="#1E2233"/>', 0.9))
        if t >= S4:
            for k in range(3):
                ph = (t * 1.2 + k / 3) % 1
                top.append(f'<g transform="translate({760 + k * 40} {PY[2] + 60 - ph * 120:.0f}) scale(0.6)" opacity="{1 - ph:.2f}">{heart(0, 0, 40, "#FF4D6D")}</g>')
        if S2 <= t < S3:
            top.append(sub(t, S2 + 0.3, "(더 가까이)", 600, PY[2] + 60, 48, MNT, 3))
        top.append(clock_box(t))
    elif t < S6:  # 반전 직전: 팀장님 모니터 크게
        k = pop(t, S5)
        top.append(f'<g transform="translate(540 1080) scale({3.0 * k:.3f})">{mini_monitor(0, 0, reel_inner(t))}'
                   f'<rect x="40" y="40" width="90" height="28" rx="10" fill="#3A6FD8"/><text x="85" y="61" font-family="{J}" font-size="18" fill="#FFFFFF" text-anchor="middle">팔로잉</text></g>')
        top.append(sub(t, S5 + 0.4, "(팀장님 모니터)", 540, 1560, 70, MNT, -3))
    else:  # 반전 한 컷: 넵쮜 폰 알림
        s += [panel_bg(0, "넵쮜"), panel_bg(2, "팀장님")]
        ch.append(nep_panel(t, 0, "shock"))
        s.append(boss_happy(t, 320, PY[2] + 170, 0.5))
        s.append(mini_monitor(720, PY[2] + 170, reel_inner(t), 0.9))
        top.append(f'<g transform="translate(540 {PY[1] + 180}) scale({pop(t, S6):.3f})"><rect x="-430" y="-80" width="860" height="160" rx="30" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
                   f'<circle cx="-350" cy="0" r="44" fill="#B9C2CE" stroke="{LINE}" stroke-width="5"/>'
                   f'<text x="-280" y="-10" font-family="{J}" font-size="40" fill="{LINE}">팀장님이 회원님을</text>'
                   f'<text x="-280" y="45" font-family="{J}" font-size="40" fill="{LINE}">팔로우하기 시작했습니다</text></g>')
        top.append(banner(t, S6 + 0.35, "팀장님이 이 계정 봄"))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(TAG))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, 26, "setlog", (1.0, 2.8, 4.0, 5.4, 7.0, 8.6, 10.3), DUR)
