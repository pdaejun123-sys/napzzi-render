"""넵쮜 5초 테스트 릴스: 지시 → 넵!(갸웃) → …오늘까지요? (꼬리 빵빵)"""
import math, os, re, subprocess, shutil
import cairosvg
from PIL import Image, ImageDraw
from squirrel3 import squirrel

W, H, FPS, DUR = 1080, 1920, 30, 5.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames"
FONT = "Noto Sans CJK KR"
LINE = "#4E3A2E"


def inner(svg):
    body = re.sub(r'^<svg[^>]*>', '', svg)
    body = body.replace('</svg>', '')
    return re.sub(r'<rect width="1080" height="1080" fill="[^"]*"/>', '', body, count=1)


def ease(t):
    t = max(0, min(1, t))
    return t * t * (3 - 2 * t)


def bubble(text, who, y, color):
    return (f'<rect x="90" y="{y}" width="900" height="200" rx="40" fill="#fff" stroke="{LINE}" stroke-width="7"/>'
            f'<text x="140" y="{y+62}" font-family="{FONT}" font-weight="700" font-size="40" fill="{color}">{who}</text>'
            f'<text x="140" y="{y+150}" font-family="{FONT}" font-weight="900" font-size="64" fill="{LINE}">{text}</text>')


cache = {}


def char(**kw):
    key = repr(sorted(kw.items()))
    if key not in cache:
        cache[key] = inner(squirrel(**kw))
    return cache[key]


def frame(t):
    # 장면 결정
    if t < 1.6:
        scene = 1
    elif t < 3.2:
        scene = 2
    else:
        scene = 3
    bounce = math.sin(t * 2 * math.pi * 1.6) * 10       # 둥실둥실
    sy, tilt, scale = 1.0, 0, 1.0
    if scene == 1:
        blink = 0.9 < t < 1.0
        kw = dict(eyes="closed" if blink else "shine", mouth="omega", tail="normal", extras=("phones",))
        cap = bubble("넵쮜씨, 이거 오늘까지 해줘요", "팀장님", 230, "#7A8A9A")
    elif scene == 2:
        p = ease((t - 1.6) / 0.3)
        tilt = -12 * p
        blink = 2.6 < t < 2.7
        kw = dict(eyes="closed" if blink else "shine", mouth="omega", tail="normal",
                  extras=("phones", "question") if t > 1.75 else ("phones",))
        cap = bubble("넵! (못 들음)", "넵쮜", 230, "#D9823F")
    else:
        p = (t - 3.2) / 0.35
        scale = 1 + 0.10 * math.exp(-4 * max(p, 0)) * math.cos(10 * max(p, 0)) if p >= 0 else 1
        kw = dict(eyes="angry", mouth="pout", tail="puff", extras=("phones", "angry_mark"))
        bounce *= 0.3
        shake = math.sin(t * 60) * 4
        bounce += shake
        cap = bubble("…오늘까지요??", "넵쮜", 230, "#D9823F")
    kw["tilt"] = tilt
    c = char(**kw)
    cx, cy = 540, 1050
    g = (f'<g transform="translate(0 {560 + bounce:.1f}) translate({cx} {cy-560}) scale({scale:.3f}) translate({-cx} {-(cy-560)})">{c}</g>')
    brand = f'<text x="540" y="1800" font-family="{FONT}" font-weight="900" font-size="44" fill="#C9A27A" text-anchor="middle">넵쮜 · 신입 다람쥐</text>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect width="{W}" height="{H}" fill="#FFF6EA"/>{cap}{g}{brand}</svg>')


if __name__ == "__main__":
    shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
    n = int(DUR * FPS)
    for i in range(n):
        cairosvg.svg2png(bytestring=frame(i / FPS).encode(), write_to=f"{FR}/{i:04d}.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", f"{O}/napzzi_test.mp4"], check=True)
    # 확인용 스틸 3장
    strip = Image.new("RGB", (1620, 960), "white")
    for k, t in enumerate((0.5, 2.3, 3.9)):
        im = Image.open(f"{FR}/{int(t*FPS):04d}.png").resize((540, 960))
        strip.paste(im, (k * 540, 0))
    strip.save(f"{O}/motion_check.png")
    print("ok", n)
