"""EP.17 「아무거나」 63번 (약 11초)
11:58 팀장님 "점심 뭐 먹을래?" → 넵쮜 "아무거나요" → "그럼 김치찌개?" "넵!" → 같은 자리 같은 메뉴
→ 넵쮜 메모장 '점심 기록' 김치찌개 62→63 → "내일은 진짜 다른 거 말해야지"
→ 반전: 팀장님 메모장 "넵쮜 좋아하는 거: 김치찌개 (63회 확인)" → 둘 다 만족"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep2 import bg_office
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam
from reel_ep4 import boss_bubble
from reel_ep7 import boss, clock
from reel_ep8 import boss_happy
from reel_ep14b import monitor, desk_front, MX, MY, MW, MH

FPS, DUR = 30, 11.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep17"
S2, S3, S4, S5, S6, S7 = 1.9, 3.1, 4.5, 6.5, 7.9, 9.7
NX, NY, NS = 300, 1570, 0.85


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="360" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.17</tspan></text></g>')


def caps(t):
    return (words(t, -2, "“아무거나요”가", 540, 290, 74, ORG, -2, hl={"“아무거나요”가": (YEL, 1.15)}) +
            words(t, -2, "63번 쌓이면 생기는 일", 540, 400, 70, ORG, -2, hl={"63번": (RED, 1.2)}))


def screen_work():
    return (f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#FFFFFF"/>'
            + "".join(f'<rect x="{MX + 30}" y="{MY + 40 + i * 44}" width="{MW - 80 - (i % 3) * 60}" height="18" rx="9" fill="#C9D3E0"/>' for i in range(5)))


def my_bubble(t, t0, text, x=560, y=1060, size=64):
    """넵쮜 말풍선 (노랑)"""
    s = pop(t, t0)
    if s <= 0:
        return ""
    w = 80 + len(text) * size * 0.95
    return (f'<g transform="translate({x} {y}) scale({s:.3f})">'
            f'<path d="M{-w / 2 + 60} 60 L{-w / 2 + 10} 140 L{-w / 2 + 130} 70 Z" fill="#FFE04D" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="{-w / 2}" y="-70" width="{w}" height="140" rx="50" fill="#FFE04D" stroke="{LINE}" stroke-width="8"/>'
            f'<text x="0" y="{size * 0.36:.0f}" font-family="{J}" font-size="{size}" fill="{LINE}" text-anchor="middle">{text}</text></g>')


def badge(t, t0, text, x, y, col=RED, rot=-5, size=56):
    s = pop(t, t0)
    if s <= 0:
        return ""
    w = 70 + len(text) * size * 0.92
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s:.3f})"><rect x="{-w / 2}" y="-55" width="{w}" height="110" rx="34" fill="{col}" stroke="#22201C" stroke-width="8"/>'
            f'<text x="0" y="{size * 0.36:.0f}" font-family="{J}" font-size="{size}" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="6" paint-order="stroke">{text}</text></g>')


# ---------- 김치찌개집 ----------
def bg_restaurant():
    return (f'<rect width="{W}" height="{H}" fill="#F3E3C8"/>'
            f'<rect x="0" y="0" width="{W}" height="200" fill="#E7D2AE"/>'
            f'<rect x="250" y="560" width="580" height="150" rx="16" fill="#C8352E" stroke="{LINE}" stroke-width="9"/>'
            f'<text x="540" y="660" font-family="{J}" font-size="78" fill="#FFFFFF" text-anchor="middle">김치찌개 전문</text>'
            f'<rect x="760" y="780" width="220" height="300" rx="10" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
            f'<text x="870" y="840" font-family="{J}" font-size="40" fill="{LINE}" text-anchor="middle">메뉴</text>'
            f'<text x="870" y="905" font-family="{J}" font-size="34" fill="{LINE}" text-anchor="middle">김치찌개</text>'
            f'<text x="870" y="960" font-family="{J}" font-size="34" fill="#9AA0AA" text-anchor="middle">된장찌개</text>'
            f'<text x="870" y="1015" font-family="{J}" font-size="34" fill="#9AA0AA" text-anchor="middle">제육볶음</text>'
            f'<rect x="0" y="1180" width="{W}" height="740" fill="#D9C3A0"/>')


def table_front():
    return (f'<rect x="-20" y="1420" width="{W + 40}" height="80" fill="#B07A4C" stroke="{LINE}" stroke-width="9"/>'
            f'<rect x="-20" y="1500" width="{W + 40}" height="440" fill="#94643C" stroke="{LINE}" stroke-width="9"/>')


def stew(t, x, y, s=1.0):
    st = ""
    for k in range(3):
        ph = (t * 0.9 + k / 3) % 1
        st += (f'<path d="M{-50 + k * 50} {-70 - ph * 120:.0f} q-20 -30 0 -60 q20 -30 0 -60" fill="none" stroke="#FFFFFF" stroke-width="9" '
               f'stroke-linecap="round" opacity="{0.8 * (1 - ph):.2f}"/>')
    return (f'<g transform="translate({x} {y}) scale({s:.3f})">{st}'
            f'<ellipse cx="0" cy="20" rx="150" ry="62" fill="#5A5A5A" stroke="{LINE}" stroke-width="8"/>'
            f'<ellipse cx="0" cy="0" rx="140" ry="48" fill="#D8432F" stroke="{LINE}" stroke-width="7"/>'
            f'<rect x="-70" y="-18" width="44" height="30" rx="6" fill="#F4F1E8" stroke="{LINE}" stroke-width="4"/>'
            f'<path d="M10 -10 q30 -18 60 0" fill="none" stroke="#2F8F3A" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M-150 10 h-40 M150 10 h40" stroke="{LINE}" stroke-width="12" stroke-linecap="round"/></g>')


# ---------- 메모장 화면 ----------
def memo_phone(t, t0, title, rows, owner_col="#2E3047", label=None):
    s = pop(t, t0)
    if s <= 0:
        return ""
    p = [f'<rect x="170" y="560" width="740" height="1000" rx="70" fill="{owner_col}" stroke="{LINE}" stroke-width="10"/>',
         f'<rect x="200" y="640" width="680" height="860" rx="26" fill="#FFF8D6"/>',
         f'<text x="240" y="720" font-family="{J}" font-size="52" fill="{LINE}">{title}</text>',
         f'<path d="M240 745 H840" stroke="#E5A400" stroke-width="5"/>', rows]
    if label:
        p.append(label)
    return f'<g transform="translate(540 1060) scale({s:.3f}) translate(-540 -1060)">{"".join(p)}</g>'


def lunch_log(t):
    """김치찌개 기록 스크롤 + 62→63"""
    sc = ease(min(1, max(0, (t - S4 - 0.2) / 0.9)))
    rows = []
    for i in range(13):
        n = 50 + i
        y = 810 + i * 70 - sc * 520
        if 760 < y < 1480:
            rows.append(f'<text x="250" y="{y:.0f}" font-family="{J}" font-size="42" fill="#7A6A50">{n}일차</text>'
                        f'<text x="420" y="{y:.0f}" font-family="{J}" font-size="44" fill="{LINE}">김치찌개</text>')
    n = 62 if t < S4 + 1.3 else 63
    b = 1 + 0.35 * max(0, 1 - (t - S4 - 1.3) / 0.15) if t >= S4 + 1.3 else 1
    rows.append(f'<g transform="translate(540 1440) scale({b:.3f})"><rect x="-300" y="-60" width="600" height="110" rx="30" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
                f'<text x="-260" y="18" font-family="{J}" font-size="46" fill="{LINE}">오늘</text>'
                f'<text x="0" y="18" font-family="{J}" font-size="46" fill="{LINE}" text-anchor="middle">김치찌개</text>'
                f'<text x="270" y="22" font-family="{J}" font-size="62" fill="{RED}" text-anchor="end">{n}번째</text></g>')
    return "".join(rows)


def boss_log(t):
    rows = (f'<text x="240" y="830" font-family="{J}" font-size="44" fill="#7A6A50">팀원 메모</text>'
            f'<text x="240" y="930" font-family="{J}" font-size="48" fill="{LINE}">넵쮜 좋아하는 거:</text>'
            f'<text x="240" y="1020" font-family="{J}" font-size="62" fill="{RED}">김치찌개</text>'
            f'<text x="240" y="1100" font-family="{J}" font-size="44" fill="{LINE}">(63회 확인 완료)</text>'
            f'<text x="240" y="1220" font-family="{J}" font-size="40" fill="#7A6A50">“아무거나” = 김치찌개</text>')
    tag = (f'<rect x="210" y="580" width="200" height="50" rx="18" fill="#7A8A9A" stroke="{LINE}" stroke-width="5"/>'
           f'<text x="310" y="616" font-family="{J}" font-size="32" fill="#FFF" text-anchor="middle">팀장님 폰</text>')
    return memo_phone(t, S6, "메모", rows, owner_col="#5A6070", label=tag)


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 11:58 "점심 뭐 먹을래?" → "아무거나요"
        s += [bg_office(), clock("11:58", 880, 720, s=0.75), monitor(screen_work())]
        ch.append(place(sq(t, eyes="shine", mouth="omega", tail="normal", extras=("phones", "noacorn")), NX, NY, NS))
        ov.append(desk_front())
        top.append(boss_bubble(t, 0.1, "점심 뭐 먹을래?", cps=18, angry=False))
        top.append(my_bubble(t, 0.9, "아무거나요", 620, 1000))
        top.append(badge(t, 1.25, "63번째 ‘아무거나’", 560, 1600))
    elif t < S3:  # 2. "그럼 김치찌개?" → "넵!"
        s += [bg_office(), clock("11:59", 880, 720, s=0.75), monitor(screen_work())]
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn"), up_r=0.9), NX, NY, NS))
        ov.append(desk_front())
        top.append(boss_bubble(t, S2, "그럼 김치찌개?", cps=18, angry=False))
        top.append(my_bubble(t, S2 + 0.6, "넵!", 620, 1000, 80))
    elif t < S4:  # 3. 같은 자리, 같은 메뉴
        s += [bg_restaurant(), boss_happy(t, 800, 1130, 1.05)]
        ch.append(place(sq(t, eyes="shine", mouth="omega", tail="normal", extras=("phones", "noacorn")), NX, NY - 120, NS))
        ov += [table_front(), stew(t, 300, 1440, 0.9), stew(t, 800, 1440, 0.9)]
        top.append(sub(t, S3 + 0.15, "(같은 자리 같은 메뉴)", 540, 860, 76, MNT, -3))
    elif t < S5:  # 4. 넵쮜 메모장 '점심 기록' 62 → 63
        s += [bg_restaurant()]
        ov.append(table_front())
        top.append(memo_phone(t, S4, "점심 기록", lunch_log(t)))
    elif t < S6:  # 5. "내일은 진짜 다른 거 말해야지"
        s += [bg_restaurant(), boss_happy(t, 800, 1130, 1.05)]
        ch.append(place(sq(t, eyes="angry", mouth="pout", tail="puff", extras=("phones", "noacorn"), sx=1.04), NX, NY - 120, NS))
        ov += [table_front(), stew(t, 300, 1440, 0.9), stew(t, 800, 1440, 0.9)]
        top.append(sub(t, S5 + 0.1, "(내일은 진짜", 400, 900, 78, MNT, -4))
        top.append(sub(t, S5 + 0.35, "다른 거 말해야지)", 450, 1010, 78, MNT, -4))
    elif t < S7:  # 6. 반전: 팀장님 메모장
        s += [bg_restaurant()]
        ov.append(table_front())
        top.append(boss_log(t))
        top.append(sub(t, S6 + 0.8, "(팀장님은 다 알고 있었다)", 540, 1680, 66, MNT, -3))
    else:  # 7. 둘 다 만족
        s += [bg_restaurant(), boss_happy(t, 800, 1130, 1.05)]
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn", "sparkle")), NX, NY - 120, NS))
        ov += [table_front(), stew(t, 300, 1440, 0.9), stew(t, 800, 1440, 0.9)]
        if t > S7 + 0.3:
            top.append(f'<g transform="translate(540 1730) rotate(-4) scale({pop(t, S7 + 0.3, 0.2):.3f})">'
                       f'<rect x="-460" y="-105" width="920" height="190" rx="44" fill="{RED}" stroke="#22201C" stroke-width="10"/>'
                       f'<text x="0" y="40" font-family="{J}" font-size="92" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="9" paint-order="stroke">아무거나 = 김치찌개</text></g>')
    ov = [o for o in ov if o]
    top = [o for o in top if o]
    top.append(caps(t))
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
        ts = (1.6, 2.8, 4.0, 6.2, 7.4, 9.2, 10.6)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep17_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep17_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep17_anything.mp4"], check=True)
        print("video ok", n)
