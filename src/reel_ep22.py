"""EP.19 후보 1 「생일 롤링페이퍼 마지막 차례일 때」 (약 11초)
0초: 빈칸이 손톱만큼 남은 롤링페이퍼, 넵쮜 펜 들고 덜덜 + 남은 칸 카운터
→ "생신 축하드..." 칸 부족 → 글자가 점점 작아짐 → 남들 뭐 썼나 참고(시청자만 '넵쮜야 생일 축하해'를 읽음)
→ 다들 케이크 들고 등장 "짠! 생일 축하해~" 넵쮜 "누구 생일이에요?"
→ 반전: 롤링페이퍼 맨 위 'To. 넵쮜' → '내 롤링페이퍼였음'"""
import math, os, sys
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, star
from reel_hwacance import YEL, ORG, RED, MNT
from captions import sub, words, pop
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam
from reel_ep4 import boss_bubble
from reel_ep7 import boss
from reel_ep8 import boss_happy
from reel_ep12 import head
from reel_ep17 import my_bubble
from parts_daily import EPN, series_tag, counter_box, bump_at, banner, sweat, run

N = EPN or 19
DUR = 11.0
S2, S3, S4, S5, S6, S7 = 1.9, 3.3, 4.7, 6.2, 7.6, 9.3
EX = ("phones", "noacorn", "nonotes")
MSG = [("넵쮜야 생일 축하해!", "#FFD6E0"), ("늘 고마워 넵쮜 씨", "#D6ECFF"), ("헤드폰 새로 사~", "#DFF5D8"),
       ("넵쮜 생일 최고", "#FFF3B0"), ("올해도 넵!", "#EADCF8"), ("생일 축하 - 팀장", "#FFE2C6")]


def caps(t):
    return (words(t, -2, "생일 롤링페이퍼", 540, 290, 76, ORG, -2) +
            words(t, -2, "마지막 차례일 때", 540, 400, 78, ORG, -2, hl={"마지막": (RED, 1.2)}))


def paper(t, title=False, mine="", mine_size=40, readable=False):
    """롤링페이퍼 (위에서 본 모습). 오른쪽 아래 작은 빈칸만 남음"""
    out = [f'<rect x="90" y="560" width="900" height="1000" rx="12" fill="#FFFDF5" stroke="{LINE}" stroke-width="10"/>']
    if title:
        out.append(f'<text x="540" y="650" font-family="{J}" font-size="72" fill="{RED}" text-anchor="middle">To. 넵쮜</text>')
    else:
        out.append(f'<rect x="110" y="580" width="860" height="110" fill="#E3E7EC"/>'
                   f'<text x="540" y="650" font-family="{J}" font-size="44" fill="#9AA0AA" text-anchor="middle">(접혀 있음)</text>')
    for i, (txt, col) in enumerate(MSG):
        x, y = 130 + (i % 2) * 420, 720 + (i // 2) * 250
        out.append(f'<rect x="{x}" y="{y}" width="400" height="220" rx="18" fill="{col}" stroke="{LINE}" stroke-width="5" transform="rotate({(i % 3 - 1) * 2} {x + 200} {y + 110})"/>')
        if readable:
            out.append(f'<text x="{x + 200}" y="{y + 125}" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="middle">{txt}</text>')
        else:
            out += [f'<path d="M{x + 40} {y + 80 + k * 46} H{x + 340 - k * 50}" stroke="#9AA0AA" stroke-width="12" stroke-linecap="round" opacity="0.6"/>' for k in range(3)]
    # 남은 빈칸 (오른쪽 아래 귀퉁이)
    out.append(f'<rect x="830" y="1460" width="130" height="80" rx="8" fill="#FFFFFF" stroke="{RED}" stroke-width="6" stroke-dasharray="14 8"/>')
    if mine:
        out.append(f'<text x="895" y="1512" font-family="{J}" font-size="{mine_size}" fill="{LINE}" text-anchor="middle">{mine}</text>')
    return "".join(out)


def pen(x, y, rot=-30, shake=0.0, t=0):
    dx = math.sin(t * 50) * shake
    return (f'<g transform="translate({x + dx:.1f} {y}) rotate({rot})"><rect x="-14" y="-200" width="28" height="200" rx="10" fill="#3A6FD8" stroke="{LINE}" stroke-width="6"/>'
            f'<path d="M-14 0 L0 36 L14 0 Z" fill="#F4F1E8" stroke="{LINE}" stroke-width="5"/></g>')


def bg_desk():
    return f'<rect width="{W}" height="{H}" fill="#C9A27A"/>' + "".join(f'<path d="M0 {y} H{W}" stroke="#B58B62" stroke-width="6"/>' for y in range(520, H, 160))


def cake(x, y, s=1.0, t=0):
    fl = 1 + 0.15 * math.sin(t * 20)
    return (f'<g transform="translate({x} {y}) scale({s:.3f})">'
            f'<rect x="-160" y="-60" width="320" height="150" rx="20" fill="#FFF3E6" stroke="{LINE}" stroke-width="8"/>'
            f'<path d="M-160 -20 Q-120 20 -80 -20 Q-40 20 0 -20 Q40 20 80 -20 Q120 20 160 -20" fill="none" stroke="#FF7FA8" stroke-width="12"/>'
            f'<rect x="-10" y="-130" width="20" height="70" fill="#FFE04D" stroke="{LINE}" stroke-width="5"/>'
            f'<ellipse cx="0" cy="-150" rx="{14 * fl:.1f}" ry="{24 * fl:.1f}" fill="#FFB347" stroke="{LINE}" stroke-width="4"/>'
            f'<rect x="-120" y="20" width="240" height="50" rx="10" fill="#FFFFFF" stroke="{LINE}" stroke-width="4"/>'
            f'<text x="0" y="57" font-family="{J}" font-size="32" fill="{RED}" text-anchor="middle">넵쮜 생일</text></g>')


def bg_office_side():
    return (f'<rect width="{W}" height="{H}" fill="#EEF2F5"/>'
            f'<rect x="0" y="1380" width="{W}" height="540" fill="#C9D3DB" stroke="{LINE}" stroke-width="8"/>'
            + "".join(f'<path d="M{x} 560 L{x + 40} 640 L{x + 80} 560" fill="none" stroke="{c}" stroke-width="10"/>' for x, c in ((60, "#FF7FA8"), (200, "#FFE04D"), (340, "#9FC8F0"), (480, "#7FE3C4"), (620, "#FFB347"), (760, "#C9A2F0"), (900, "#FF7FA8"))))


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 빈칸 손톱만큼, 펜 덜덜
        s += [bg_desk(), paper(t)]
        ov.append(pen(900, 1440, -30, 8, t))
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX + ("tear",), mo=0.3, eye_s=1.2), 200, 2140, 0.9))
        top.append(counter_box("남은 칸", "3cm", 760, 1720, bump_at(t, [0.4]), -3, w=420))
    elif t < S3:  # 2. 칸 부족
        s += [bg_desk(), paper(t, mine="생신 축하드", mine_size=40)]
        ov.append(pen(990, 1470, -30, 3, t))
        top.append(sub(t, S2 + 0.2, "(칸 부족)", 540, 1720, 80, MNT, -3, shake=3))
    elif t < S4:  # 3. 글자 점점 작아짐
        k = ease((t - S3) / 1.2)
        s += [bg_desk(), paper(t, mine="생신 축하드립니다", mine_size=40 - 26 * k)]
        ov.append(pen(940, 1490, -30, 2, t))
        top.append(counter_box("글자 크기", f"{max(2, int(20 - 18 * k))}pt", 540, 1720, 1.0, -3, w=420))
    elif t < S5:  # 4. 남들 뭐 썼나 참고 (시청자는 읽힘)
        s += [bg_desk(), paper(t, mine="생신 축하드립니다", mine_size=14, readable=True)]
        ch.append(place(sq(t, eyes="shine", mouth="pout", tail="normal", extras=EX, head_rot=-10 + 20 * math.sin(t * 4)), 820, 2140, 0.9))
        top.append(sub(t, S4 + 0.2, "(남들 뭐 썼나 참고)", 360, 1700, 60, MNT, -3))
    elif t < S6:  # 5. 다들 케이크 들고 등장
        s += [bg_office_side(), head(560, 1130, 0.8, "happy", "#6B4A3A"), boss_happy(t, 840, 1040, 0.85)]
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="normal", extras=EX + ("question",), mo=0.4), 240, 1620, 0.78))
        ov.append(cake(700, 1450, 0.9, t))
        top.append(sub(t, S5 + 0.05, "짠! 생일 축하해~", 700, 860, 74, YEL, 4))
        top.append(my_bubble(t, S5 + 0.7, "누구 생일이에요?", 380, 1000, 56))
    elif t < S7:  # 6. 반전: 접힌 부분 펴짐 → To. 넵쮜
        s += [bg_desk(), paper(t, title=t > S6 + 0.5, mine="생신 축하드립니다", mine_size=14, readable=True)]
        if t > S6 + 0.5:
            top.append(f'<ellipse cx="540" cy="630" rx="250" ry="70" fill="none" stroke="{RED}" stroke-width="12" transform="rotate(-3 540 630)"/>')
        top.append(sub(t, S6 + 0.9, "(오늘 넵쮜 생일)", 540, 1720, 74, MNT, -3))
    else:  # 7. 반전 한 컷
        s += [bg_office_side(), head(560, 1130, 0.8, "happy", "#6B4A3A"), boss_happy(t, 840, 1040, 0.85)]
        ch.append(place(sq(t, eyes="spiral", mouth="o", tail="wag", extras=EX + ("tear",), mo=0.5), 240, 1620, 0.78))
        ov.append(cake(700, 1450, 0.9, t))
        top.append(sub(t, S7 + 0.05, "(큭) 생신이래", 820, 860, 62, YEL, 4))
        top.append(banner(t, S7 + 0.25, "내 롤링페이퍼였음"))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(N))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, N, "rolling", (1.2, 2.8, 4.3, 5.6, 7.1, 8.8, 10.5), DUR)
