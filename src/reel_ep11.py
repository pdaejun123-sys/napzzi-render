"""EP.11 엘리베이터에 팀장님이랑 단둘이 탔을 때 신입의 선택 (약 13초)"""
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

FPS, DUR = 30, 13.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep11"
S2, S3, S4, S5, S6 = 1.8, 3.2, 5.6, 8.4, 10.6
NX, NY, NS = 330, 1620, 0.95       # 넵쮜
BX, BY, BS = 790, 1150, 1.0        # 팀장님


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="360" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.11</tspan></text></g>')


def floor_at(t):
    if t < S2 + 0.6:
        return 1
    if t < S4:
        return 2
    if t < S6:
        return min(6, 3 + int((t - S4) / 1.1))
    return 7


def bg_elev(t, door_open=0.0):
    f = floor_at(t)
    s = [f'<rect width="{W}" height="{H}" fill="#C9CED6"/>',
         # 벽 패널
         *[f'<rect x="{x}" y="420" width="250" height="1000" fill="#D8DCE2" stroke="#A9AFB8" stroke-width="5"/>' for x in (30, 290, 550, 810)],
         f'<rect x="0" y="1420" width="{W}" height="500" fill="#8C8F96" stroke="{LINE}" stroke-width="8"/>',
         f'<rect x="0" y="380" width="{W}" height="40" fill="#B4B9C1" stroke="{LINE}" stroke-width="6"/>',
         # 층수 표시
         f'<rect x="420" y="400" width="240" height="140" rx="20" fill="#22252F" stroke="{LINE}" stroke-width="8"/>',
         f'<polygon points="455,470 480,435 505,470" fill="#FF8F3A"/>',
         f'<text x="600" y="505" font-family="{J}" font-size="100" fill="#FF8F3A" text-anchor="middle">{f}</text>',
         # 버튼 패널
         f'<rect x="960" y="760" width="90" height="320" rx="14" fill="#B8BDC6" stroke="{LINE}" stroke-width="6"/>']
    for i in range(6):
        on = (i == 0)
        s.append(f'<circle cx="1005" cy="{800 + i * 48}" r="16" fill="{"#FFB347" if on else "#E8EAEE"}" stroke="{LINE}" stroke-width="4"/>')
    return "".join(s)


def doors(p):
    """p=1 닫힘, 0 열림 (화면 앞쪽 전체를 덮는 문)"""
    if p <= 0:
        return ""
    w = 540 * p
    return (f'<rect x="0" y="380" width="{w:.0f}" height="1100" fill="#AEB4BD" stroke="{LINE}" stroke-width="9"/>'
            f'<rect x="{W - w:.0f}" y="380" width="{w:.0f}" height="1100" fill="#AEB4BD" stroke="{LINE}" stroke-width="9"/>')


def hand(t):
    """닫히는 문 틈으로 들어오는 팀장님 손"""
    return (f'<g transform="translate(540 1000) rotate(-90)"><rect x="-40" y="-60" width="80" height="150" rx="30" fill="#B9C2CE" stroke="{LINE}" stroke-width="8"/>'
            + "".join(f'<rect x="{-40 + k * 20}" y="-110" width="18" height="60" rx="9" fill="#B9C2CE" stroke="{LINE}" stroke-width="6"/>' for k in range(4))
            + f'<rect x="-48" y="80" width="96" height="60" fill="#7E8898" stroke="{LINE}" stroke-width="7"/></g>')


def think(t, t0):
    s = pop(t, t0)
    if s <= 0:
        return ""
    opts = ["① 날씨 얘기", "② 폰 보는 척", "③ 헤드폰 끼고 못 들은 척"]
    cloud = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FFF" stroke="{LINE}" stroke-width="8"/>'
                    for cx, cy, r in ((-260, -20, 120), (-120, -110, 130), (60, -120, 130), (230, -60, 125), (280, 80, 110),
                                      (120, 140, 125), (-90, 140, 125), (-250, 90, 110)))
    cloud += '<ellipse cx="10" cy="15" rx="330" ry="175" fill="#FFF"/>'
    tail = (f'<circle cx="-300" cy="260" r="30" fill="#FFF" stroke="{LINE}" stroke-width="6"/>'
            f'<circle cx="-340" cy="330" r="18" fill="#FFF" stroke="{LINE}" stroke-width="5"/>')
    body = []
    for i, o in enumerate(opts):
        ti = t0 + 0.35 + i * 0.45
        if t < ti:
            continue
        sc = pop(t, ti, 0.2)
        pick = (i == 2 and t >= t0 + 1.8)
        body.append(f'<g transform="translate(-280 {-70 + i * 85}) scale({sc:.3f})"><text x="0" y="0" font-family="{J}" font-size="{60 if pick else 54}" fill="{RED if pick else LINE}">{o}</text></g>')
        if pick:
            body.append(f'<ellipse cx="60" cy="{-88 + i * 85}" rx="370" ry="56" fill="none" stroke="{RED}" stroke-width="8" transform="rotate(-2 60 {-88 + i * 85})"/>')
    return f'<g transform="translate(560 860) scale({s:.3f})">{tail}{cloud}{"".join(body)}</g>'


def silence_gauge(t, t0):
    s = pop(t, t0)
    if s <= 0:
        return ""
    p = min(1, (t - t0) / 2.6)
    col = MNT if p < 0.5 else (ORG if p < 0.85 else RED)
    return (f'<g transform="translate(540 660) scale({s:.3f})">'
            f'<rect x="-330" y="-58" width="660" height="116" rx="30" fill="#FFFFFF" stroke="#22201C" stroke-width="8"/>'
            f'<text x="-300" y="18" font-family="{J}" font-size="46" fill="{LINE}">어색함</text>'
            f'<rect x="-120" y="-18" width="400" height="36" rx="18" fill="#E5E5E5" stroke="#22201C" stroke-width="5"/>'
            f'<rect x="-120" y="-18" width="{400 * p:.0f}" height="36" rx="18" fill="{col}"/></g>')


def cord(t, swing=True):
    """헤드폰에서 늘어진 선 + 빠진 플러그 (넵쮜 기준 좌표 → 화면)"""
    sw = 18 * math.sin(t * 5) if swing else 0
    x0, y0 = NX - 210, NY - 600
    x1, y1 = NX - 230 + sw, NY - 250
    return (f'<path d="M{x0} {y0} C{x0 - 40} {y0 + 140} {x1 + 40} {y1 - 140} {x1:.0f} {y1}" fill="none" stroke="{LINE}" stroke-width="9" stroke-linecap="round"/>'
            f'<g transform="translate({x1:.0f} {y1}) rotate({sw * 0.8:.1f})"><rect x="-14" y="0" width="28" height="56" rx="8" fill="#9EC5EA" stroke="{LINE}" stroke-width="6"/>'
            f'<rect x="-6" y="56" width="12" height="34" rx="4" fill="#D8D8D8" stroke="{LINE}" stroke-width="5"/></g>')


def frame(t):
    s, ch, ov = [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅: 닫히는 문 사이로 팀장님 손
        s.append(bg_elev(t))
        ch.append(place(sq(t, eyes="happy", mouth="omega", tail="wag", extras=("phones", "noacorn")), NX, NY, NS))
        p = ease(min(1, t / 0.9)) * 0.62
        ov.append(doors(p))
        if t > 0.5:
            ov.append(hand(t))
            ov.append(sub(t, 0.6, "잠깐만~", 760, 900, 96, SKY, 6, shake=4))
        ov.append(words(t, -2, "엘리베이터에 팀장님이랑 단둘이", 540, 250, 76, ORG, -2, hl={"단둘이": (RED, 1.25)}))
        ov.append(words(t, -2, "탔을 때 신입의 선택", 540, 360, 84, ORG, -2, hl={"선택": (RED, 1.2)}))
    elif t < S3:  # 2. 팀장님 탑승 → 단둘이
        s.append(bg_elev(t))
        ov.append(boss_happy(t, BX, BY, BS))
        pose, dy = hook_pose(t, S2 + 0.3)
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), **pose), NX, NY + dy * 0.2, NS))
        ov.append(doors(max(0, 0.62 - ease((t - S2) / 0.25) * 0.62) if t < S2 + 0.25 else 0))
        ov.append(sub(t, S2 + 0.5, "(단둘이)", 540, 1760, 100, RED, -3))
    elif t < S4:  # 3. 머릿속 선택지
        s.append(bg_elev(t))
        ov.append(boss(t, BX, BY, BS, cry=False, stare=False))
        ch.append(place(sq(t, eyes="shine", mouth="pout", tail="puff", extras=("phones", "noacorn", "tear")), NX, NY, NS))
        ov.append(think(t, S3))
    elif t < S5:  # 4. 헤드폰 끼고 못 들은 척 — 층이 안 올라감
        s.append(bg_elev(t))
        ov.append(boss(t, BX, BY, BS, cry=False, stare=False))
        bob = math.sin((t - S4) * 2 * math.pi * 1.6)
        ch.append(place(sq(t, eyes="closed", mouth="omega", tail="wag", extras=("phones", "noacorn"), head_rot=7 * bob,
                           up_l=0.5, up_r=0.5), NX, NY, NS))
        ov.append(silence_gauge(t, S4))
        ov.append(sub(t, S4 + 0.2, "(노래 듣는 척)", 300, 1050, 76, MNT, -6))
        if t > S4 + 1.4:
            ov.append(sub(t, S4 + 1.4, "(왜 이렇게 안 올라가)", 540, 1760, 80, PNK, -3, shake=3))
    elif t < S6:  # 5. 팀장님: 그거 노래 안 나오지?
        s.append(bg_elev(t))
        ov.append(boss_happy(t, BX, BY, BS))
        got = S5 + 1.2
        if t < got:
            bob = math.sin((t - S4) * 2 * math.pi * 1.6)
            ch.append(place(sq(t, eyes="closed", mouth="omega", tail="wag", extras=("phones", "noacorn"), head_rot=7 * bob, up_l=0.5, up_r=0.5), NX, NY, NS))
        else:
            es = 1 + 0.45 * (1 - (1 - min(1, (t - got) / 0.18)) ** 3)
            ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), eye_s=es, mo=min(1, (es - 1) / 0.45)), NX, NY, NS))
        ov.append(cord(t))
        ov.append(my_bubble(t, S5, ["넵쮜씨, 그거", "노래 안 나오지?"], cps=24, who="팀장님", fill="#FFFFFF", tag="#7A8A9A"))
        if t > got:
            z = zoom_punch(t, got, 99, 1.18); fx, fy = NX - 100, NY - 420
            ov.append(sub(t, got + 0.1, "(선 빠져 있었음)", 540, 1760, 90, RED, -3, shake=5))
    else:  # 6. 엔딩: 아직 7층
        s.append(bg_elev(t))
        ov.append(boss(t, BX, BY, BS, cry=False, stare=False))
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn", "tear"), ear_l=14, ear_r=-14), NX, NY, NS))
        ov.append(cord(t, swing=False))
        z = 1 + 0.25 * ease((t - S6) / 0.6); fx, fy = 540, 470
        ov.append(words(t, S6 + 0.5, "내릴 층: 15층", 540, 1700, 100, RED, -3, hl={"15층": (RED, 1.25)}))
        ov.append(skull(t, S6 + 0.9, 880, 900, 0.42))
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
        ts = (0.0, 1.2, 2.5, 5.2, 7.2, 9.0, 10.2, 12.4)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep11_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep11_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep11_elevator.mp4"], check=True)
        print("video ok", n)
