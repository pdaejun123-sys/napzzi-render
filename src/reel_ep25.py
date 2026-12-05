"""트렌드 후보 2 「보고서를 3초 만에 끝냈을 때」 (약 11초) — 2026 올해의 단어 '토큰맥싱·워크슬롭'(AI로 일 처리) 번역
0초: 모니터 AI 창 "보고서 10장 써줘" → 글자가 쏟아지는 중, 넵쮜 의자 젖히고 선글라스 + 작성 시간 카운터
→ 프린터 10장 촤르륵 → 팀장님께 제출, 팀장님 넘기는 속도 "(들킬까 봐 두근)" → "피드백 메일 보냈어"
→ 메일: "좋은 보고서네요! 다음은 개선점 3가지입니다:" (어디서 많이 본 말투)
→ 반전: 팀장님 모니터에도 같은 AI 창 "피드백 써줘" → 'AI가 쓰고 AI가 검토함'"""
import math, os, sys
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
from reel_ep14b import monitor, desk_front, MX, MY, MW, MH
from parts_daily import EPN, series_tag, counter_box, bump_at, banner, sweat, run

TAG = EPN or 21
DUR = 11.0
S2, S3, S4, S5, S6, S7 = 1.9, 3.3, 4.7, 6.2, 7.6, 9.3
EX = ("phones", "noacorn", "nonotes")


def caps(t):
    return (words(t, -2, "보고서를", 540, 290, 80, ORG, -2) +
            words(t, -2, "3초 만에 끝냈을 때", 540, 400, 78, ORG, -2, hl={"3초": (RED, 1.3)}))


def ai_screen(t, prompt, x=MX, y=MY, w=MW, h=MH, flow=True, size=1.0):
    k = int(t * 30)
    lines = "".join(f'<rect x="{x + 30}" y="{y + 130 + i * 30 * size:.0f}" width="{(w - 80) * (0.5 + 0.5 * ((i * 37 + (k if flow else 0)) % 10) / 10):.0f}" height="{14 * size:.0f}" rx="6" fill="#C9D3E0"/>' for i in range(int(7 if flow else 4)))
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FFFFFF"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{44 * size:.0f}" fill="#7A5AF0"/>'
            f'<text x="{x + 14}" y="{y + 31 * size:.0f}" font-family="{J}" font-size="{26 * size:.0f}" fill="#FFFFFF">AI 비서</text>'
            f'<rect x="{x + w * 0.35:.0f}" y="{y + 56 * size:.0f}" width="{w * 0.6:.0f}" height="{56 * size:.0f}" rx="18" fill="#EADCF8"/>'
            f'<text x="{x + w * 0.65:.0f}" y="{y + 94 * size:.0f}" font-family="{J}" font-size="{28 * size:.0f}" fill="{LINE}" text-anchor="middle">{prompt}</text>' + lines)


def time_box(t, y=1780):
    v = min(3, int(t * 1.6) + 1) if t < S2 else 3
    return counter_box("작성 시간", f"{v}초", 540, y, 1.0, -3, w=420)


def papers(x, y, n, s=1.0):
    return "".join(f'<rect x="{x - 120 + i * 4}" y="{y - i * 10}" width="240" height="320" rx="6" fill="#FFFFFF" stroke="{LINE}" stroke-width="4" transform="scale({s})"/>' for i in range(n))


def mail(t, t0):
    s = pop(t, t0)
    if s <= 0:
        return ""
    rows = ["좋은 보고서네요!", "다음은 개선점 3가지입니다:", "1. 핵심을 더 명확히", "2. 데이터를 보강하면 좋습니다", "3. 결론을 한 줄로 요약"]
    txt = "".join(f'<text x="160" y="{860 + i * 80}" font-family="{J}" font-size="{50 if i < 2 else 44}" fill="{LINE if i else RED}">{r}</text>' for i, r in enumerate(rows))
    return (f'<g transform="translate(540 1080) scale({s:.3f}) translate(-540 -1080)">'
            f'<rect x="100" y="640" width="880" height="820" rx="24" fill="#2F3346" stroke="{LINE}" stroke-width="10"/>'
            f'<rect x="130" y="670" width="820" height="740" fill="#FFFFFF"/>'
            f'<rect x="130" y="670" width="820" height="90" fill="#3A6FD8"/>'
            f'<text x="160" y="728" font-family="{J}" font-size="40" fill="#FFFFFF">From. 팀장님 - 보고서 피드백</text>{txt}</g>')


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. AI 창에 글자 쏟아짐, 넵쮜 여유
        s += [bg_office(), monitor(ai_screen(t, "보고서 10장 써줘"))]
        ch.append(place(sq(t, eyes="cool", mouth="grin", tail="wag", extras=EX + ("sunglasses",), head_rot=-10), 300, 1640, 0.8, -4))
        ov.append(desk_front())
        top.append(sub(t, 0.3, "(여유)", 300, 1000, 70, MNT, -4))
        top.append(time_box(t))
    elif t < S3:  # 2. 프린터 10장 촤르륵
        s += [bg_office()]
        n = min(10, 1 + int((t - S2) / 0.12))
        s.append(f'<rect x="560" y="1180" width="420" height="300" rx="20" fill="#E3E7EC" stroke="{LINE}" stroke-width="8"/>')
        s.append(papers(770, 1160, n))
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=EX + ("sparkle",)), 270, 1640, 0.8))
        top.append(sub(t, S2 + 0.1, "촤르륵", 770, 900, 80, YEL, 5, shake=3))
        top.append(counter_box("완성", f"{n}장", 540, 1780, 1.0, -3, w=380))
    elif t < S4:  # 3. 제출, 팀장님 넘기는 속도
        flip = abs(math.sin(t * 12))
        s += [bg_office(), boss(t, 800, 1060, 0.85, cry=False, stare=True)]
        s.append(papers(800 - 30 * flip, 1340, 3, 1.0))
        ch.append(place(sq(t, eyes="shock", mouth="pout", tail="puff", extras=EX + ("tear",), eye_s=1.2), 270, 1640, 0.8))
        top.append(sub(t, S3 + 0.2, "(들킬까 봐 두근)", 330, 960, 64, MNT, -4))
        top.append(sub(t, S3 + 0.3, "팔락팔락", 820, 900, 60, "#FFFFFF", 5, shake=3))
    elif t < S5:  # 4. "피드백 메일 보냈어"
        s += [bg_office(), boss(t, 800, 1060, 0.85, cry=False, stare=False)]
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=EX, mo=0.5, eye_s=1.3), 270, 1640, 0.8))
        top.append(boss_bubble(t, S4, "피드백 메일 보냈어~", cps=22, angry=False))
    elif t < S6:  # 5. 메일: 어디서 많이 본 말투
        s.append(bg_office())
        top.append(mail(t, S5))
        top.append(sub(t, S5 + 0.8, "(어디서 많이 본 말투)", 540, 1600, 64, MNT, -3))
    elif t < S7:  # 6. 반전: 팀장님 모니터
        s.append(bg_office())
        k = pop(t, S6)
        top.append(f'<g transform="translate(540 1080) scale({1.6 * k:.3f}) translate(-260 -190)">'
                   f'<rect x="-24" y="-24" width="568" height="428" rx="18" fill="#2F3346" stroke="{LINE}" stroke-width="8"/>{ai_screen(t, "피드백 써줘", 0, 0, 520, 380, size=1.0)}</g>')
        top.append(sub(t, S6 + 0.6, "(팀장님 모니터)", 540, 1520, 70, MNT, -3))
    else:  # 7. 반전 한 컷
        s += [bg_office(), boss_happy(t, 800, 1060, 0.85)]
        ch.append(place(sq(t, eyes="blank", mouth="o", tail="droop", extras=EX, mo=0.4), 270, 1640, 0.8))
        top.append(sub(t, S7 + 0.05, "(큭) 둘 다 3초 컷", 760, 880, 58, YEL, 4))
        top.append(banner(t, S7 + 0.25, "AI가 쓰고 AI가 검토함", size=82))
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
    top.append(series_tag(TAG))
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


if __name__ == "__main__":
    run(frame, 25, "ai", (1.4, 2.9, 4.2, 5.6, 7.1, 8.8, 10.5), DUR)
