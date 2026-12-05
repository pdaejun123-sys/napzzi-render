"""EP.16 퇴근하고 싶은 마음이라는 게 숨긴다고 숨겨지는 것도 아니고 (약 11초)
5:50 가방 메고 타자 치는 척(모니터 꺼짐) → 시계 확인 N회 → 발은 이미 문 쪽 → 5:59 카운트다운 → 6:00 벌떡 → 팀장님도 동시에 벌떡 / 팀장님도 못 숨김"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep2 import bg_office
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam, zoom_punch
from reel_ep7 import boss, clock
from reel_ep8 import boss_happy
from reel_ep14b import monitor, desk_front, MX, MY, MW, MH

FPS, DUR = 30, 11.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep16"
S2, S3, S4, S5, S6 = 2.4, 3.8, 5.0, 6.6, 8.0
NX, NY, NS = 300, 1570, 0.85
CHECKS = [2.45, 2.75, 3.0, 3.2, 3.38, 3.52, 3.64]


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="360" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.16</tspan></text></g>')


def caps(t):
    return (words(t, -2, "퇴근하고 싶은 마음이라는 게", 540, 290, 74, ORG, -2, hl={"퇴근": (RED, 1.2)}) +
            words(t, -2, "숨긴다고 숨겨지는 것도 아니고", 540, 400, 70, ORG, -2, hl={"숨긴다고": (YEL, 1.1)}))


def off_screen():
    return (f'<rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#15171F"/>'
            f'<path d="M{MX + 40} {MY + 40} L{MX + 150} {MY + 40} L{MX + 60} {MY + 200} Z" fill="#FFFFFF" opacity="0.07"/>'
            f'<circle cx="{MX + MW - 30}" cy="{MY + MH + 12}" r="6" fill="#555B70"/>')


def backpack(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><path d="M-70 -140 Q-70 -200 0 -200 Q70 -200 70 -140" fill="none" stroke="{LINE}" stroke-width="12"/>'
            f'<rect x="-110" y="-150" width="220" height="300" rx="50" fill="#4A90E2" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="-70" y="10" width="140" height="100" rx="24" fill="#3A78C8" stroke="{LINE}" stroke-width="6"/></g>')


def tag(t, t0, text, x, y, ax, ay, rot=-4):
    """화살표 달린 라벨"""
    s = pop(t, t0)
    if s <= 0:
        return ""
    w = 60 + len(text) * 50
    return (f'<path d="M{x} {y + 44} Q{(x + ax) / 2} {(y + ay) / 2 + 60} {ax} {ay}" fill="none" stroke="{RED}" stroke-width="9" stroke-linecap="round"/>'
            f'<circle cx="{ax}" cy="{ay}" r="13" fill="{RED}"/>'
            f'<g transform="translate({x} {y}) rotate({rot}) scale({s:.3f})"><rect x="{-w / 2}" y="-48" width="{w}" height="96" rx="30" fill="#FFFFFF" stroke="#22201C" stroke-width="8"/>'
            f'<text x="0" y="18" font-family="{J}" font-size="52" fill="{LINE}" text-anchor="middle">{text}</text></g>')


def counter(t):
    n = sum(1 for c in CHECKS if t >= c)
    last = max([c for c in CHECKS if t >= c] + [-9])
    b = 1 + 0.4 * max(0, 1 - (t - last) / 0.15)
    return (f'<g transform="translate(330 1010) rotate(-4) scale({b:.3f})"><rect x="-250" y="-70" width="500" height="140" rx="36" fill="#FFFFFF" stroke="#22201C" stroke-width="9"/>'
            f'<text x="-215" y="24" font-family="{J}" font-size="58" fill="{LINE}">시계 확인</text>'
            f'<text x="205" y="28" font-family="{J}" font-size="84" fill="{RED}" text-anchor="end">{n * 4 - 1 if n else 0}회</text></g>')


def feet_scene(t):
    """책상 밑: 발은 이미 문 쪽"""
    wig = 8 * math.sin(t * 16)
    out = [f'<rect width="{W}" height="{H}" fill="#E3E7EC"/>',
           f'<rect x="0" y="1500" width="{W}" height="420" fill="#B8B2AA" stroke="{LINE}" stroke-width="6"/>',
           f'<rect x="0" y="560" width="{W}" height="90" fill="#C9A27A" stroke="{LINE}" stroke-width="8"/>',     # 책상 밑면
           f'<rect x="60" y="650" width="50" height="850" fill="#B58B62" stroke="{LINE}" stroke-width="8"/>',
           f'<rect x="780" y="900" width="240" height="600" fill="#8FB6D9" stroke="{LINE}" stroke-width="9"/>',   # 문
           f'<circle cx="815" cy="1210" r="16" fill="#F7D046" stroke="{LINE}" stroke-width="5"/>',
           f'<rect x="800" y="780" width="200" height="90" rx="14" fill="#2FA866" stroke="{LINE}" stroke-width="7"/>',
           f'<text x="900" y="844" font-family="{J}" font-size="56" fill="#FFFFFF" text-anchor="middle">EXIT</text>']
    out.append(f'<ellipse cx="330" cy="1130" rx="230" ry="190" fill="#F2A65A" stroke="{LINE}" stroke-width="8"/><rect x="80" y="1230" width="470" height="60" rx="20" fill="#5A607A" stroke="{LINE}" stroke-width="8"/>')
    for i, (x, y) in enumerate(((330, 1450), (480, 1475))):
        out.append(f'<g transform="translate({x} {y}) rotate({-28 + wig * (1 if i else -1):.1f})">'
                   f'<rect x="-46" y="-190" width="92" height="200" rx="40" fill="#F2A65A" stroke="{LINE}" stroke-width="8"/>'
                   f'<ellipse cx="60" cy="10" rx="120" ry="52" fill="#FBD9A5" stroke="{LINE}" stroke-width="8"/></g>')
    for k in range(3):
        ph = (t * 2 + k / 3) % 1
        out.append(f'<path d="M{560 + ph * 150:.0f} {1300 + k * 60} h60 l-22 -18 m22 18 l-22 18" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round" opacity="{1 - ph:.2f}"/>')
    return "".join(out)


def car_key(x, y):
    return (f'<g transform="translate({x} {y}) rotate(20)"><circle cx="0" cy="0" r="26" fill="none" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="-22" y="26" width="44" height="70" rx="12" fill="#2E3047" stroke="{LINE}" stroke-width="6"/>'
            f'<circle cx="0" cy="52" r="7" fill="{RED}"/></g>')


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    typing = abs(math.sin(t * 30))
    if t < S2:  # 1. 5:50 가방 멘 채 타자 치는 척, 모니터는 꺼짐
        s += [bg_office(), clock("5:50", 880, 720, s=0.75), monitor(off_screen())]
        ch.append(place(sq(t, eyes="shine", mouth="pout", tail="normal", extras=("phones", "noacorn"),
                           up_r=0.4 + 0.3 * typing, up_l=0.4 + 0.3 * (1 - typing)), NX, NY, NS))
        ov.append(desk_front()); ov.append(backpack(540, 1390, 0.7))
        ov.append(sub(t, -2, "타닥타닥", 830, 1400, 64, YEL, 4, shake=4))
        top.append(tag(t, 0.25, "가방 이미 쌌음", 330, 900, 530, 1270))
        top.append(tag(t, 1.2, "모니터 꺼져 있음", 720, 620, MX + 220, MY + 100, 4))
    elif t < S3:  # 2. 시계 확인 폭주
        n = sum(1 for c in CHECKS if t >= c)
        look = n % 2 == 1
        s += [bg_office(), clock(f"5:5{min(8, 1 + n)}", 880, 720, s=0.75 * (1.15 if look else 1)), monitor(off_screen())]
        ch.append(place(sq(t, eyes="shine", mouth="pout", tail="normal", extras=("phones", "noacorn"),
                           head_rot=14 if look else 0, head_dx=20 if look else 0), NX, NY, NS))
        ov.append(desk_front()); ov.append(backpack(540, 1390, 0.7))
        top.append(counter(t))
    elif t < S4:  # 3. 발은 이미 문 쪽
        s.append(feet_scene(t))
        top.append(sub(t, S3 + 0.05, "(발은 이미 문 쪽)", 420, 800, 84, MNT, -4))
    elif t < S5:  # 4. 5:59 카운트다운
        sec = min(59, 56 + int((t - S4) / 0.4))
        s += [bg_office(), monitor(off_screen())]
        ch.append(place(sq(t, eyes="angry", mouth="pout", tail="puff", extras=("phones", "noacorn"),
                           sx=1.06, sy=0.9 - 0.02 * math.sin(t * 30)), NX, NY, NS))
        ov.append(desk_front()); ov.append(backpack(540, 1390, 0.7))
        b = 1 + 0.25 * max(0, 1 - ((t - S4) % 0.4) / 0.15)
        top.append(clock(f"5:59:{sec}", 620, 760, s=1.5 * b))
        top.append(sub(t, S4 + 0.1, "(준비)", 300, 1050, 90, MNT, -6, shake=3))
    elif t < S6:  # 5. 6:00 벌떡
        p = ease((t - S5) / 0.25)
        s += [bg_office(), clock("6:00", 880, 720, col="#7CF0A0", s=0.75 * (1 + 0.5 * max(0, 1 - (t - S5) / 0.25))), monitor(off_screen())]
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn", "speed"), up_r=1.0, up_l=1.0, sy=1.05), NX, NY - 260 * p, NS))
        ov.append(desk_front()); ov.append(backpack(520 - 60 * p, 1420 - 230 * p, 0.5))
        top.append(sub(t, S5, "수고하셨습니다!!", 600, 880, 96, YEL, -4, shake=6))
    else:  # 6. 반전 한 컷: 팀장님도 동시에 벌떡
        s += [bg_office(), clock("6:00", 880, 720, col="#7CF0A0", s=0.75)]
        s.append(boss_happy(t, 820, 1100, 0.95))
        s.append(car_key(985, 1180))
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=("phones", "noacorn"), mo=0.5, eye_s=1.3), NX, NY - 260, NS))
        ov.append(desk_front()); ov.append(backpack(460, 1190, 0.5))
        top.append(sub(t, S6 + 0.1, "(동시에 일어남)", 540, 620, 84, MNT, -3))
        if t > S6 + 0.5:
            top.append(f'<g transform="translate(540 1730) rotate(-4) scale({pop(t, S6 + 0.5, 0.2):.3f})">'
                       f'<rect x="-450" y="-105" width="900" height="190" rx="44" fill="{RED}" stroke="#22201C" stroke-width="10"/>'
                       f'<text x="0" y="40" font-family="{J}" font-size="100" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="9" paint-order="stroke">팀장님도 못 숨김</text></g>')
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
        ts = (0.0, 1.8, 3.3, 4.4, 5.9, 6.9, 8.3, 10.0)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep16_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep16_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep16_leave.mp4"], check=True)
        print("video ok", n)
