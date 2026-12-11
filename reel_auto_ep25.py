"""EP.25 자동 편 「회의 들어갔는데 아는 얼굴이 하나도 없을 때」 (약 11초)
0초: 회의실 3, 발표가 막 시작됨. 넵쮜가 둘러보는데 낯선 얼굴뿐 + '아는 얼굴 0명' 카운터
→ 슬쩍 일어나려다 다 쳐다봐서 도로 앉음 → 끄덕끄덕 메모하는 척(끄덕 카운터) → 14:27 땀
→ 발표자 "신입분 생각은요?" "넵! 지게차 좋습니다!" → 폰 캘린더 '14:00 팀 회의 · 회의실 3' (분명 맞는데...?)
→ 반전(노래 8.42초): 문 열고 팀장님 "(큭) 그거 내일이야" → '우리 팀 회의는 내일'"""
import math, os, sys
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, RED, MNT
from captions import sub, words, pop
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam
from reel_ep4 import boss_bubble
from reel_ep7 import clock
from reel_ep8 import boss_happy
from reel_ep12 import head
from reel_ep17 import my_bubble
from parts_daily import EPN, series_tag, counter_box, bump_at, banner, sweat, run

N = EPN or 25
DUR = 11.0
S2, S3, S4, S5, S6, S7 = 1.5, 2.7, 3.9, 5.3, 6.9, 8.42  # S7 = 「비도 오고 그래서」 8.42초
NX, NY, NS = 290, 1560, 0.78
EX = ("phones", "noacorn", "nonotes")
SCAN = [0.15, 0.55, 0.95]          # 낯선 얼굴 하나씩 확인
STRANGERS = ((560, 1240, "#6B4A3A"), (760, 1220, "#B98A4A"), (960, 1240, "#2E3047"))


def caps(t):
    return (words(t, -2, "회의 들어갔는데", 540, 290, 74, ORG, -2) +
            words(t, -2, "아는 얼굴이 하나도 없을 때", 540, 400, 70, ORG, -2, hl={"하나도": (RED, 1.2)}))


def bg_room(sign=True):
    base = (f'<rect width="{W}" height="{H}" fill="#E9ECEF"/>'
            f'<rect x="0" y="1180" width="{W}" height="740" fill="#C7CCD2"/>')
    if not sign:
        return base
    return base + (f'<rect x="70" y="470" width="240" height="100" rx="10" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
            f'<text x="190" y="538" font-family="{J}" font-size="50" fill="{LINE}" text-anchor="middle">회의실 3</text>')


def tv():
    out = [f'<rect x="420" y="560" width="600" height="380" rx="16" fill="#2E3047" stroke="{LINE}" stroke-width="9"/>',
           f'<rect x="442" y="582" width="556" height="336" fill="#FFFFFF"/>',
           f'<text x="466" y="640" font-family="{J}" font-size="38" fill="{LINE}">물류센터 동선 개선안</text>',
           '<path d="M466 656 H970" stroke="#2E9E6A" stroke-width="5"/>']
    for i, (x, y) in enumerate(((520, 820), (640, 740), (760, 800), (880, 700))):
        out.append(f'<rect x="{x - 40}" y="{y - 40}" width="80" height="80" rx="8" fill="#F2C94C" stroke="{LINE}" stroke-width="4"/>')
    out.append('<path d="M520 820 L640 740 L760 800 L880 700" fill="none" stroke="#E2453C" stroke-width="6" stroke-dasharray="14 10"/>')
    return "".join(out)


def strangers(t, mood="flat", sw=False, nod=False):
    out = []
    for i, (x, y, hair) in enumerate(STRANGERS):
        dy = 8 * abs(math.sin(t * 9 + i)) if nod else 0
        out.append(head(x, y + dy, 0.75, mood, hair=hair, skin=("#F1D3B8", "#E8C4A0", "#D9B79A")[i]))
        if sw:
            out.append(sweat(t, x + 70, y - 70, 0.6, 1))
    return "".join(out)


def table_front(memo=None):
    s = (f'<rect x="-20" y="1480" width="{W + 40}" height="70" rx="12" fill="#C9A27A" stroke="{LINE}" stroke-width="8"/>'
         f'<rect x="20" y="1550" width="{W - 40}" height="380" fill="#B58B62" stroke="{LINE}" stroke-width="8"/>'
         f'<path d="M820 1440 L870 1440 L864 1488 L826 1488 Z" fill="#FFFFFF" stroke="{LINE}" stroke-width="5"/>')
    if memo:
        s += (f'<g transform="translate(560 1360) rotate(-6)"><rect x="0" y="0" width="230" height="130" rx="8" fill="#FFF6B0" stroke="{LINE}" stroke-width="6"/>'
              f'<text x="20" y="56" font-family="{J}" font-size="36" fill="{LINE}">{memo[0]}</text>'
              f'<text x="20" y="104" font-family="{J}" font-size="36" fill="{LINE}">{memo[1]}</text></g>')
    return s


def face_count(t):
    return counter_box("아는 얼굴", "0명", 790, 1700, bump_at(t, SCAN), 4, w=420)


def nod_n(t):
    return max(0, min(52, int((t - S3) / 0.12) + 1))


def nod_count(t):
    hits = [S3 + k * 0.12 for k in range(60)]
    return counter_box("끄덕", f"{nod_n(t)}회", 790, 1700, bump_at(t, hits, 0.15, 0.08), 4, w=380)


def presenter_bubble(t, t0, text):
    return boss_bubble(t, t0, text, cps=20, angry=False).replace(">팀장님<", ">발표자<")


def calendar(t, t0):
    s = pop(t, t0)
    if s <= 0:
        return ""
    return (f'<g transform="translate(540 1080) scale({s:.3f}) translate(-540 -1080)">'
            f'<rect x="230" y="560" width="620" height="1000" rx="70" fill="#2E3047" stroke="{LINE}" stroke-width="10"/>'
            f'<rect x="262" y="640" width="556" height="850" rx="20" fill="#FFFFFF"/>'
            f'<rect x="262" y="640" width="556" height="100" fill="#3A6FD8"/>'
            f'<text x="300" y="708" font-family="{J}" font-size="48" fill="#FFFFFF">내 일정</text>'
            f'<text x="300" y="830" font-family="{J}" font-size="40" fill="#9AA0AA">12:00  점심</text>'
            f'<rect x="290" y="890" width="500" height="200" rx="18" fill="#DDE8FF" stroke="#3A6FD8" stroke-width="5"/>'
            f'<text x="320" y="965" font-family="{J}" font-size="54" fill="{LINE}">14:00 팀 회의</text>'
            f'<text x="320" y="1050" font-family="{J}" font-size="50" fill="{RED}">회의실 3</text>'
            f'<text x="300" y="1180" font-family="{J}" font-size="40" fill="#9AA0AA">18:00  퇴근</text></g>')


def door_boss(t):
    return (f'<rect x="740" y="540" width="320" height="700" fill="#5A4636" stroke="{LINE}" stroke-width="9"/>'
            f'<rect x="760" y="560" width="280" height="680" fill="#F7F3EA"/>'
            + boss_happy(t, 900, 980, 0.62) +
            f'<path d="M740 540 L640 600 L640 1300 L740 1240 Z" fill="#C9A27A" stroke="{LINE}" stroke-width="8"/>'
            f'<circle cx="665" cy="930" r="12" fill="#F2C94C" stroke="{LINE}" stroke-width="4"/>')


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 발표 시작, 둘러보니 낯선 얼굴뿐
        s += [bg_room(), tv(), clock("14:01", 190, 700, s=0.75), strangers(t)]
        look = math.sin(t * 5) * 10
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX, mo=0.3, eye_s=1.2, head_rot=look), NX, NY, NS))
        ov.append(table_front())
        top.append(sub(t, 0.1, "자, 시작하겠습니다~", 720, 1030, 54, "#FFFFFF", -3))
        top.append(sub(t, 0.6, "(누구세요...?)", 300, 1010, 62, MNT, -4))
        top.append(face_count(t))
    elif t < S3:  # 2. 슬쩍 나가려다 다 쳐다봄
        p = ease((t - S2) / 0.4)
        s += [bg_room(), tv(), clock("14:03", 190, 700, s=0.75), strangers(t, "stare")]
        ch.append(place(sq(t, eyes="shock", mouth="pout", tail="puff", extras=EX + ("tear",), eye_s=1.1), NX, NY - 70 * p, NS))
        ov.append(table_front())
        top.append(sub(t, S2 + 0.05, "슬쩍...", 300, 1000, 70, "#FFFFFF", -4))
        top.append(sub(t, S2 + 0.5, "(다 쳐다봄)", 720, 1030, 62, MNT, 3, shake=2))
        top.append(face_count(t))
    elif t < S4:  # 3. 도로 앉아서 끄덕끄덕 메모
        nod = abs(math.sin(t * 13))
        s += [bg_room(), tv(), clock("14:12", 190, 700, s=0.75), strangers(t)]
        ch.append(place(sq(t, eyes="shine", mouth="flat", tail="normal", extras=EX, head_dy=22 * nod, up_r=0.25), NX, NY, NS))
        ov.append(table_front(("물류...?", "동선...?")))
        top.append(sub(t, S3 + 0.1, "(도로 앉음)", 300, 1000, 62, MNT, -4))
        top.append(sub(t, S3 + 0.4, "끄덕끄덕", 560, 1250, 56, YEL, 4))
        top.append(nod_count(t))
    elif t < S5:  # 4. 14:27, 끄덕 폭주 + 땀
        nod = abs(math.sin(t * 18))
        s += [bg_room(), tv(), clock("14:27", 190, 700, s=0.75), strangers(t, sw=False, nod=True)]
        ch.append(place(sq(t, eyes="spiral", mouth="sad", tail="puff", extras=EX + ("tear",), head_dy=26 * nod, up_r=0.3), NX, NY, NS))
        ov.append(table_front(("지게차...?", "팔레트...?")))
        top.append(sweat(t, 420, 1010, 0.8, 2))
        top.append(sub(t, S4 + 0.15, "(일단 다 적음)", 300, 960, 62, MNT, -4))
        top.append(nod_count(t))
    elif t < S6:  # 5. "신입분 생각은요?" → "넵! 지게차 좋습니다!"
        s += [bg_room(False), tv(), strangers(t, "happy" if t > S5 + 1.0 else "stare")]
        ch.append(place(sq(t, eyes="shine", mouth="grin", tail="wag", extras=EX + ("tear",), up_r=0.9), NX, NY, NS))
        ov.append(table_front(("지게차...?", "팔레트...?")))
        top.append(presenter_bubble(t, S5, "신입분 생각은요?"))
        top.append(my_bubble(t, S5 + 0.6, "넵! 지게차 좋습니다!", 560, 980, 56))
        top.append(sub(t, S5 + 1.0, "오~", 900, 1110, 60, "#FFFFFF", 5))
        top.append(nod_count(t))
    elif t < S7:  # 6. 폰 캘린더: 분명 맞는데...?
        s.append(bg_room())
        top.append(calendar(t, S6))
        top.append(sub(t, S6 + 0.6, "(분명 맞는데...?)", 540, 1680, 66, MNT, -3))
    else:  # 7. 반전 한 컷
        s += [bg_room(False), door_boss(t), strangers(t, "happy")]
        ch.append(place(sq(t, eyes="blank", mouth="o", tail="droop", extras=EX, mo=0.4), NX, NY, NS))
        ov.append(table_front(("지게차...?", "팔레트...?")))
        top.append(boss_bubble(t, S7, "(큭) 그거 내일이야", cps=30, angry=False))
        top.append(banner(t, S7 + 0.2, "우리 팀 회의는 내일", size=88))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(N))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, N, "wrongmeeting", (0.9, 2.3, 3.5, 4.8, 6.3, 8.0, 10.0), DUR)
