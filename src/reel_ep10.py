"""EP.10 회식은 업무의 연장이라던 팀장님께, 신입이 보낸 것 — 실제 화제 사연(2026.8) 모티브, 약 12.8초"""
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
from reel_ep7 import boss, clock, dark
from reel_ep8 import boss_happy

FPS, DUR = 30, 12.8
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep10"
S2, S3, S4, S5, S6 = 1.8, 3.5, 5.2, 6.6, 9.6
X, Y, SC = 300, 1600, 1.05


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="360" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.10</tspan></text></g>')


def bg_bbq():
    s = [f'<rect width="{W}" height="{H}" fill="#6B4A3A"/>',
         f'<rect x="0" y="0" width="{W}" height="560" fill="#5A3C2E"/>']
    for x in (180, 540, 900):
        s.append(f'<path d="M{x} 0 V200" stroke="#2B201A" stroke-width="6"/><ellipse cx="{x}" cy="240" rx="70" ry="50" fill="#FFB347" stroke="{LINE}" stroke-width="7"/>'
                 f'<ellipse cx="{x}" cy="240" rx="120" ry="90" fill="#FFE04D" opacity="0.18"/>')
    s.append(f'<rect x="60" y="640" width="400" height="160" rx="16" fill="#F4E3C8" stroke="{LINE}" stroke-width="7"/>'
             f'<text x="260" y="740" font-family="{J}" font-size="62" fill="#B5432F" text-anchor="middle">삼겹살 1인분</text>')
    s.append(f'<rect x="0" y="1400" width="{W}" height="520" fill="#8A5A3C" stroke="{LINE}" stroke-width="8"/>')
    return "".join(s)


def grill_table():
    meat = "".join(f'<rect x="{430 + i * 70}" y="{1395 + (i % 2) * 18}" width="60" height="26" rx="8" fill="#E9A3A0" stroke="{LINE}" stroke-width="4"/>' for i in range(4))
    return (f'<rect x="40" y="1460" width="1000" height="70" rx="14" fill="#C08A5A" stroke="{LINE}" stroke-width="8"/>'
            f'<ellipse cx="540" cy="1430" rx="230" ry="60" fill="#3A3F55" stroke="{LINE}" stroke-width="8"/>'
            f'<ellipse cx="540" cy="1420" rx="190" ry="44" fill="#55596E"/>{meat}'
            f'<rect x="830" y="1300" width="60" height="140" rx="12" fill="#7FBF8F" stroke="{LINE}" stroke-width="6" opacity="0.95"/>'
            f'<rect x="900" y="1360" width="56" height="80" rx="8" fill="#FFFFFF" stroke="{LINE}" stroke-width="6"/>')


def form(t, t0):
    """연장근무 신청서"""
    s = pop(t, t0)
    if s <= 0:
        return ""
    rows = [("일시", "회식날 19:00~23:00"), ("사유", "회식 (업무의 연장)"), ("신청", "연장근무 4시간")]
    p = [f'<rect x="-380" y="-250" width="760" height="500" rx="28" fill="#FFFFFF" stroke="{LINE}" stroke-width="10"/>',
         f'<rect x="-380" y="-250" width="760" height="100" rx="28" fill="#FFE04D" stroke="{LINE}" stroke-width="10"/>',
         f'<text x="0" y="-180" font-family="{J}" font-size="58" fill="{LINE}" text-anchor="middle">연장근무 신청서</text>']
    for i, (k, v) in enumerate(rows):
        y = -60 + i * 100
        p.append(f'<text x="-320" y="{y}" font-family="{J}" font-size="48" fill="#9A7B66">{k}</text>'
                 f'<text x="-180" y="{y}" font-family="{J}" font-size="52" fill="{LINE}">{v}</text>')
    stamp = pop(t, t0 + 0.5)
    if stamp > 0:
        p.append(f'<g transform="translate(250 170) rotate(-12) scale({stamp:.3f})"><circle r="70" fill="none" stroke="{RED}" stroke-width="9"/>'
                 f'<text x="0" y="18" font-family="{J}" font-size="52" fill="{RED}" text-anchor="middle">넵쮜</text></g>')
    return f'<g transform="translate(540 820) rotate(-2) scale({s:.3f})">{"".join(p)}</g>'


def docs(t, t0):
    """떨어지는 서류 3종"""
    out = []
    for k, (lab, col, x) in enumerate((("회식 회의록", "#FFFFFF", 300), ("법카 정산서", "#FFF3B0", 560), ("참석자 명단", "#E5F0FF", 820))):
        tk = t0 + k * 0.25
        if t < tk:
            continue
        p = min(1, (t - tk) / 0.25)
        y = 200 + (1050 - 200) * (1 - (1 - p) ** 3)
        out.append(f'<g transform="translate({x} {y:.0f}) rotate({(-8, 5, -3)[k]})"><rect x="-120" y="-150" width="240" height="300" rx="12" fill="{col}" stroke="{LINE}" stroke-width="7"/>'
                   f'<text x="0" y="-90" font-family="{J}" font-size="40" fill="{RED}" text-anchor="middle">{lab}</text>'
                   + "".join(f'<rect x="-90" y="{-50 + i * 40}" width="180" height="12" rx="6" fill="#CCCCCC"/>' for i in range(4)) + '</g>')
    return "".join(out)


def frame(t):
    s, ch, ov = [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅: 밤 11시 회식 — 신난 팀장님 vs 녹초 넵쮜
        s.append(bg_bbq()); s.append(clock("23:00", x=820, y=720))
        ov.append(boss_happy(t, 820, 1120, 1.0))
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn"), ear_l=14, ear_r=-14, head_rot=-4), X, 1560, 1.0))
        ov.append(grill_table())
        ov.append(words(t, -2, "회식은 업무의 연장이라던", 540, 330, 84, ORG, -2, hl={"업무의": (RED, 1.15), "연장이라던": (RED, 1.15)}))
        ov.append(words(t, -2, "팀장님께 신입이 보낸 것", 540, 460, 86, ORG, -2, hl={"보낸": (RED, 1.2), "것": (RED, 1.2)}))
    elif t < S3:  # 2. 팀장님 한마디 → 넵쮜 번뜩
        s.append(bg_bbq()); s.append(clock("23:00", x=820, y=720))
        ov.append(boss_happy(t, 820, 1120, 1.0))
        idea = t >= S2 + 0.9
        if idea:
            pose, dy = hook_pose(t, S2 + 0.9)
            ch.append(place(sq(t, eyes="shine", mouth="o", tail="wag", extras=("phones", "noacorn", "sparkle"), **pose), X, 1560 + dy * 0.3, 1.0))
            ov.append(sub(t, S2 + 0.9, "(번뜩)", 300, 760, 96, YEL, -8, shake=6))
        else:
            ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn")), X, 1560, 1.0))
        ov.append(grill_table())
        ov.append(my_bubble(t, S2, ["회식은 업무의", "연장이야~"], cps=22, who="팀장님", fill="#FFFFFF", tag="#7A8A9A"))
    elif t < S4:  # 3. 다음 날: 당당하게 연장근무 신청 (사이다)
        s.append(bg_office())
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn"), up_r=0.8), X, Y, SC))
        ov.append(desk())
        ov.append(form(t, S3 + 0.05))
        ov.append(words(t, S3 + 0.1, "다음 날 아침", 540, 330, 92, MNT, -2))
    elif t < S5:  # 4. 팀장님 반응
        s.append(bg_office())
        ov.append(boss(t, 760, 1050, 1.15, cry=False, stare=True))
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn")), X, Y, SC))
        ov.append(desk())
        z = zoom_punch(t, S4 + 0.1, 99, 1.18); fx, fy = 760, 1000
        ov.append(sub(t, S4 + 0.2, "(정적)", 540, 330, 100, SKY, -3))
        ov.append(sub(t, S4 + 0.7, "....", 760, 760, 110, LINE, 0))
    elif t < S6:  # 5. 반전: "업무 맞지~ 그럼 회의록이랑 정산서"
        s.append(bg_office())
        ov.append(boss_happy(t, 820, 1050, 1.1))
        got = S5 + 1.2
        if t < got:
            ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn")), X, Y, SC))
        else:
            es = 1 + 0.42 * (1 - (1 - min(1, (t - got) / 0.18)) ** 3)
            ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), eye_s=es, mo=min(1, (es - 1) / 0.42)), X, Y, SC))
        ov.append(desk())
        ov.append(my_bubble(t, S5, ["그래, 업무 맞지~", "그럼 회의록이랑 정산서 써 와"], cps=26, who="팀장님", fill="#FFFFFF", tag="#7A8A9A"))
        ov.append(docs(t, got))
    else:  # 6. 새벽 2시: 회식 회의록 작성 중
        s.append(bg_office()); s.append(dark(0.55)); s.append(clock("02:00", x=820, y=640))
        type_ = 0.15 * abs(math.sin(t * 9))
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn", "tear"), ear_l=14, ear_r=-14,
                           up_l=type_, up_r=0.15 * abs(math.cos(t * 9))), X, Y, SC))
        ov.append(desk())
        ov.append(f'<g transform="translate(740 1250) rotate(3)"><rect x="-200" y="-110" width="400" height="220" rx="14" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
                  f'<text x="-170" y="-50" font-family="{J}" font-size="40" fill="{RED}">회식 회의록</text>'
                  f'<text x="-170" y="10" font-family="{J}" font-size="34" fill="{LINE}">안건: 삼겹살 6인분</text>'
                  f'<text x="-170" y="60" font-family="{J}" font-size="34" fill="{LINE}">결론: 2차 노래방</text></g>')
        ov.append(words(t, S6 + 0.1, "새벽 2시, 회의록 작성 중", 540, 330, 86, ORG, -2, hl={"2시,": (RED, 1.2)}))
        ov.append(skull(t, S6 + 0.8, 880, 980, 0.42))
        ov.append(sub(t, S6 + 1.0, "(진짜 업무의 연장)", 540, 1760, 90, RED, -3, shake=4))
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
        ts = (0.0, 2.4, 3.2, 4.4, 5.9, 8.6, 11.8)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep10_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep10_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep10_overtime.mp4"], check=True)
        print("video ok", n)
