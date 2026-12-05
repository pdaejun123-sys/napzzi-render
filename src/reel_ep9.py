"""EP.9 월요일 아침, 신입 책상 위에 놓인 것 (약 13.4초) — 궁금증 → 추측 → 꼬기(EP.8 회수) → 마지막 1초 반전"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, skull, star
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep2 import bg_office
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam, zoom_punch, hook_pose
from reel_ep4 import desk

FPS, DUR = 30, 13.4
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep9"
S2, S3, S4, S5, S6 = 1.8, 4.6, 5.6, 9.2, 11.2
THINK = [("해고 통지서?", "#FFFFFF", "해고"), ("경고장?", "#FFE04D", "경고"), ("반성문 양식?", "#FFFFFF", "반성문")]
FRONT = ["주말에 마트에서..", "못 본 척해줘서 고마워", "사실 나도 시리얼 뒤에", "숨어 있었어"]
X, Y, SC = 300, 1600, 1.05


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="330" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.9</tspan></text></g>')


def box(t, open_p=0.0, shake=0.0):
    dx = math.sin(t * 40) * shake
    lid = -open_p * 70
    acorns = ""
    if open_p > 0.3:
        for k, (ax, ay) in enumerate(((-70, -10), (0, -30), (70, -12), (-35, -45), (40, -50))):
            acorns += (f'<ellipse cx="{ax}" cy="{ay}" rx="34" ry="40" fill="#B9733A" stroke="{LINE}" stroke-width="6"/>'
                       f'<ellipse cx="{ax}" cy="{ay - 30}" rx="42" ry="20" fill="#7B4B2A" stroke="{LINE}" stroke-width="6"/>')
    return (f'<g transform="translate({760 + dx:.1f} 1440)">{acorns}'
            f'<rect x="-150" y="-40" width="300" height="140" rx="10" fill="#D9A86A" stroke="{LINE}" stroke-width="8"/>'
            f'<g transform="translate(0 {lid:.0f}) rotate({-open_p * 25:.1f} -150 -40)"><rect x="-165" y="-75" width="330" height="40" rx="8" fill="#E8BE84" stroke="{LINE}" stroke-width="8"/></g>'
            + ('' if open_p > 0.3 else f'<circle cx="0" cy="30" r="38" fill="#FFFFFF" stroke="{LINE}" stroke-width="6"/>'
               f'<text x="0" y="52" font-family="{J}" font-size="62" fill="{RED}" text-anchor="middle">?</text>')
            + '</g>')


def think(t, t0, label, fill, doc):
    s = pop(t, t0)
    if s <= 0:
        return ""
    bubbles = (f'<circle cx="-250" cy="230" r="18" fill="#FFF" stroke="{LINE}" stroke-width="6"/>'
               f'<circle cx="-200" cy="170" r="28" fill="#FFF" stroke="{LINE}" stroke-width="6"/>')
    cloud = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFF" stroke="{LINE}" stroke-width="8"/>'
                    for cx, cy, r in ((-150, 0, 110), (-40, -70, 120), (90, -60, 115), (180, 20, 100), (60, 80, 120), (-80, 80, 110)))
    cloud += '<ellipse cx="20" cy="10" rx="230" ry="130" fill="#FFF"/>'
    paper = (f'<g transform="rotate(-6)"><rect x="-95" y="-120" width="190" height="200" rx="10" fill="{fill}" stroke="{LINE}" stroke-width="6"/>'
             f'<text x="0" y="-60" font-family="{J}" font-size="44" fill="{RED}" text-anchor="middle">{doc}</text>'
             + "".join(f'<rect x="-70" y="{-30 + i * 30}" width="140" height="10" rx="5" fill="#CCCCCC"/>' for i in range(3))
             + '</g>')
    return (f'<g transform="translate(700 840) scale({s:.3f})">{bubbles}{cloud}{paper}'
            f'<text x="20" y="190" font-family="{J}" font-size="0">.</text></g>'
            + sub(t, t0 + 0.05, label, 700, 1090, 84, RED, -3, shake=4))


def note(t, t0, flip_t):
    """쪽지: 앞면(한 글자씩) → flip_t에 휙 뒤집혀 뒷면 PS"""
    s = pop(t, t0)
    if s <= 0:
        return ""
    if t < flip_t:
        sx, back = 1.0, False
    else:
        p = min(1, (t - flip_t) / 0.3)
        sx, back = abs(math.cos(p * math.pi)), p >= 0.5
    body = [f'<rect x="-380" y="-260" width="760" height="520" rx="24" fill="{"#FFF3B0" if not back else "#FFE0E6"}" stroke="{LINE}" stroke-width="9"/>']
    if not back:
        total = sum(len(l) for l in FRONT)
        n = min(total, int(max(0, t - t0 - 0.2) * 20) + 1)
        used = 0
        body.append(f'<text x="-330" y="-190" font-family="{J}" font-size="44" fill="#9A7B66">넵쮜씨에게</text>')
        for i, l in enumerate(FRONT):
            k = max(0, min(len(l), n - used)); used += len(l)
            body.append(f'<text x="-330" y="{-100 + i * 85}" font-family="{J}" font-size="62" fill="{LINE}">{l[:k]}</text>')
        body.append(f'<text x="330" y="225" font-family="{J}" font-size="44" fill="#9A7B66" text-anchor="end">- 팀장 -</text>')
    else:
        body.append(f'<text x="0" y="-60" font-family="{J}" font-size="90" fill="{RED}" text-anchor="middle">PS.</text>'
                    f'<text x="0" y="60" font-family="{J}" font-size="84" fill="{LINE}" text-anchor="middle">보고서는</text>'
                    f'<text x="0" y="170" font-family="{J}" font-size="92" fill="{RED}" text-anchor="middle">오늘까지^^</text>')
    return f'<g transform="translate(560 800) rotate(-2) scale({s * max(sx, 0.02):.3f} {s:.3f})">{"".join(body)}</g>'


def frame(t):
    s, ch, ov = [bg_office()], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅: 정체 모를 상자 + 식은땀 넵쮜
        ch.append(place(sq(t, eyes="shine", mouth="pout", tail="puff", extras=("phones", "noacorn", "tear"), ear_l=-8, ear_r=8), X, Y, SC))
        ov.append(desk()); ov.append(box(t, shake=2))
        ov.append(words(t, -2, "월요일 아침", 540, 330, 96, ORG, -2))
        ov.append(words(t, -2, "신입 책상 위에 놓인 것", 540, 470, 92, ORG, -2, hl={"놓인": (RED, 1.2), "것": (RED, 1.2)}))
    elif t < S3:  # 2. 추측 몽타주 (컷당 0.93초)
        k = min(2, int((t - S2) / 0.93))
        lab, fill, doc = THINK[k]
        shake = math.sin(t * 30) * 4
        ch.append(place(sq(t, eyes=("shock", "sad", "shock")[k], mouth="o", tail="puff", extras=("phones", "noacorn", "tear"), mo=0.4), X + shake, Y, SC))
        ov.append(desk()); ov.append(box(t, shake=3))
        ov.append(think(t, S2 + k * 0.93, lab, fill, doc))
        ov.append(sub(t, S2, "(머릿속 시뮬레이션)", 540, 330, 80, MNT, -2))
    elif t < S4:  # 3. 떨리는 손으로 개봉
        p = ease((t - S3 - 0.3) / 0.35)
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), up_r=0.6, arm_r=10 * math.sin(t * 40), mo=0.5), X, Y, SC))
        ov.append(desk()); ov.append(box(t, open_p=p, shake=0 if p > 0 else 6))
        ov.append(sub(t, S3 + 0.05, "두근두근", 540, 330, 96, PNK, -3, shake=6))
        if p > 0.5:
            ov += [star(620, 1250, 36), star(900, 1230, 30)]
    elif t < S6:  # 4. 쪽지 앞면 → 안도
        happy = t >= S5
        ch.append(place(sq(t, eyes="happy" if happy else "shine", mouth="grin" if happy else "omega", tail="wag",
                           extras=("phones", "noacorn") + (("sparkle",) if happy else ())), X, Y, SC))
        ov.append(desk()); ov.append(box(t, open_p=1))
        ov.append(note(t, S4, 99))
        if happy:
            ov.append(words(t, S5, "(팀장님도 사람이었다)", 540, 330, 84, MNT, -2))
    else:  # 5. 휙 뒤집힘 → PS. 보고서는 오늘까지^^
        flip = S6 + 0.3
        if t < flip + 0.15:
            ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn")), X, Y, SC))
        else:
            ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn", "tear"), ear_l=14, ear_r=-14), X, Y, SC))
        z = zoom_punch(t, flip + 0.15, 99, 1.12); fx, fy = 560, 800
        ov.append(desk()); ov.append(box(t, open_p=1))
        ov.append(note(t, S4, flip))
        ov.append(skull(t, flip + 0.5, 900, 1180, 0.42))
        ov.append(sub(t, flip + 0.6, "(역시 팀장님)", 540, 1760, 96, RED, -3, shake=4))
    ov = [o for o in ov if o]
    ov.append(series_tag())
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov[:-1], z, fx, fy) + ov[-1:])


def render_frame(t, out, seed):
    b, c, o = frame(t)
    composite([clean(b, W, H), render_layer(c, W, H, seed), clean(o, W, H)], out)


def work(i):
    render_frame(i / FPS, f"{FR}/{i:04d}.png", (i // 3) * 11)
    return i


if __name__ == "__main__":
    from PIL import Image
    if os.environ.get("MODE", "stills") == "stills":
        ts = (0.0, 2.3, 3.2, 4.1, 5.2, 8.6, 10.0, 12.6)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep9_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep9_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep9_monday.mp4"], check=True)
        print("video ok", n)
