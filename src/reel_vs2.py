"""넵쮜 vs 시리즈 #1 — 내 볼펜 vs 회사 볼펜 (약 10초): 1.5초부터 웃음 → 점점 엉뚱 → 서랍 47개 → 볼펜 빌림"""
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
from reel_ep6 import my_bubble
from reel_vs1 import series_tag, label

FPS, DUR = 30, 10.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_vs2"
A, B1, B2, B3, B4, B5, P, E = 0.0, 1.5, 2.2, 2.9, 3.6, 4.3, 5.1, 7.8
BLUE, GOLD = "#4A90E2", "#8E98A6"


def title():
    return words(9, -2, "내 볼펜 vs 회사 볼펜", 540, 330, 92, YEL, -2, hl={"회사": (RED, 1.2), "vs": (SKY, 1.0)})


def pen(x, y, ang=0, s=1.0, company=True):
    body = "#3A6FD8" if company else "#FF9EC4"
    logo = (f'<text x="0" y="12" font-family="{J}" font-size="26" fill="#FFFFFF" text-anchor="middle">(주)회사</text>' if company else
            f'<path d="M-6 6 C-16 -6 -2 -12 0 -4 C2 -12 16 -6 6 6 L0 12 Z" fill="#FFFFFF"/>')
    return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang:.1f}) scale({s:.3f})">'
            f'<rect x="-110" y="-16" width="200" height="32" rx="14" fill="{body}" stroke="{LINE}" stroke-width="6"/>'
            f'<path d="M90 -14 L135 0 L90 14 Z" fill="#DDDDDD" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="-128" y="-12" width="22" height="24" rx="6" fill="#DDDDDD" stroke="{LINE}" stroke-width="5"/>'
            f'<rect x="-90" y="-26" width="80" height="12" rx="5" fill="#C0C0C0" stroke="{LINE}" stroke-width="4"/>{logo}</g>')


def bg_home():
    return (f'<rect width="{W}" height="{H}" fill="#FBE9E1"/>'
            f'<rect x="680" y="520" width="280" height="320" rx="14" fill="#BFE6F7" stroke="{LINE}" stroke-width="8"/>'
            f'<path d="M820 520 V840 M680 680 H960" stroke="{LINE}" stroke-width="7"/>'
            f'<rect x="0" y="1420" width="{W}" height="500" fill="#E2C9A8" stroke="{LINE}" stroke-width="8"/>')


def pencil_case(open_=True):
    return (f'<g transform="translate(720 1440)"><rect x="-170" y="-70" width="340" height="110" rx="40" fill="#FFB6C9" stroke="{LINE}" stroke-width="8"/>'
            f'<path d="M-150 -40 H150" stroke="{LINE}" stroke-width="5" stroke-dasharray="14 10"/></g>')


def drawer(t, t0):
    """서랍 열림 → 회사 볼펜 와르르"""
    op = ease((t - t0) / 0.3)
    out = [f'<rect x="140" y="1180" width="800" height="560" fill="#C9A27A" stroke="{LINE}" stroke-width="9"/>',
           f'<rect x="{180}" y="{1220 + op * 120:.0f}" width="720" height="240" rx="10" fill="#B58B62" stroke="{LINE}" stroke-width="8"/>',
           f'<rect x="490" y="{1320 + op * 120:.0f}" width="100" height="24" rx="10" fill="#7B5A3A"/>']
    if t > t0 + 0.25:
        n = min(47, int((t - t0 - 0.25) / 0.03) + 1)
        for i in range(n):
            ph = min(1, (t - t0 - 0.25 - i * 0.03) / 0.45)
            ax = 540 + 380 * math.sin(i * 2.39)
            ay = 1300 - 600 * math.sin(ph * math.pi * 0.9) * (0.5 + 0.5 * abs(math.cos(i)))
            ay = ay + 520 * ph * ph if ph > 0.7 else ay
            out.append(pen(ax, min(ay, 1500 + (i % 6) * 30), i * 47 % 360, 0.55))
        out.append(f'<g transform="translate(540 760) rotate(-4)"><rect x="-300" y="-80" width="600" height="160" rx="36" fill="#FFFFFF" stroke="#22201C" stroke-width="9"/>'
                   f'<text x="-260" y="25" font-family="{J}" font-size="56" fill="{LINE}">회사 볼펜</text>'
                   f'<text x="230" y="32" font-family="{J}" font-size="92" fill="{RED}" text-anchor="end">{n}개</text></g>')
    return "".join(out)


def frame(t):
    s, ch, ov = [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < B1:  # 내 볼펜: 뚜껑 닫고 필통에 소중히
        s.append(bg_home())
        p = ease(t / B1)
        ch.append(place(sq(t, eyes="happy", mouth="omega", tail="wag", extras=("phones", "noacorn", "sparkle"), up_r=0.5 - 0.3 * p), 400, 1620, 1.0))
        ov.append(pencil_case())
        ov.append(pen(620 + 100 * p, 1180 + 220 * p, -60 + 60 * p, 0.8, company=False))
        ov.append(sub(t, 0.2, "(소중)", 220, 1000, 84, PNK, -6))
        ov.append(label(t, -1, "내 볼펜", BLUE))
    elif t < P:  # 회사 볼펜: 점점 엉뚱해짐
        s.append(bg_office())
        if t < B2:  # 딸깍딸깍
            click = int(t * 14) % 2
            ch.append(place(sq(t, eyes="shine", mouth="omega", tail="normal", extras=("phones", "noacorn"), up_r=0.6), 380, Y := 1600, 1.0))
            ov.append(pen(560, 1180 - click * 10, -70, 0.9))
            ov.append(sub(t, B1, "딸깍딸깍딸깍", 600, 1000, 90, YEL, -6, shake=6))
        elif t < B3:  # 잘근잘근
            ch.append(place(sq(t, eyes="closed", mouth="o", tail="normal", extras=("phones", "noacorn"), mo=0.3 + 0.3 * abs(math.sin(t * 14))), 380, 1600, 1.0))
            ov.append(pen(470, 1218, 10 + 4 * math.sin(t * 14), 0.75))
            ov.append(sub(t, B2, "(잘근잘근)", 600, 1000, 90, MNT, -6, shake=4))
        elif t < B4:  # 헤드폰에 꽂기
            ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn")), 380, 1600, 1.0))
            ov.append(pen(560, 925, -25, 0.8))
            ov.append(sub(t, B3, "(귀에 꽂기)", 620, 1000, 90, SKY, -6))
        elif t < B5:  # 효자손
            ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn"), up_r=1.0, arm_r=25 * math.sin(t * 20), head_rot=6), 380, 1600, 1.0))
            ov.append(pen(640 + 15 * math.sin(t * 20), 1060, -110, 0.9))
            ov.append(sub(t, B4, "(효자손)", 640, 1000, 90, PNK, -6, shake=3))
        else:  # 퇴근: 주머니에 쏙
            p = ease((t - B5) / 0.5)
            ch.append(place(sq(t, eyes="shine", mouth="omega", tail="normal", extras=("phones", "noacorn"), head_rot=-10), 380, 1600, 1.0))
            ov.append(pen(500, 1180 + 160 * p, 80, 0.8))
            ov.append(sub(t, B5 + 0.1, "(퇴근하면서 자연스럽게)", 540, 1000, 76, MNT, -3))
        ov.insert(0, desk())
        ov.append(label(t, B1, "회사 볼펜", GOLD))
    elif t < E:  # 집 서랍: 회사 볼펜 47개
        s.append(bg_home())
        pose, dy = hook_pose(t, P + 0.4)
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), **pose), 800, 1640 + dy * 0.2, 0.75))
        ov.append(drawer(t, P))
        ov.append(label(t, P, "회사 볼펜", GOLD))
    else:  # 다음 날: 볼펜 빌려주실 분..
        s.append(bg_office())
        look = math.sin((t - E) * 5) * 10
        ch.append(place(sq(t, eyes="sad", mouth="pout", tail="droop", extras=("phones", "noacorn", "question"), head_rot=look), 380, 1600, 1.0))
        ov.append(desk())
        ov.append(my_bubble(t, E + 0.1, ["혹시.. 볼펜", "빌려주실 분.."], cps=22))
        ov.append(sub(t, E + 1.2, "(47개는 집에 있음)", 540, 1560, 80, RED, -3, shake=3))
        ov.append(label(t, E, "회사 볼펜", GOLD))
    ov.append(title())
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
        ts = (0.9, 1.8, 2.5, 3.2, 3.9, 4.7, 6.4, 9.2)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/vs2_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/vs2_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_vs_pen.mp4"], check=True)
        print("video ok", n)
