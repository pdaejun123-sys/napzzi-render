"""넵쮜 소개 영상 — 12초, 1080x1920 (캐릭터만 손그림, 나머지 클린)"""
import math, os, sys, subprocess, shutil
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import char, place, sub, skull, star, ease, pop, W, H, LINE
from reel_hwacance import YEL, ORG, PNK, SKY, RED, WHT, MNT
from handdrawn import render_layer, clean, composite

FPS, DUR = 30, 12.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_intro"
J = "Jua"


def wrap(parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(parts) + "</svg>"


def bg(color="#FFE4EC"):
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#FFFFFF" opacity="0.6"/>'
                   for x in range(60, W, 160) for y in range(80 + (x // 160 % 2) * 80, H, 160))
    return f'<rect width="{W}" height="{H}" fill="{color}"/>{dots}'


def badge(t, t0):
    s = pop(t, t0)
    if s <= 0:
        return ""
    rows = [("이름", "넵쮜"), ("직급", "신입 (입사 n일차)"), ("종", "다람쥐"), ("특기", "\"넵!\"")]
    p = [f'<path d="M-90 -330 L-40 -250 M90 -330 L40 -250" stroke="#4C7BD0" stroke-width="16" stroke-linecap="round"/>',
         f'<rect x="-400" y="-260" width="800" height="560" rx="36" fill="#FFFFFF" stroke="{LINE}" stroke-width="10"/>',
         f'<rect x="-400" y="-260" width="800" height="110" rx="36" fill="#9FC8F0" stroke="{LINE}" stroke-width="10"/>',
         f'<rect x="-60" y="-282" width="120" height="40" rx="12" fill="#DDE6EE" stroke="{LINE}" stroke-width="7"/>',
         f'<text x="0" y="-180" font-family="{J}" font-size="62" fill="{LINE}" text-anchor="middle">사원증</text>']
    for i, (k, v) in enumerate(rows):
        y = -70 + i * 95
        p.append(f'<text x="-330" y="{y}" font-family="{J}" font-size="56" fill="#9A7B66">{k}</text>')
        p.append(f'<text x="-150" y="{y}" font-family="{J}" font-size="60" fill="{LINE}">{v}</text>')
    return f'<g transform="translate(540 650) rotate(-2) scale({s:.3f})">{"".join(p)}</g>'


def arrow(t, t0, x1, y1, x2, y2):
    if t < t0:
        return ""
    p = ease((t - t0) / 0.25)
    xe, ye = x1 + (x2 - x1) * p, y1 + (y2 - y1) * p
    a = math.atan2(y2 - y1, x2 - x1)
    hx = [(xe, ye), (xe - 40 * math.cos(a - 0.5), ye - 40 * math.sin(a - 0.5)), (xe - 40 * math.cos(a + 0.5), ye - 40 * math.sin(a + 0.5))]
    head = " ".join(f"{x:.0f},{y:.0f}" for x, y in hx) if p > 0.9 else ""
    out = f'<path d="M{x1} {y1} L{xe:.0f} {ye:.0f}" stroke="#E2453C" stroke-width="14" stroke-linecap="round"/>'
    if head:
        out += f'<polygon points="{head}" fill="#E2453C"/>'
    return out


def frame(t):
    s, ch, ov = [bg()], [], []
    bob = math.sin(t * 2 * math.pi * 1.4) * 8
    if t < 2.0:  # 1. 훅
        c = char(eyes="shine", mouth="omega", extras=("phones", "nonotes"))
        ch.append(place(c, 540, 1700 + bob, 1.35))
        ov.append(sub(t, 0.0, "우리 팀에", 540, 260, 92, YEL, -2))
        ov.append(sub(t, 0.35, "신입이 들어왔다", 540, 400, 110, ORG, -3))
    elif t < 4.5:  # 2. 사원증
        c = char(eyes="shine", mouth="grin", tail="wag", extras=("phones", "nonotes"))
        ch.append(place(c, 540, 1880 + bob, 0.95))
        ov.append(badge(t, 2.0))
    elif t < 5.65:  # 3a. 헤드폰
        c = char(eyes="shine", mouth="omega", extras=("phones", "nonotes"))
        ch.append(place(c, 540, 1650, 1.25))
        ov.append(sub(t, 4.5, "헤드폰", 540, 260, 100, SKY, -2))
        ov.append(sub(t, 4.6, "말 안 들림 (물리적으로)", 540, 390, 70, YEL, -2))
        ov.append(arrow(t, 4.7, 160, 640, 230, 860))
    elif t < 6.8:  # 3b. 도토리
        c = char(eyes="happy", mouth="grin", extras=("phones", "nonotes"))
        ch.append(place(c, 540, 1700, 1.25))
        ov.append(sub(t, 5.65, "도토리 = 월급", 540, 260, 100, ORG, -2))
        ov.append(sub(t, 5.75, "(세상에서 제일 소중)", 540, 390, 70, MNT, -2))
        ov.append(arrow(t, 5.85, 880, 1100, 650, 1380))
    elif t < 8.0:  # 3c. 꼬리
        puff = t < 7.4
        c = char(eyes="angry" if puff else "happy", mouth="pout" if puff else "grin",
                 tail="puff" if puff else "wag", extras=("phones", "nonotes") + (("angry_mark",) if puff else ()))
        ch.append(place(c, 540, 1700, 1.05))
        ov.append(sub(t, 6.8, "꼬리", 540, 260, 100, PNK, -2))
        ov.append(sub(t, 6.9, "기분 다 티 남", 540, 390, 80, YEL, -2))
    elif t < 10.5:  # 4. 넌씨눈 예고
        tilt = -12 * ease((t - 8.0) / 0.3)
        c = char(eyes="shine", mouth="omega", extras=("phones", "nonotes", "question"), tilt=tilt)
        ch.append(place(c, 540, 1700 + bob, 1.15))
        ov.append(skull(t, 8.5, 230, 600, 0.6))
        ov.append(sub(t, 8.9, "이 신입, 괜찮을까..?", 540, 300, 84, RED, -2))
    else:  # 5. 엔딩
        hop = abs(math.sin((t - 10.5) * 2 * math.pi * 1.5)) * 45
        c = char(eyes="happy", mouth="grin", tail="wag", extras=("phones", "nonotes"))
        ch.append(place(c, 540, 1700 - hop, 1.15))
        ov.append(sub(t, 10.5, "넵! 잘 부탁드립니다!", 540, 320, 96, YEL, -3))
        for i, (sx, sy, sr) in enumerate(((150, 900, 44), (930, 820, 38), (900, 1250, 28), (170, 1300, 30))):
            ov.append(star(sx, sy, sr * (1 + 0.25 * math.sin(t * 8 + i))))
    return wrap(s), wrap(ch), wrap(ov)


def render_frame(t, out, seed):
    b, c, o = frame(t)
    composite([clean(b, W, H), render_layer(c, W, H, seed), clean(o, W, H)], out)


def work(i):
    render_frame(i / FPS, f"{FR}/{i:04d}.png", (i // 3) * 11)
    return i


if __name__ == "__main__":
    mode = os.environ.get("MODE", "full")
    if mode == "stills":
        from PIL import Image
        os.makedirs(f"{O}/intro_stills", exist_ok=True)
        ts = (1.2, 3.3, 5.2, 6.3, 7.1, 9.6, 11.4)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/intro_stills/s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/intro_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            for _ in pool.imap_unordered(work, range(n), chunksize=4):
                pass
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_intro.mp4"], check=True)
        print("video ok", n)
