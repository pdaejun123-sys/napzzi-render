"""EP.8 주말에 팀장님 마주침 (약 13초)"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, skull
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep2 import ghost
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam, zoom_punch, hook_pose
from reel_ep6 import my_bubble
from reel_ep7 import boss

FPS, DUR = 30, 13.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep8"
S2, S3, S4, S5 = 1.8, 3.0, 6.6, 9.0
HIDE = [S3, S3 + 1.2, S3 + 2.4]
COLS = ["#FF7FA8", "#FFE04D", "#9FC8F0", "#7FE3C4", "#FFB347", "#C9A2F0"]


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="330" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.8</tspan></text></g>')


def bg_mart(sign="생활용품"):
    s = [f'<rect width="{W}" height="{H}" fill="#F4F1E8"/>',
         f'<rect x="0" y="1460" width="{W}" height="460" fill="#D8D2C4" stroke="{LINE}" stroke-width="8"/>',
         f'<rect x="330" y="300" width="420" height="110" rx="20" fill="#7FBF8F" stroke="{LINE}" stroke-width="8"/>',
         f'<text x="540" y="375" font-family="{J}" font-size="60" fill="#FFFFFF" text-anchor="middle">{sign}</text>']
    for side in (0, 1):
        x0 = 20 if side == 0 else 700
        s.append(f'<rect x="{x0}" y="560" width="360" height="900" fill="#E9E4D8" stroke="{LINE}" stroke-width="8"/>')
        for r in range(5):
            y = 600 + r * 170
            s.append(f'<rect x="{x0}" y="{y + 130}" width="360" height="20" fill="#B9AE9A" stroke="{LINE}" stroke-width="5"/>')
            for c in range(4):
                col = COLS[(r * 4 + c + side) % 6]
                s.append(f'<rect x="{x0 + 18 + c * 86}" y="{y + 20}" width="70" height="110" rx="8" fill="{col}" stroke="{LINE}" stroke-width="5"/>')
    return "".join(s)


def shelf_front(x=180, y=1180, w=720):
    """앞쪽 진열대(캐릭터 하반신 가림)"""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{H - y}" fill="#E9E4D8" stroke="{LINE}" stroke-width="9"/>']
    for c in range(int(w // 100)):
        out.append(f'<rect x="{x + 20 + c * 100}" y="{y + 30}" width="80" height="130" rx="10" fill="{COLS[c % 6]}" stroke="{LINE}" stroke-width="6"/>')
    out.append(f'<rect x="{x}" y="{y + 170}" width="{w}" height="24" fill="#B9AE9A" stroke="{LINE}" stroke-width="6"/>')
    return "".join(out)


def cereal_box():
    return (f'<g transform="rotate(-4 540 1450)"><rect x="300" y="1060" width="480" height="760" rx="20" fill="#FFB347" stroke="{LINE}" stroke-width="10"/>'
            f'<rect x="340" y="1110" width="400" height="140" rx="20" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
            f'<text x="540" y="1205" font-family="{J}" font-size="80" fill="{RED}" text-anchor="middle">도토리볼</text>'
            f'<circle cx="440" cy="1420" r="60" fill="#B9733A" stroke="{LINE}" stroke-width="7"/><circle cx="590" cy="1470" r="60" fill="#B9733A" stroke="{LINE}" stroke-width="7"/></g>')


def cart():
    return (f'<path d="M180 1250 L900 1250 L840 1620 L240 1620 Z" fill="#C8D3DE" stroke="{LINE}" stroke-width="10" stroke-linejoin="round"/>'
            + "".join(f'<path d="M{x} 1260 L{x - 10 + (x - 540) * 0.06:.0f} 1610" stroke="{LINE}" stroke-width="5"/>' for x in range(260, 860, 80))
            + f'<path d="M150 1200 L210 1250" stroke="{LINE}" stroke-width="14" stroke-linecap="round"/>'
            f'<circle cx="300" cy="1690" r="45" fill="#4A4F5E" stroke="{LINE}" stroke-width="8"/><circle cx="780" cy="1690" r="45" fill="#4A4F5E" stroke="{LINE}" stroke-width="8"/>')


def checkout():
    return (f'<rect x="0" y="1300" width="{W}" height="620" fill="#9AA6B8" stroke="{LINE}" stroke-width="9"/>'
            f'<rect x="60" y="1220" width="300" height="90" rx="14" fill="#2F3346" stroke="{LINE}" stroke-width="7"/>'
            f'<text x="210" y="1282" font-family="{J}" font-size="48" fill="#7FE3C4" text-anchor="middle">12,800</text>')


def boss_happy(t, x, y, s):
    b = boss(t, x, y, s, cry=False, stare=False)
    b = b.replace("M-55 -30 Q-38 -18 -22 -30 M22 -30 Q38 -18 55 -30", "M-55 -26 Q-38 -46 -22 -26 M22 -26 Q38 -46 55 -26")
    b = b.replace("M-26 30 Q0 18 26 30", "M-34 18 Q0 58 34 18")
    b = b.replace("M-60 -52 L-20 -62 M60 -52 L20 -62", "M-60 -66 L-20 -70 M60 -66 L20 -70")
    return b


def meter(t, t0, pct):
    s = pop(t, t0)
    if s <= 0:
        return ""
    col = MNT if pct < 50 else (ORG if pct < 80 else RED)
    return (f'<g transform="translate(540 560) scale({s:.3f})">'
            f'<rect x="-330" y="-60" width="660" height="120" rx="30" fill="#FFFFFF" stroke="#22201C" stroke-width="8"/>'
            f'<text x="-300" y="18" font-family="{J}" font-size="46" fill="{LINE}">들킬 확률</text>'
            f'<rect x="-80" y="-18" width="300" height="36" rx="18" fill="#E5E5E5" stroke="#22201C" stroke-width="5"/>'
            f'<rect x="-80" y="-18" width="{300 * pct / 100:.0f}" height="36" rx="18" fill="{col}"/>'
            f'<text x="300" y="20" font-family="{J}" font-size="50" fill="{col}" text-anchor="end">{pct}%</text></g>')


def frame(t):
    s, ch, ov = [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅: 신난 장보기 + 진열대 너머 팀장님
        s.append(bg_mart())
        s.append(boss_happy(t, 860, 980, 0.8))
        bop = math.sin(t * 2 * math.pi * 2)
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn"), head_rot=6 * bop), 360, 1700 - abs(bop) * 14, 1.0))
        ov.append(words(t, -2, "주말에 동네 마트에서", 540, 330, 92, ORG, -2))
        ov.append(words(t, -2, "팀장님 마주침", 540, 470, 110, ORG, -2, hl={"팀장님": (RED, 1.2)}))
    elif t < S3:  # 2. 발견
        s.append(bg_mart())
        s.append(boss_happy(t, 860, 980, 0.8))
        pose, dy = hook_pose(t, S2 + 0.1)
        z = zoom_punch(t, S2 + 0.1, 99, 1.2); fx, fy = 500, 1300
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), **pose), 360, 1700 + dy * 0.3, 1.0))
        ov.append(sub(t, S2 + 0.1, "!!", 230, 900, 150, RED, -8, shake=10))
        ov.append(sub(t, S2 + 0.3, "(숨어야 한다)", 540, 1760, 84, MNT, -3))
    elif t < S4:  # 3. 은신 3연속 + 들킬 확률 게이지
        k = 0 if t < HIDE[1] else (1 if t < HIDE[2] else 2)
        peek = 8 * math.sin(t * 9)
        if k == 0:  # 진열대 뒤
            s.append(bg_mart("과자"))
            ch.append(place(sq(t, eyes="shine", extras=("phones", "noacorn"), head_rot=peek), 540, 1500, 1.0))
            ov.append(shelf_front())
        elif k == 1:  # 시리얼 박스 뒤
            s.append(bg_mart("시리얼"))
            ch.append(place(sq(t, eyes="shine", extras=("phones", "noacorn"), ear_l=-10, ear_r=10), 540 + peek * 3, 1560, 1.0))
            ov.append(cereal_box())
        else:  # 카트 뒤
            s.append(bg_mart("정육"))
            ch.append(place(sq(t, eyes="shine", tail="puff", extras=("phones", "noacorn"), sy=0.9, sx=1.08), 540, 1560, 1.0))
            ov.append(cart())
        ov.append(meter(t, S3, (30, 60, 90)[k]))
        ov.append(sub(t, HIDE[k] + 0.05, ("(진열대 뒤)", "(시리얼 뒤)", "(카트 뒤)")[k], 540, 1840, 76, MNT, -3))
    elif t < S5:  # 4. 계산대에서 정면으로 들킴
        s.append(bg_mart("계산대"))
        s.append(boss_happy(t, 760, 900, 1.05))
        meet = S4 + 0.2
        z = zoom_punch(t, meet + 0.6, 99, 1.15); fx, fy = 540, 1200
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=("phones", "noacorn"), mo=0.5), 300, 1640, 0.95))
        ov.append(checkout())
        ov.append(my_bubble(t, meet, ["어? 넵쮜씨!"], cps=20, who="팀장님", fill="#FFFFFF", tag="#7A8A9A"))
        ov.append(meter(t, S4, 100))
        ov.append(skull(t, meet + 0.7, 160, 1180, 0.45))
        ov.append(sub(t, meet + 0.6, "눈 마주침", 600, 1760, 110, RED, -3, shake=7))
    else:  # 5. 마트에서 월요일 보고서 이야기 → 영혼 이탈
        s.append(bg_mart("계산대"))
        s.append(boss_happy(t, 760, 900, 1.05))
        ch.append(place(sq(t, eyes="blank", mouth="sad", tail="droop", extras=("phones", "noacorn"), ear_l=14, ear_r=-14), 300, 1640, 0.95))
        ov.append(checkout())
        ov.append(my_bubble(t, S5, ["마침 잘 만났네~", "월요일 보고서 말인데"], cps=20, who="팀장님", fill="#FFFFFF", tag="#7A8A9A"))
        ov.append(ghost(t, S5 + 1.4, 300, 1150))
        ov.append(words(t, S5 + 1.6, "(주말 순삭)", 600, 1760, 100, RED, -3))
    ov = [o for o in ov if o]
    ov.append(series_tag())
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(ov)


def render_frame(t, out, seed):
    b, c, o = frame(t)
    composite([clean(b, W, H), render_layer(c, W, H, seed), clean(o, W, H)], out)


def work(i):
    render_frame(i / FPS, f"{FR}/{i:04d}.png", (i // 3) * 11)
    return i


if __name__ == "__main__":
    from PIL import Image
    if os.environ.get("MODE", "stills") == "stills":
        ts = (0.0, 2.4, 3.6, 4.8, 6.0, 7.8, 12.0)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep8_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep8_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep8_weekend.mp4"], check=True)
        print("video ok", n)
