"""넵쮜 vs 시리즈 #1 — 내 돈 커피 vs 법카 커피 (약 11초)"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, star
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam, zoom_punch, hook_pose

FPS, DUR = 30, 11.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_vs1"
CUTS = [0.0, 1.8, 3.4, 5.2, 7.0, 11.0]   # A1 A2 B1 B2 B3


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="300" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">넵쮜 <tspan fill="{RED}">vs</tspan> 시리즈</text></g>')


def title():
    return words(9, -2, "내 돈 커피 vs 법카 커피", 540, 330, 88, YEL, -2, hl={"법카": (RED, 1.2), "vs": (SKY, 1.0)})


def label(t, t0, txt, col):
    s = pop(t, t0, 0.22)
    return (f'<g transform="translate(540 1730) scale({s:.3f})"><rect x="-190" y="-75" width="380" height="130" rx="65" fill="{col}" stroke="#22201C" stroke-width="9"/>'
            f'<text x="0" y="22" font-family="{J}" font-size="78" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="6" paint-order="stroke">{txt}</text></g>')


def bg_cafe(menu=True):
    s = [f'<rect width="{W}" height="{H}" fill="#F3E6D3"/>',
         f'<rect x="0" y="1420" width="{W}" height="500" fill="#A9774E" stroke="{LINE}" stroke-width="8"/>',
         f'<rect x="0" y="1380" width="{W}" height="50" fill="#C99A6B" stroke="{LINE}" stroke-width="7"/>']
    if menu:
        s.append(f'<rect x="120" y="470" width="840" height="420" rx="20" fill="#2F3346" stroke="{LINE}" stroke-width="9"/>')
        items = [("아메리카노", "4,500"), ("카페라떼", "5,000"), ("시그니처 라떼", "6,800"), ("조각 케이크", "7,500")]
        for i, (k, v) in enumerate(items):
            y = 560 + i * 85
            s.append(f'<text x="180" y="{y}" font-family="{J}" font-size="52" fill="#FFFFFF">{k}</text>'
                     f'<text x="900" y="{y}" font-family="{J}" font-size="52" fill="#FFE04D" text-anchor="end">{v}</text>')
    return "".join(s)


def cup(x, y, s=1.0, lab="Tall", whip=False, extra=""):
    w, h = 120 * s, 170 * s
    out = (f'<g transform="translate({x:.0f} {y:.0f})">'
           f'<path d="M{-w/2:.0f} {-h:.0f} L{w/2:.0f} {-h:.0f} L{w*0.4:.0f} 0 L{-w*0.4:.0f} 0 Z" fill="#FFFFFF" stroke="{LINE}" stroke-width="{6 * s ** 0.5:.0f}" stroke-linejoin="round"/>'
           f'<rect x="{-w*0.55:.0f}" y="{-h - 22 * s:.0f}" width="{w*1.1:.0f}" height="{24 * s:.0f}" rx="{8 * s:.0f}" fill="#6B4A3A" stroke="{LINE}" stroke-width="{5 * s ** 0.5:.0f}"/>'
           f'<rect x="{-w*0.44:.0f}" y="{-h*0.62:.0f}" width="{w*0.88:.0f}" height="{h*0.3:.0f}" fill="#7FBF8F"/>'
           f'<text x="0" y="{-h*0.4:.0f}" font-family="{J}" font-size="{28 * s:.0f}" fill="#FFFFFF" text-anchor="middle">{lab}</text>')
    if whip:
        for k in range(4):
            r = (60 - k * 12) * s
            out += f'<ellipse cx="0" cy="{-h - 22 * s - k * 34 * s:.0f}" rx="{r:.0f}" ry="{r*0.55:.0f}" fill="#FFFFFF" stroke="{LINE}" stroke-width="{5 * s ** 0.5:.0f}"/>'
        out += f'<circle cx="{8*s:.0f}" cy="{-h - 22*s - 4*34*s:.0f}" r="{14*s:.0f}" fill="{RED}" stroke="{LINE}" stroke-width="4"/>'
    return out + extra + '</g>'


def card(x, y, s, rot=-12, glow=0.0):
    g = f'<ellipse cx="0" cy="0" rx="{260*s:.0f}" ry="{170*s:.0f}" fill="#FFE04D" opacity="{0.35*glow:.2f}"/>' if glow else ""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s:.3f})">{g}'
            f'<rect x="-170" y="-105" width="340" height="210" rx="22" fill="#E8C35A" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="-130" y="-55" width="70" height="52" rx="8" fill="#C9A23A" stroke="{LINE}" stroke-width="5"/>'
            f'<text x="150" y="75" font-family="{J}" font-size="46" fill="#5A3C1E" text-anchor="end">법인카드</text></g>')


def order_slip(t, t0):
    lines = ["벤티 사이즈", "샷 추가 +", "시럽 추가 +", "휘핑 추가 +", "케이크도 +"]
    n = min(len(lines), int(max(0, t - t0) / 0.28) + 1)
    out = [f'<rect x="590" y="560" width="400" height="{110 + n * 72}" rx="16" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>',
           f'<text x="790" y="625" font-family="{J}" font-size="46" fill="{LINE}" text-anchor="middle">주문서</text>']
    for i in range(n):
        out.append(f'<text x="620" y="{700 + i * 72}" font-family="{J}" font-size="46" fill="{RED if i else LINE}">{lines[i]}</text>')
    return "".join(out)


def frame(t):
    s, ch, ov = [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < CUTS[1]:  # A1 내 돈: 메뉴판 앞 고민
        s.append(bg_cafe())
        sh = math.sin(t * 20) * 3
        ch.append(place(sq(t, eyes="shine", mouth="pout", tail="normal", extras=("phones", "noacorn", "tear"), head_rot=-6), 540 + sh, 1600, 1.0))
        ov.append(sub(t, 0.3, "(고민 3분째)", 540, 1000, 80, MNT, -4))
        ov.append(label(t, -1, "내 돈", "#4A90E2"))
    elif t < CUTS[2]:  # A2 내 돈: 톨 사이즈 아껴 마시기
        s.append(bg_cafe(menu=False))
        sip = 0.5 + 0.5 * math.sin((t - CUTS[1]) * 6)
        ch.append(place(sq(t, eyes="closed", mouth="pout", tail="normal", extras=("phones", "noacorn"), up_r=0.55), 540, 1600, 1.05))
        ov.append(cup(700, 1170 - sip * 10, 0.8, "Tall"))
        ov.append(sub(t, CUTS[1] + 0.3, "(한 모금씩 아껴 마심)", 540, 600, 80, MNT, -3))
        ov.append(label(t, CUTS[1], "내 돈", "#4A90E2"))
    elif t < CUTS[3]:  # B1 법카: 카드 번쩍 + 주문 폭주
        s.append(bg_cafe())
        pose, dy = hook_pose(t, CUTS[2])
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn", "sunglasses"), up_r=1.0, arm_r=-10), 380, 1600 + dy * 0.2, 1.0))
        ov.append(card(560, 1060, 0.7, -18, glow=0.5 + 0.5 * math.sin(t * 10)))
        ov.append(order_slip(t, CUTS[2] + 0.2))
        ov.append(label(t, CUTS[2], "법카", "#E5A400"))
    elif t < CUTS[4]:  # B2 법카: 벤티 + 휘핑 탑 + 케이크
        s.append(bg_cafe(menu=False))
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn", "sunglasses", "sparkle")), 360, 1600, 1.0))
        ov.append(cup(760, 1300, 1.7, "Venti", whip=True))
        ov.append(f'<g transform="translate(760 1360)"><path d="M-120 0 L120 0 L60 -90 Z" fill="#FFE0E6" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>'
                  f'<path d="M-120 0 L120 0" stroke="#FF7FA8" stroke-width="14"/><circle cx="55" cy="-90" r="16" fill="{RED}" stroke="{LINE}" stroke-width="4"/></g>')
        ov.append(sub(t, CUTS[3] + 0.3, "(망설임 0초)", 540, 600, 84, PNK, -3))
        ov.append(label(t, CUTS[3], "법카", "#E5A400"))
    else:  # B3 법카: 팀 전체 커피 10잔 탑 (점점 쌓임) — 마지막이 제일 셈
        s.append(bg_cafe(menu=False))
        n = min(10, 2 + int((t - CUTS[4]) / 0.22))
        wob = math.sin(t * 7) * (2 + n * 0.6)
        tray = [f'<g transform="rotate({wob:.1f} 540 1260)"><rect x="300" y="1240" width="480" height="34" rx="12" fill="#8E9AA8" stroke="{LINE}" stroke-width="7"/>']
        pos = [(-150, 0), (-50, 0), (50, 0), (150, 0), (-100, -175), (0, -175), (100, -175), (-50, -350), (50, -350), (0, -525)]
        for i in range(n):
            dx, dy = pos[i]
            tray.append(cup(540 + dx, 1240 + dy, 0.85, "Venti", whip=(i >= 7)))
        tray.append('</g>')
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn", "sunglasses"), up_l=0.7, up_r=0.7,
                           foot_l=max(0, math.sin(t * 12)) * 14, foot_r=max(0, -math.sin(t * 12)) * 14), 540, 1720, 0.95))
        ov.append("".join(tray))
        ov.append(f'<g transform="translate(880 700) rotate(6)"><rect x="-130" y="-70" width="260" height="140" rx="30" fill="#FFFFFF" stroke="#22201C" stroke-width="8"/>'
                  f'<text x="0" y="28" font-family="{J}" font-size="80" fill="{RED}" text-anchor="middle">{n}잔</text></g>')
        if t > CUTS[4] + 2.0:
            ov.append(sub(t, CUTS[4] + 2.0, "(팀 전체 거 + 내 거 2잔)", 540, 600, 74, MNT, -3, shake=3))
        ov.append(label(t, CUTS[4], "법카", "#E5A400"))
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
        ts = (0.0, 2.5, 4.4, 6.1, 7.6, 9.6)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/vs1_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/vs1_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_vs1_coffee.mp4"], check=True)
        print("video ok", n)
