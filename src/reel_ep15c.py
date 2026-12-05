"""EP.15 v2 회의 끝에 '질문 있는 사람?' 할 때 (약 12초) — 회사 회의 버전
마주보는 회의 테이블·TV 장표 → 넵쮜 '아 저 하나만요..' → 담당·마감·예산 질문, 12:01→12:47 → 찍혔다 → 단톡: 담당 아무도 모름 → 반전"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam, zoom_punch, tmsg
from reel_ep4 import boss_bubble
from reel_ep7 import boss, clock
from reel_ep8 import boss_happy
from reel_ep12 import head
from reel_ep14 import phone_frame

FPS, DUR = 30, 12.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep15c"
S2, S3, S4, S5, S6 = 2.0, 3.4, 6.2, 7.4, 9.4
QS = [(1.0, "아 저 하나만요..", 1.95), (2.0, "근데 이거 담당이 누구예요?", 3.5),
      (3.55, "마감이 언제까지예요?", 4.8), (4.85, "그럼 예산은요?", 6.15)]
CLK = [(0, "12:01"), (2.0, "12:02"), (3.55, "12:13"), (4.85, "12:31"), (5.7, "12:47")]
NX, NY, NS = 880, 1700, 0.66
COWORK = [(200, 1200, 0.72, "#5A3C2E", "#E8C8A8"), (170, 1530, 0.82, "#2B2F40", "#D9C2A6")]


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="360" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.15</tspan></text></g>')


def bg_room():
    """회의실 벽 + TV 장표"""
    bars = "".join(f'<rect x="{430 + i * 70}" y="{830 - h}" width="44" height="{h}" fill="{c}" stroke="{LINE}" stroke-width="4"/>'
                   for i, (h, c) in enumerate([(60, "#9AA6B8"), (90, "#9AA6B8"), (120, "#3A6FD8"), (150, "#E2453C")]))
    return (f'<rect width="{W}" height="{H}" fill="#E9ECEF"/>'
            f'<rect x="0" y="980" width="{W}" height="940" fill="#C7CCD2"/>'
            f'<rect x="300" y="580" width="480" height="300" rx="14" fill="#2E3047" stroke="{LINE}" stroke-width="9"/>'
            f'<rect x="320" y="600" width="440" height="260" fill="#FFFFFF"/>'
            f'<text x="340" y="648" font-family="{J}" font-size="34" fill="{LINE}">4분기 실행계획 공유</text>'
            f'<path d="M340 662 H740" stroke="#3A6FD8" stroke-width="5"/>' + bars)


def table():
    """원근 회의 테이블 (TV 쪽이 상석)"""
    return (f'<path d="M370 1010 L710 1010 L960 1920 L120 1920 Z" fill="#C9A27A" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/>'
            f'<path d="M370 1010 L710 1010 L716 1032 L364 1032 Z" fill="#B58B62" stroke="{LINE}" stroke-width="6"/>')


def props(closed=True):
    """노트북·커피컵·다이어리"""
    out = []
    for x, y, s in ((330, 1230, 0.8), (320, 1560, 1.0)):
        if closed:
            out.append(f'<rect x="{x - 60 * s:.0f}" y="{y}" width="{120 * s:.0f}" height="{22 * s:.0f}" rx="6" fill="#B9C2CE" stroke="{LINE}" stroke-width="5"/>')
        else:
            out.append(f'<rect x="{x - 60 * s:.0f}" y="{y - 70 * s:.0f}" width="{120 * s:.0f}" height="{90 * s:.0f}" rx="8" fill="#B9C2CE" stroke="{LINE}" stroke-width="5"/>')
    out.append(f'<rect x="690" y="1480" width="170" height="110" rx="10" fill="#B9C2CE" stroke="{LINE}" stroke-width="6"/>'  # 넵쮜 노트북 (열림)
               f'<rect x="680" y="1585" width="190" height="18" rx="6" fill="#8E98A6" stroke="{LINE}" stroke-width="5"/>')
    for x, y in ((470, 1300), (560, 1680)):
        out.append(f'<path d="M{x - 22} {y - 50} L{x + 22} {y - 50} L{x + 16} {y} L{x - 16} {y} Z" fill="#FFFFFF" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>'
                   f'<rect x="{x - 24}" y="{y - 58}" width="48" height="12" rx="4" fill="#6B4A36" stroke="{LINE}" stroke-width="4"/>')
    out.append(f'<rect x="440" y="1440" width="110" height="80" rx="8" fill="#3A6FD8" stroke="{LINE}" stroke-width="5" transform="rotate(-8 495 1480)"/>')
    return "".join(out)


def coworkers(mood, sweat=False, glare=False):
    out = []
    for x, y, s, hair, skin in COWORK:
        out.append(head(x, y, s, mood, hair, skin))
        if sweat:
            out.append(f'<path d="M{x + 70} {y - 50} q12 22 0 34 q-12 -12 0 -34 Z" fill="#9FD3F0" stroke="#4A90B8" stroke-width="4"/>')
        if glare:
            out.append(f'<path d="M{x - 40} {y - 120} l30 20 M{x + 40} {y - 120} l-30 20" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>')
    return "".join(out)


def nb(t):
    """넵쮜 말풍선 (현재 질문)"""
    for t0, text, until in QS:
        if t0 <= t < until:
            s = pop(t, t0)
            n = min(len(text), int((t - t0) * 30) + 1)
            w = 80 + len(text) * 46
            x0 = 1040 - w
            return (f'<g transform="translate(0 0) scale(1)"><g transform="translate({x0 + w / 2:.0f} 1250) scale({s:.3f}) translate({-(x0 + w / 2):.0f} -1250)">'
                    f'<path d="M{1040 - 140} 1310 L{1040 - 110} 1380 L{1040 - 60} 1310 Z" fill="#FFF3B0" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>'
                    f'<rect x="{x0}" y="1180" width="{w}" height="134" rx="44" fill="#FFF3B0" stroke="{LINE}" stroke-width="7"/>'
                    f'<text x="{x0 + 40}" y="1268" font-family="{J}" font-size="54" fill="{LINE}">{text[:n]}</text></g></g>')
    return ""


def clock_at(t):
    txt, last = "12:01", 0
    for t0, c in CLK:
        if t >= t0:
            txt, last = c, t0
    b = 1 + 0.35 * max(0, 1 - (t - last) / 0.2) if last > 0 else 1
    return clock(txt, 890, 720, s=0.72 * b)


def caps(t):
    return (words(t, -2, "회의 끝에", 540, 280, 80, ORG, -2) +
            words(t, -2, "'질문 있는 사람?' 할 때", 540, 400, 90, ORG, -2, hl={"질문": (RED, 1.2)}) +
            f'<text x="540" y="480" font-family="{J}" font-size="40" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="7" paint-order="stroke">"Any Questions?"</text>')


def room(t, boss_svg):
    return [bg_room(), clock_at(t), boss_svg, table()]


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    talk = abs(math.sin(t * 14))
    if t < S2:  # 1. 훅: 노트북 덮는 분위기 → 넵쮜 '아 저 하나만요..'
        s += room(t, boss(t, 540, 960, 0.5, cry=False))
        lean = t > 1.0
        ch.append(place(sq(t, eyes="shine", mouth="o" if lean else "pout", tail="normal", extras=("phones", "noacorn"),
                           mo=0.3 if lean else 0, head_dx=-18 if lean else 0, head_rot=-8 if lean else 0, up_r=0.35 if lean else 0), NX, NY, NS))
        ov.append(props(closed=True)); ov.append(coworkers("flat"))
        top.append(boss_bubble(t, 0.0, "질문 있는 사람?", cps=20, angry=False))
    elif t < S3:  # 2. 담당 질문 → 정적
        s += room(t, boss(t, 540, 960, 0.5, cry=False, stare=True))
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="normal", extras=("phones", "noacorn"), mo=0.2 + 0.4 * talk, head_dx=-18), NX, NY, NS))
        ov.append(props(closed=True)); ov.append(coworkers("stare"))
        top.append(sub(t, S2 + 0.5, "(정적)", 330, 1060, 80, MNT, -4))
    elif t < S4:  # 3. 마감·예산 질문 + 시계 폭주
        s += room(t, boss(t, 540, 960, 0.5, cry=False))
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="wag", extras=("phones", "noacorn"), mo=0.2 + 0.4 * talk, head_dx=-18), NX, NY, NS))
        ov.append(props(closed=True)); ov.append(coworkers("flat", sweat=t > 4.85))
        top.append(sub(t, S3 + 0.2, "(점심시간 순삭)", 760, 940, 64, MNT, 4))
    elif t < S5:  # 4. 회의 끝 → 일제히 노려봄
        s += room(t, boss(t, 540, 960, 0.5, cry=False, stare=True))
        z = zoom_punch(t, S4, S5, 1.15); fx, fy = 330, 1350
        ch.append(place(sq(t, eyes="blank", mouth="pout", tail="normal", extras=("phones", "noacorn", "question")), NX, NY, NS))
        ov.append(props(closed=True)); ov.append(coworkers("stare", glare=True))
        top.append(sub(t, S4 + 0.1, "(찍혔다)", 540, 380, 100, RED, -3, shake=5))
    elif t < S6:  # 5. 팀 단톡방
        s.append('<rect width="1080" height="1920" fill="#FBE9E1"/>')
        rows = (tmsg(t, S5 + 0.05, 790, "근데 담당 누구임?", who="대리님", typing=0.25, cps=30) +
                tmsg(t, S5 + 0.8, 960, "몰라 ㅋ", who="주임님", typing=0.2, cps=30) +
                tmsg(t, S5 + 1.3, 1130, "나도..", who="팀장님", typing=0.25, cps=30))
        ov.append(f'<g transform="translate(540 560) scale(0.85) translate(-540 -560)">{phone_frame(rows)}</g>')
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), mo=0.4), 870, 1830, 0.6))
        top.append(sub(t, S5, "(회의 끝나고 단톡방)", 540, 380, 80, MNT, -2))
    else:  # 6. 반전 한 컷
        s += room(t, boss_happy(t, 540, 960, 0.5))
        ch.append(place(sq(t, eyes="happy", mouth="omega", tail="wag", extras=("phones", "noacorn", "sparkle"), sy=1.04), NX, NY, NS))
        ov.append(props(closed=True)); ov.append(coworkers("happy", sweat=True))
        top.append(sub(t, S6 + 0.1, "(뿌듯)", 900, 1250, 80, PNK, 6))
        if t > S6 + 0.15:
            top.append(f'<g transform="translate(540 1730) rotate(-4) scale({pop(t, S6 + 0.15, 0.2):.3f})">'
                       f'<rect x="-480" y="-150" width="960" height="290" rx="48" fill="{RED}" stroke="#22201C" stroke-width="10"/>'
                       f'<text x="0" y="-30" font-family="{J}" font-size="88" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="9" paint-order="stroke">아무도 몰랐는데</text>'
                       f'<text x="0" y="90" font-family="{J}" font-size="88" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="9" paint-order="stroke">아무도 안 물어봄</text></g>')
    if t < S4:
        top.append(nb(t))
        top.append(caps(t))
    top.append(series_tag())
    ov = [o for o in ov if o]
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov, z, fx, fy) + top)


def render_frame(t, out, seed):
    b, c, o = frame(t)
    composite([clean(b, W, H), render_layer(c, W, H, seed), clean(o, W, H)], out)


def work(i):
    render_frame(i / FPS, f"{FR}/{i:04d}.png", (i // 3) * 11)
    return i


if __name__ == "__main__":
    from PIL import Image
    if os.environ.get("MODE", "stills") == "stills":
        ts = (0.0, 1.6, 3.0, 4.4, 5.9, 6.8, 9.0, 10.6)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep15c_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep15c_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep15_question_v2.mp4"], check=True)
        print("video ok", n)
