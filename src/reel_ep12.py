"""EP.12 화상회의 중 신입이 저지른 실수 (약 10초) — 마이크 켜진 줄 모름 → 점심 메뉴 회의 → 발표는 넵쮜"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, skull
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam, zoom_punch, hook_pose
from reel_ep6 import my_bubble
from reel_ep7 import boss
from reel_ep8 import boss_happy

FPS, DUR = 30, 10.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep12"
S2, S3, S4, S5, S6, S7 = 1.8, 3.4, 5.0, 6.2, 7.4, 8.9
# 2x2 화상회의 타일 (x, y, w, h)
TILES = [(40, 470, 490, 560), (550, 470, 490, 560), (40, 1050, 490, 560), (550, 1050, 490, 560)]


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="360" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.12</tspan></text></g>')


def mic_icon(x, y, on, s=1.0):
    col = "#3CC46B" if on else "#E2453C"
    slash = "" if on else f'<path d="M-26 -34 L26 34" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/>'
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><circle r="44" fill="{col}" stroke="{LINE}" stroke-width="6"/>'
            f'<rect x="-12" y="-28" width="24" height="38" rx="12" fill="#FFFFFF"/>'
            f'<path d="M-20 0 Q-20 22 0 22 Q20 22 20 0 M0 22 V32" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round"/>{slash}</g>')


def tile_frame(i, name, mic_on, talking=False):
    x, y, w, h = TILES[i]
    ring = f'<rect x="{x - 6}" y="{y - 6}" width="{w + 12}" height="{h + 12}" rx="26" fill="none" stroke="#3CC46B" stroke-width="10"/>' if talking else ""
    return (ring + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="none" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="{x + 16}" y="{y + h - 70}" width="{len(name) * 40 + 30}" height="54" rx="14" fill="#22252F" opacity="0.85"/>'
            f'<text x="{x + 31}" y="{y + h - 30}" font-family="{J}" font-size="38" fill="#FFFFFF">{name}</text>'
            + mic_icon(x + w - 60, y + h - 50, mic_on, 0.7))


def tile_bg(i, col):
    x, y, w, h = TILES[i]
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{col}"/>'


def head(cx, cy, s, mood="flat", hair="#4A4F5E", skin="#C7CCD6"):
    eyes = {"flat": "M-34 -6 H-14 M14 -6 H34", "stare": None, "happy": "M-36 -4 Q-24 -20 -12 -4 M12 -4 Q24 -20 36 -4"}[mood]
    e = (f'<circle cx="-24" cy="-6" r="10" fill="{LINE}"/><circle cx="24" cy="-6" r="10" fill="{LINE}"/>' if mood == "stare" else
         f'<path d="{eyes}" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>')
    mouth = '<path d="M-22 34 Q0 50 22 34" fill="none" stroke="#22201C" stroke-width="7" stroke-linecap="round"/>' if mood == "happy" else \
            '<path d="M-14 36 H14" stroke="#22201C" stroke-width="7" stroke-linecap="round"/>'
    return (f'<g transform="translate({cx} {cy}) scale({s:.3f})"><path d="M-130 260 Q-130 110 0 100 Q130 110 130 260 Z" fill="#8E98A6" stroke="{LINE}" stroke-width="8"/>'
            f'<circle r="100" fill="{skin}" stroke="{LINE}" stroke-width="8"/>'
            f'<path d="M-96 -30 Q-80 -116 0 -108 Q80 -116 96 -30 Q50 -78 0 -74 Q-50 -78 -96 -30 Z" fill="{hair}"/>{e}{mouth}</g>')


def grid(t, nep_mic=True, mood="flat", boss_mode="talk", raise_hands=False):
    """배경 레이어(타일 배경) / 오버레이(사람·프레임) 분리 반환"""
    bgs = tile_bg(0, "#E7ECF3") + tile_bg(1, "#F3EDE4") + tile_bg(2, "#E9F2E6") + tile_bg(3, "#FFE9EF")
    ov = []
    # 팀장님 (0)
    bx, by = TILES[0][0] + 245, TILES[0][1] + 330
    if boss_mode == "happy":
        ov.append(f'<g transform="translate({bx} {by}) scale(0.9) translate({-bx} {-by})">' + boss_happy(t, bx, by, 1.0) + '</g>')
    else:
        ov.append(f'<g transform="translate({bx} {by}) scale(0.9) translate({-bx} {-by})">' + boss(t, bx, by + (3 * math.sin(t * 14) if boss_mode == "talk" else 0), 1.0, cry=False, stare=(boss_mode == "stare")) + '</g>')
    # 동료 2명 (1, 2)
    for i, (hair, skin) in ((1, ("#5A3C2E", "#E8C8A8")), (2, ("#2B2F40", "#D9C2A6"))):
        cx, cy = TILES[i][0] + 245, TILES[i][1] + 300
        ov.append(head(cx, cy, 1.0, mood, hair, skin))
        if raise_hands:
            ov.append(f'<g transform="translate({cx + 110} {cy - 40}) rotate(-10)"><rect x="-26" y="-120" width="52" height="140" rx="26" fill="{skin}" stroke="{LINE}" stroke-width="7"/></g>')
    ov += [tile_frame(0, "팀장님", boss_mode in ("talk", "happy"), talking=(boss_mode == "talk")),
           tile_frame(1, "대리님", False), tile_frame(2, "주임님", False),
           tile_frame(3, "넵쮜", nep_mic)]
    return bgs, "".join(ov)


def nep_in_tile(t, **kw):
    x, y, w, h = TILES[3]
    c = sq(t, **kw)
    return (f'<defs><clipPath id="tclip"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22"/></clipPath></defs>'
            f'<g clip-path="url(#tclip)">' + place(c, x + w / 2, y + h + 60, 0.62) + '</g>')


def bg_room():
    return (f'<rect width="{W}" height="{H}" fill="#FFE9EF"/>'
            f'<rect x="660" y="520" width="300" height="320" rx="14" fill="#BFE6F7" stroke="{LINE}" stroke-width="8"/>'
            f'<path d="M810 520 V840 M660 680 H960" stroke="{LINE}" stroke-width="7"/>'
            f'<rect x="0" y="1420" width="{W}" height="500" fill="#E2C9A8" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="80" y="1300" width="420" height="140" rx="16" fill="#B58B62" stroke="{LINE}" stroke-width="8"/>')


def snack(x, y):
    return (f'<g transform="translate({x} {y}) rotate(-8)"><path d="M-70 -90 L70 -90 L60 90 L-60 90 Z" fill="#FFB347" stroke="{LINE}" stroke-width="7"/>'
            f'<text x="0" y="10" font-family="{J}" font-size="40" fill="#FFFFFF" text-anchor="middle" stroke="{LINE}" stroke-width="4" paint-order="stroke">과자</text></g>')


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅: 회의 그리드 — 다들 진지, 넵쮜만 과자 (마이크 초록)
        s.append(f'<rect width="{W}" height="{H}" fill="#2B2F40"/>')
        bgs, o = grid(t)
        s.append(bgs)
        ch.append(nep_in_tile(t, eyes="happy", mouth="omega", tail="wag", extras=("phones", "noacorn"), up_r=0.6))
        ov.append(o)
        ov.append(words(t, -2, "화상회의 중", 540, 260, 92, ORG, -2))
        ov.append(words(t, -2, "신입이 저지른 실수", 540, 390, 96, ORG, -2, hl={"실수": (RED, 1.25)}))
    elif t < S4:  # 2~3. 넵쮜 방: 혼잣말 점점 위험해짐
        s.append(bg_room())
        stretch = t < S3
        ch.append(place(sq(t, eyes="closed" if stretch else "happy", mouth="o" if stretch else "omega", tail="wag", extras=("phones", "noacorn"),
                           up_l=0.9 if stretch else 0, up_r=0.9 if stretch else 0.5, mo=0.6), 380, 1620, 1.05))
        ov.append(snack(700, 1250))
        if stretch:
            ov.append(my_bubble(t, S2 + 0.1, ["아~ 배고프다.."], cps=22))
        else:
            ov.append(my_bubble(t, S3, ["팀장님 회의는", "언제 끝나지.."], cps=24))
        ov.append(mic_icon(900, 420, True, 1.3))
        ov.append(sub(t, S2 + 0.2, "(혼잣말)", 540, 1760, 90, MNT, -3))
    elif t < S5:  # 4. 그리드: 전원 정지 (정적)
        s.append(f'<rect width="{W}" height="{H}" fill="#2B2F40"/>')
        bgs, o = grid(t, mood="stare", boss_mode="stare")
        s.append(bgs)
        ch.append(nep_in_tile(t, eyes="happy", mouth="omega", tail="wag", extras=("phones", "noacorn")))
        ov.append(o)
        ov.append(sub(t, S4 + 0.1, "(정적)", 540, 330, 120, SKY, -3))
    elif t < S6:  # 5. 마이크 초록불 발견
        s.append(bg_room())
        pose, dy = hook_pose(t, S5 + 0.2)
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), **pose), 380, 1620 + dy * 0.2, 1.05))
        ov.append(mic_icon(760, 900, True, 2.4 * pop(t, S5, 0.25)))
        ov.append(sub(t, S5 + 0.25, "마이크 ON", 760, 700, 110, RED, 4, shake=7))
    elif t < S7:  # 6. 팀장님: 김치찌개 어때? → 점심 투표 (안도)
        s.append(f'<rect width="{W}" height="{H}" fill="#2B2F40"/>')
        bgs, o = grid(t, mood="happy", boss_mode="happy", raise_hands=t > S6 + 0.6)
        s.append(bgs)
        ch.append(nep_in_tile(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn", "sparkle")))
        ov.append(o)
        ov.append(my_bubble(t, S6, ["..김치찌개 어때?"], cps=22, who="팀장님", fill="#FFFFFF", tag="#7A8A9A").replace(
            'translate(540 700)', 'translate(540 260)').replace('translate(-540 -700)', 'translate(-540 -330)'))
        if t > S6 + 0.6:
            ov.append(sub(t, S6 + 0.6, "(점심 메뉴 회의 시작)", 540, 1720, 80, MNT, -3))
    else:  # 7. 반전(한 컷, 크게): 회의는 넵쮜 발표하고 끝나요~
        s.append(bg_room())
        es = 1 + 0.45 * (1 - (1 - min(1, (t - S7 - 0.35) / 0.15)) ** 3) if t > S7 + 0.35 else 1.0
        ch.append(place(sq(t, eyes="shine", mouth="o" if es > 1 else "grin", tail="puff" if es > 1 else "wag", extras=("phones", "noacorn"),
                           eye_s=es, mo=min(1, (es - 1) / 0.45)), 380, 1620, 1.05))
        ov.append(my_bubble(t, S7, ["회의는 넵쮜씨", "발표하고 끝나요~"], cps=30, who="팀장님", fill="#FFFFFF", tag="#7A8A9A"))
        if t > S7 + 0.35:
            top.append(f'<g transform="translate(540 1500) rotate(-4) scale({pop(t, S7 + 0.35, 0.2):.3f})">'
                       f'<rect x="-420" y="-110" width="840" height="200" rx="40" fill="{RED}" stroke="#22201C" stroke-width="10"/>'
                       f'<text x="0" y="40" font-family="{J}" font-size="120" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="8" paint-order="stroke">다음 발표: 넵쮜</text></g>')
            top.append(skull(t, S7 + 0.5, 900, 1150, 0.42))
    ov = [o for o in ov if o]
    ov.append(series_tag())
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(ov + top)


def render_frame(t, out, seed):
    b, c, o = frame(t)
    composite([clean(b, W, H), render_layer(c, W, H, seed), clean(o, W, H)], out)


def work(i):
    render_frame(i / FPS, f"{FR}/{i:04d}.png", (i // 3) * 11)
    return i


if __name__ == "__main__":
    from PIL import Image
    if os.environ.get("MODE", "stills") == "stills":
        ts = (0.0, 2.6, 4.4, 5.6, 6.8, 8.4, 9.6)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep12_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep12_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep12_mic.mp4"], check=True)
        print("video ok", n)
