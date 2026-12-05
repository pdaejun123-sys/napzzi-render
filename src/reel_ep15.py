"""EP.15 퇴근한다고 말해야 되는데 팀장님 통화 중일 때 (상황극 루프, 약 17초)
고정 카메라 복도 · 다가감 → 버럭 → 얼음 → 후퇴 x3 · 시계 6:00→7:31 · 땀 클로즈업 → 처음으로 루프"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam
from reel_ep7 import boss, run_pose

FPS, DUR = 30, 17.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep15"
CYC = 5.0                 # 한 사이클
CLOSE = 15.0              # 클로즈업 시작
BACK = 16.6               # 처음 화면으로 복귀 (루프 연결)
TIMES = ["6:00", "6:24", "6:58", "7:31"]
SHOUTS = ["네?! 그게 무슨!!", "아니 그러니까요!!", "하.. 다시 말씀해 보세요"]
START, NEAR = (790, 1760, 0.78), (520, 1330, 0.56)
BX, BY, BS = 250, 1060, 0.62   # 팀장님 위치


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="360" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.15</tspan></text></g>')


def bg_corridor():
    vx, vy = 600, 860
    s = [f'<rect width="{W}" height="{H}" fill="#EEF0F2"/>',
         f'<path d="M0 1920 L{vx - 120} {vy + 120} L{vx + 120} {vy + 120} L1080 1920 Z" fill="#B8B2AA" stroke="{LINE}" stroke-width="6"/>',
         f'<path d="M0 560 L{vx - 120} {vy - 60} L{vx + 120} {vy - 60} L1080 560 Z" fill="#F7F8F9" stroke="{LINE}" stroke-width="6"/>',
         f'<rect x="{vx - 120}" y="{vy - 60}" width="240" height="180" fill="#DCE3EA" stroke="{LINE}" stroke-width="6"/>']
    for i in range(4):  # 천장 조명
        k = i / 4
        y = 600 + (vy - 60 - 600) * k
        w = 260 * (1 - k * 0.8)
        s.append(f'<rect x="{vx - w / 2:.0f}" y="{y:.0f}" width="{w:.0f}" height="{18 * (1 - k * 0.7):.0f}" rx="6" fill="#FFFFFF" stroke="#C8CDD3" stroke-width="3"/>')
    for i in range(5):  # 양쪽 칸막이
        k = i / 5
        xl = 0 + (vx - 120) * k
        xr = 1080 - (1080 - vx - 120) * k
        top = 560 + (vy - 60 - 560) * k + 120 * (1 - k)
        bot = 1920 - (1920 - vy - 120) * k - 260 * (1 - k)
        s.append(f'<path d="M{xl:.0f} {top:.0f} V{bot:.0f}" stroke="#9AA3AD" stroke-width="{10 * (1 - k * 0.7):.0f}"/>')
        s.append(f'<path d="M{xr:.0f} {top:.0f} V{bot:.0f}" stroke="#9AA3AD" stroke-width="{10 * (1 - k * 0.7):.0f}"/>')
    s.append(f'<path d="M0 760 L{vx - 120} {vy - 10} M1080 760 L{vx + 120} {vy - 10}" stroke="#C4CBD2" stroke-width="5"/>')
    return "".join(s)


def wall_clock(label, bump=1.0, x=880, y=760):
    late = label != "6:00"
    return (f'<g transform="translate({x} {y}) scale({bump:.3f})"><rect x="-150" y="-70" width="300" height="140" rx="24" fill="#2B2F40" stroke="{LINE}" stroke-width="8"/>'
            f'<text x="0" y="34" font-family="{J}" font-size="92" fill="{RED if late else "#7CF0A0"}" text-anchor="middle">{label}</text>'
            f'<text x="0" y="-84" font-family="{J}" font-size="34" fill="{LINE}" text-anchor="middle">퇴근 6:00</text></g>')


def boss_on_phone(t, erupt):
    sh = math.sin(t * 50) * 8 if erupt else 0
    b = boss(t, BX + sh, BY, BS, cry=False, stare=erupt)
    hx, hy = BX + sh + 70 * BS, BY - 10 * BS
    phone = (f'<g transform="translate({hx:.0f} {hy:.0f}) rotate(15)"><rect x="-16" y="-50" width="32" height="90" rx="8" fill="#2E3047" stroke="{LINE}" stroke-width="5"/></g>'
             f'<circle cx="{hx + 4:.0f}" cy="{hy + 50:.0f}" r="{26 * BS * 1.4:.0f}" fill="#B9C2CE" stroke="{LINE}" stroke-width="6"/>')
    return b + phone


def papers(t, t0):
    if t < t0:
        return ""
    out = []
    for i in range(7):
        p = min(1, (t - t0) / 0.9)
        x = BX + 40 + (i - 3) * 50 * p + 160 * p * math.sin(i)
        y = BY - 60 - 260 * math.sin(p * math.pi * 0.7) * (0.6 + 0.4 * abs(math.cos(i))) + 520 * p * p
        out.append(f'<g transform="translate({x:.0f} {min(y, BY + 380 + i * 12):.0f}) rotate({i * 53 + p * 200 * (1 if i % 2 else -1):.0f})">'
                   f'<rect x="-34" y="-44" width="68" height="88" fill="#FFFFFF" stroke="{LINE}" stroke-width="4"/>'
                   f'<path d="M-20 -24 H20 M-20 -6 H20 M-20 12 H10" stroke="#B0B6BE" stroke-width="4"/></g>')
    return "".join(out)


def shout_bubble(t, t0, text, until):
    s = pop(t, t0) if t < until else 0
    if s <= 0:
        return ""
    w = 70 + len(text) * 50
    sh = math.sin(t * 60) * 5
    return (f'<g transform="translate({BX + 40 + sh:.0f} {BY - 230}) scale({s:.3f})">'
            f'<path d="M-30 50 L-70 120 L20 60 Z" fill="#FFFFFF" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M-40 -60 L{w - 60} -70 L{w - 40} 60 L-40 66 Z" fill="#FFFFFF" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>'
            f'<text x="-10" y="18" font-family="{J}" font-size="50" fill="{RED}">{text}</text></g>')


def lerp3(a, b, p):
    return tuple(a[i] + (b[i] - a[i]) * p for i in range(3))


def napzzi(t, u, k):
    """u = 사이클 내 시간, k = 몇 번째 사이클"""
    ext = ("phones", "noacorn")
    if u < 2.2:  # 쭈뼛쭈뼛 다가감
        p = ease(u / 2.2)
        x, y, s = lerp3(START, NEAR, p)
        pose, bob = run_pose(t, 1.6)
        pose.update(head_rot=-4, ear_l=0, ear_r=0)
        return place(sq(t, eyes="shine", mouth="pout", tail="normal", extras=ext, **pose), x, y - bob * 0.3, s)
    if u < 3.0:  # 버럭 → 얼음
        x, y, s = NEAR
        return place(sq(t, eyes="shock", mouth="o", tail="puff", extras=ext + ("tear",), mo=0.5, eye_s=1.3,
                        sx=1.06, sy=0.92, ear_l=-14, ear_r=14), x, y, s)
    if u < 4.6:  # 총총 후퇴
        p = ease((u - 3.0) / 1.6)
        x, y, s = lerp3(NEAR, START, p)
        pose, bob = run_pose(t, 3.0)
        pose.update(ear_l=14, ear_r=-14, head_rot=6)
        return place(sq(t, eyes="sad", mouth="pout", tail="droop", extras=ext, **pose), x, y - bob * 0.3, s)
    x, y, s = START  # 제자리 한숨
    return place(sq(t, eyes="closed", mouth="pout", tail="droop", extras=ext, sy=1 - 0.04 * math.sin(u * 6)), x, y, s)


def caps(t):
    return (words(t, -2, "퇴근한다고 말해야 되는데", 540, 290, 82, ORG, -2, hl={"퇴근": (RED, 1.2)}) +
            words(t, -2, "팀장님 통화 중일 때", 540, 410, 92, ORG, -2, hl={"통화": (RED, 1.2)}) +
            f'<text x="540" y="490" font-family="{J}" font-size="40" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="7" paint-order="stroke">When My Boss Won\'t Hang Up</text>')


def frame(t):
    s, ch, ov, top = [bg_corridor()], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < CLOSE:
        k, u = int(t // CYC), t % CYC
        erupt = 2.2 <= u < 3.0
        ov.append(boss_on_phone(t, erupt))
        if 2.2 <= u < 3.6:
            ov.append(papers(t, k * CYC + 2.2) if k != 2 else "")
        ov.append(shout_bubble(t, k * CYC + 2.2, SHOUTS[k], k * CYC + 3.2))
        ch.append(napzzi(t, u, k))
        bump = 1 + 0.4 * max(0, 1 - u / 0.25) if k > 0 else 1
        ov.append(wall_clock(TIMES[k], bump))
    elif t < BACK:  # 땀 클로즈업 (7:31)
        p = ease((t - CLOSE) / 0.3)
        z = 1 + 1.6 * p; fx, fy = START[0], START[1] - 330
        ov.append(boss_on_phone(t, False))
        ch.append(place(sq(t, eyes="shock", mouth="pout", tail="droop", extras=("phones", "noacorn", "tear"), eye_s=1.35,
                           head_rot=3 * math.sin(t * 40)), *START))
        top.append(wall_clock(TIMES[3], 1 + 0.4 * max(0, 1 - (t - CLOSE) / 0.25), 860, 1660))
    else:  # 루프 연결: 첫 화면과 동일
        ov.append(boss_on_phone(t, False))
        ch.append(napzzi(t, 0.0, 0))
        ov.append(wall_clock(TIMES[0]))
    ov = [o for o in ov if o]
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
        ts = (0.0, 1.5, 2.5, 3.8, 7.6, 12.6, 15.6, 16.8)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep15_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep15_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep15_call.mp4"], check=True)
        print("video ok", n)
