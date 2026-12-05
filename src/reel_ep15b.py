"""EP.15 회의 끝에 '질문 있는 사람?' 할 때 (약 12초) — 넵쮜만 손 → 질문 3개, 12:01→12:47 → 찍혔다 → 단톡: 다들 몰랐음 → 아무도 몰랐는데 아무도 안 물어봄"""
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
from reel_ep6 import my_bubble
from reel_ep7 import boss, clock
from reel_ep8 import boss_happy
from reel_ep12 import head
from reel_ep14 import phone_frame

FPS, DUR = 30, 12.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep15b"
S2, S3, S4, S5, S6 = 2.0, 3.4, 6.2, 7.4, 9.4
Q = [3.5, 4.4, 5.3]                 # 질문 1, 2, 3
NX, NY, NS = 800, 1660, 0.85
COWORK = [(170, 1250, 0.8, "#5A3C2E", "#E8C8A8"), (400, 1270, 0.8, "#2B2F40", "#D9C2A6")]


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="360" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.15</tspan></text></g>')


def bg_meeting():
    return (f'<rect width="{W}" height="{H}" fill="#EAF0EC"/>'
            f'<rect x="0" y="1380" width="{W}" height="540" fill="#C9D3CC"/>'
            f'<rect x="70" y="640" width="520" height="330" rx="14" fill="#FFFFFF" stroke="{LINE}" stroke-width="8"/>'
            f'<text x="110" y="720" font-family="{J}" font-size="50" fill="#3A6FD8">주간회의</text>'
            f'<path d="M110 780 H420 M110 840 H520 M110 900 H360" stroke="#9AA6B8" stroke-width="8" stroke-linecap="round"/>')


def table():
    return (f'<rect x="20" y="1440" width="1040" height="70" rx="14" fill="#C9A27A" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="60" y="1510" width="960" height="410" fill="#B58B62" stroke="{LINE}" stroke-width="8"/>')


def laptop(x, closed=False):
    if closed:
        return f'<rect x="{x - 90}" y="1418" width="180" height="26" rx="6" fill="#B9C2CE" stroke="{LINE}" stroke-width="6"/>'
    return (f'<path d="M{x - 80} 1440 L{x - 70} 1320 L{x + 70} 1320 L{x + 80} 1440 Z" fill="#B9C2CE" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="{x - 100}" y="1428" width="200" height="16" rx="6" fill="#8E98A6" stroke="{LINE}" stroke-width="5"/>')


def coworkers(mood, closed=False, sweat=False):
    out = []
    for x, y, s, hair, skin in COWORK:
        out.append(head(x, y, s, mood, hair, skin))
        if sweat:
            out.append(f'<path d="M{x + 70} {y - 50} q12 22 0 34 q-12 -12 0 -34 Z" fill="#9FD3F0" stroke="#4A90B8" stroke-width="4"/>')
    out.append(table())
    out += [laptop(x, closed) for x, *_ in COWORK]
    return "".join(out)


def q_counter(t):
    n = sum(1 for q in Q if t >= q)
    if n == 0:
        return ""
    last = max(q for q in Q if t >= q)
    b = 1 + 0.4 * max(0, 1 - (t - last) / 0.2)
    return (f'<g transform="translate(800 330) rotate(4) scale({b:.3f})"><rect x="-190" y="-70" width="380" height="140" rx="34" fill="#FFFFFF" stroke="#22201C" stroke-width="9"/>'
            f'<text x="-150" y="24" font-family="{J}" font-size="60" fill="{LINE}">질문</text>'
            f'<text x="110" y="28" font-family="{J}" font-size="84" fill="{RED}" text-anchor="middle">{n}/3</text></g>')


def caps(t):
    return (words(t, -2, "회의 끝에", 540, 280, 80, ORG, -2) +
            words(t, -2, "'질문 있는 사람?' 할 때", 540, 400, 90, ORG, -2, hl={"질문": (RED, 1.2)}) +
            f'<text x="540" y="480" font-family="{J}" font-size="40" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="7" paint-order="stroke">"Any Questions?"</text>')


def frame(t):
    s, ch, ov, top = [bg_meeting()], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅: 다들 짐 싸는데 넵쮜만 번쩍
        s.append(clock("12:01", 870, 760, s=0.8))
        s.append(boss(t, 690, 1020, 0.62, cry=False))
        raised = t > 1.0
        ch.append(place(sq(t, eyes="shine", mouth="omega" if raised else "pout", tail="wag" if raised else "normal",
                           extras=("phones", "noacorn") + (("sparkle",) if raised else ()), up_r=1.0 if raised else 0.0), NX, NY, NS))
        ov.append(coworkers("flat", closed=True))
        top.append(boss_bubble(t, 0.0, "질문 있는 사람?", cps=20, angry=False))
        if raised:
            top.append(sub(t, 1.0, "저요!!", 800, 1080, 90, YEL, 6, shake=5))
        top.append(caps(t))
    elif t < S3:  # 2. 저 3개요! → 정적
        s.append(clock("12:02", 870, 760, s=0.8))
        s.append(boss(t, 690, 1020, 0.62, cry=False, stare=True))
        ch.append(place(sq(t, eyes="happy", mouth="omega", tail="wag", extras=("phones", "noacorn", "sparkle"), up_r=1.0), NX, NY, NS))
        ov.append(coworkers("stare", closed=True))
        top.append(my_bubble(t, S2, ["저 3개요!"], cps=20))
        top.append(sub(t, S2 + 0.6, "(정적)", 300, 1050, 84, MNT, -4))
    elif t < S4:  # 3. 질문 1, 2, 3 + 시계 폭주 + 동료들 해탈
        n = sum(1 for q in Q if t >= q)
        tm = ["12:02", "12:13", "12:31", "12:47"][n]
        s.append(clock(tm, 870, 760, s=0.8 * (1 + 0.3 * max(0, 1 - (t - Q[max(0, n - 1)]) / 0.2)) if n else 0.8))
        s.append(boss(t, 690, 1020, 0.62, cry=False))
        talk = abs(math.sin(t * 14))
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="wag", extras=("phones", "noacorn"), mo=0.2 + 0.4 * talk, up_r=0.5), NX, NY, NS))
        ov.append(coworkers("flat", closed=True, sweat=n >= 2))
        top.append(q_counter(t))
        top.append(sub(t, Q[0], "(점심시간 순삭)", 300, 1050, 74, MNT, -4))
    elif t < S5:  # 4. 회의 끝 → 동료들 일제히 노려봄 (찍혔다)
        s.append(clock("12:47", 870, 760, s=0.8))
        z = zoom_punch(t, S4, S5, 1.15); fx, fy = 400, 1250
        ch.append(place(sq(t, eyes="blank", mouth="pout", tail="normal", extras=("phones", "noacorn", "question")), NX, NY, NS))
        ov.append(coworkers("stare", closed=True))
        for x, y, *_ in COWORK:
            ov.append(f'<path d="M{x - 40} {y - 120} l30 20 M{x + 40} {y - 120} l-30 20" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>')
        top.append(sub(t, S4 + 0.1, "(찍혔다)", 540, 380, 100, RED, -3, shake=5))
    elif t < S6:  # 5. 팀 단톡방: 다들 몰랐음
        s.append('<rect width="1080" height="1920" fill="#FBE9E1"/>')
        rows = (tmsg(t, S5 + 0.05, 790, "근데 다들 아까 이해함?", who="대리님", typing=0.25, cps=30) +
                tmsg(t, S5 + 0.8, 960, "아니 ㅋ", who="주임님", typing=0.2, cps=30) +
                tmsg(t, S5 + 1.3, 1130, "나도..", who="팀장님", typing=0.25, cps=30))
        ov.append(f'<g transform="translate(540 560) scale(0.85) translate(-540 -560)">{phone_frame(rows)}</g>')
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), mo=0.4), 870, 1830, 0.6))
        top.append(sub(t, S5, "(회의 끝나고 단톡방)", 540, 380, 80, MNT, -2))
    else:  # 6. 반전 한 컷: 아무도 몰랐는데 아무도 안 물어봄
        s.append(boss_happy(t, 690, 1020, 0.62))
        ch.append(place(sq(t, eyes="happy", mouth="omega", tail="wag", extras=("phones", "noacorn", "sparkle"), sy=1.04), NX, NY, NS))
        ov.append(coworkers("happy", closed=True, sweat=True))
        top.append(sub(t, S6 + 0.1, "(뿌듯)", 820, 1080, 80, PNK, 6))
        if t > S6 + 0.15:
            top.append(f'<g transform="translate(540 1730) rotate(-4) scale({pop(t, S6 + 0.15, 0.2):.3f})">'
                       f'<rect x="-480" y="-150" width="960" height="290" rx="48" fill="{RED}" stroke="#22201C" stroke-width="10"/>'
                       f'<text x="0" y="-30" font-family="{J}" font-size="88" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="9" paint-order="stroke">아무도 몰랐는데</text>'
                       f'<text x="0" y="90" font-family="{J}" font-size="88" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="9" paint-order="stroke">아무도 안 물어봄</text></g>')
    ov = [o for o in ov if o]
    if S2 <= t:
        top.append(caps(t)) if t < S4 else None
    top.append(series_tag())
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
        ts = (0.0, 1.5, 2.8, 4.0, 5.8, 6.8, 9.0, 10.6)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep15b_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep15b_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep15_question.mp4"], check=True)
        print("video ok", n)
