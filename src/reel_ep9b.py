"""EP.9 업무 25개 떠넘김 당한 신입의 선택 — 실제 화제 사연(2026.7) 모티브, 약 13.2초"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, skull, star, bg_hallway
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep2 import bg_office
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam, zoom_punch, hook_pose
from reel_ep4 import desk
from reel_ep6 import my_bubble
from reel_ep7 import boss, clock, bg_subway, run_pose

FPS, DUR = 30, 13.2
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep9b"
S2, S3, S4, S5, S6 = 2.2, 4.2, 5.6, 7.4, 10.2
X, Y, SC = 300, 1600, 1.05


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="330" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.9</tspan></text></g>')


def jumim(t, x, y, s, mood="smug"):
    b = boss(t, x, y, s, cry=(mood == "cry"), stare=False).replace(">팀장님<", ">주임님<")
    if mood == "smug":
        b = b.replace("M-55 -30 Q-38 -18 -22 -30 M22 -30 Q38 -18 55 -30", "M-55 -26 Q-38 -46 -22 -26 M22 -26 Q38 -46 55 -26")
        b = b.replace("M-26 30 Q0 18 26 30", "M-30 22 Q0 50 34 14")
        b = b.replace("M-60 -52 L-20 -62 M60 -52 L20 -62", "M-60 -66 L-20 -70 M60 -66 L20 -70")
    return b


def pile(n, x=560, base=1500):
    out = []
    for i in range(n):
        dx = 14 * math.sin(i * 1.7)
        out.append(f'<rect x="{x - 130 + dx:.0f}" y="{base - (i + 1) * 22}" width="260" height="22" rx="4" fill="{"#FFFFFF" if i % 3 else "#F3EBD8"}" stroke="{LINE}" stroke-width="4"/>')
    return "".join(out)


def counter(n, s=1.0, col=RED):
    return (f'<g transform="translate(790 640) rotate(4) scale({s:.3f})">'
            f'<rect x="-230" y="-70" width="460" height="150" rx="34" fill="#FFFFFF" stroke="#22201C" stroke-width="9"/>'
            f'<text x="-195" y="25" font-family="{J}" font-size="50" fill="{LINE}">떠넘긴 업무</text>'
            f'<text x="160" y="30" font-family="{J}" font-size="84" fill="{col}" text-anchor="middle">{n}</text></g>')


def carry_box(x, y):
    return (f'<g transform="translate({x:.0f} {y:.0f})"><rect x="-90" y="-60" width="180" height="120" rx="10" fill="#D9A86A" stroke="{LINE}" stroke-width="7"/>'
            f'<rect x="-60" y="-95" width="40" height="50" rx="6" fill="#9BD07A" stroke="{LINE}" stroke-width="5"/>'
            f'<rect x="10" y="-85" width="50" height="40" rx="6" fill="#FFFFFF" stroke="{LINE}" stroke-width="5"/></g>')


def frame(t):
    s, ch, ov = [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅: 업무가 쿵쿵 쌓임 (12→25) + 웃는 주임
        s.append(bg_office())
        n = min(25, 12 + int(max(0, t) / 0.12))
        ov.append(jumim(t, 860, 1080, 1.0, "smug"))
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff" if n >= 25 else "normal", extras=("phones", "noacorn", "tear"), mo=0.3), X, Y, SC))
        ov.append(desk()); ov.append(pile(n))
        ov.append(counter(n, 1 + (0.15 if n < 25 else 0.3 * (1 - pop(t, 1.56)))))
        ov.append(words(t, -2, "업무 25개 떠넘김 당한", 540, 330, 90, ORG, -2, hl={"25개": (RED, 1.25)}))
        ov.append(words(t, -2, "신입의 선택", 540, 470, 104, ORG, -2, hl={"선택": (RED, 1.2)}))
    elif t < S3:  # 2. 폭발
        s.append(bg_office())
        ov.append(jumim(t, 860, 1080, 1.0, "smug" if t < S2 + 0.5 else "stare"))
        sh = math.sin(t * 50) * 8 if t < S2 + 0.8 else 0
        pose, dy = hook_pose(t, S2)
        ch.append(place(sq(t, eyes="angry", mouth="pout", tail="puff", extras=("phones", "noacorn", "angry_mark"), **pose), X + sh, Y + dy * 0.2, SC))
        ov.append(desk()); ov.append(pile(25))
        ov.append(my_bubble(t, S2 + 0.1, ["주임님 너무하신", "거 아니에요?!"], cps=24))
        ov.append(sub(t, S2 + 0.9, "(입사 2주 차)", 540, 1760, 84, MNT, -3))
        z = zoom_punch(t, S2, S3, 1.12); fx, fy = X, 1100
    elif t < S4:  # 3. 짐 싸서 나감
        s.append(bg_hallway().replace(">화장실<", ">출구<"))
        pose, bob = run_pose(t, 2.4)
        x = -150 + (t - S3) / (S4 - S3) * 1350
        ch.append(place(sq(t, eyes="angry", mouth="pout", tail="puff", extras=("phones", "noacorn"), **pose), x, 1480 - bob * 0.5, 0.85))
        ov.append(carry_box(x, 1300 - bob * 0.5))
        ov.append(words(t, S3 + 0.05, "짐 싸서 퇴장", 540, 330, 104, RED, -3))
    elif t < S5:  # 4. 사무실 술렁 — 해고각?
        s.append(bg_office())
        ov.append(jumim(t, 600, 1050, 1.15, "cry"))
        ov.append(desk()); ov.append(pile(25))
        ov.append(words(t, S4 + 0.05, "(해고각?)", 540, 330, 110, RED, -3))
        ov.append(sub(t, S4 + 0.6, "그런데", 540, 1760, 100, YEL, -3, shake=4))
    elif t < S6:  # 5. 실제 반전: 팀장님 사과 전화
        s.append(bg_subway(t))
        got = S5 + 0.4
        if t < got:
            ch.append(place(sq(t, eyes="angry", mouth="pout", tail="puff", extras=("phones", "noacorn", "callphone")), 540, 1700, 1.05))
        else:
            happy = t > S5 + 1.8
            ch.append(place(sq(t, eyes="happy" if happy else "shine", mouth="grin" if happy else "o", tail="wag",
                               extras=("phones", "noacorn", "callphone") + (("sparkle",) if happy else ()), mo=0.4), 540, 1700, 1.05))
            ov.append(my_bubble(t, got, ["넵쮜씨.. 미안해", "내가 잘못했어"], cps=22, who="팀장님", fill="#FFFFFF", tag="#7A8A9A"))
        if t > S5 + 1.8:
            ov.append(words(t, S5 + 1.8, "(팀장님이 사과함)", 540, 1760, 88, MNT, -3))
    else:  # 6. 다음 날: 업무는 그대로
        s.append(bg_office()); s.append(clock("09:00", x=820, y=560))
        proud = t < S6 + 0.8
        ch.append(place(sq(t, eyes="happy" if proud else "sad", mouth="grin" if proud else "sad", tail="wag" if proud else "droop",
                           extras=("phones", "noacorn") + (() if proud else ("tear",)), ear_l=0 if proud else 14, ear_r=0 if proud else -14), X, Y, SC))
        ov.append(desk()); ov.append(pile(25))
        ov.append(counter(25))
        if proud:
            ov.append(words(t, S6 + 0.05, "다음 날 당당하게 출근", 540, 330, 88, ORG, -2))
        else:
            z = zoom_punch(t, S6 + 0.8, 99, 1.12); fx, fy = 560, 1300
            ov.append(words(t, S6 + 0.8, "업무는 그대로", 540, 330, 104, RED, -3))
            ov.append(skull(t, S6 + 1.1, 900, 1000, 0.42))
            ov.append(sub(t, S6 + 1.3, "(사과만 받음)", 540, 1760, 90, MNT, -3))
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
        ts = (0.0, 1.8, 3.2, 4.9, 6.5, 9.0, 10.4, 12.4)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep9b_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep9b_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep9_25.mp4"], check=True)
        print("video ok", n)
