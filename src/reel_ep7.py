"""EP.7 칼퇴 — 팀장님 우는데 칼퇴한 신입 (실제 화제 사연 모티브, 약 13.6초)"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, skull, star, bg_hallway
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep2 import bg_office
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam, zoom_punch, hook_pose
from reel_ep4 import desk
from reel_ep6 import my_bubble

FPS, DUR = 30, 13.6
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep7"
S2, S3, S4, S5, S6 = 1.8, 3.4, 5.8, 8.4, 11.0


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="330" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.7</tspan></text></g>')


def clock(txt, x=800, y=640, col="#FF8F8F", s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><rect x="-150" y="-70" width="300" height="140" rx="26" fill="#2F3346" stroke="{LINE}" stroke-width="8"/>'
            f'<text x="0" y="38" font-family="{J}" font-size="96" fill="{col}" text-anchor="middle">{txt}</text></g>')


def boss(t, x, y, s=1.0, cry=True, stare=False):
    """팀장님 (회색 실루엣, 클린) — 울먹 눈물 / 노려보기"""
    tear = ""
    if cry:
        for k, dx in enumerate((-38, 38)):
            ph = (t * 1.6 + k * 0.5) % 1
            tear += f'<path d="M{dx} {-10 + ph * 90:.0f} q10 18 0 28 q-10 -10 0 -28 Z" fill="#9FD3F0" stroke="#4A90B8" stroke-width="4" opacity="{1 - ph:.2f}"/>'
    eyes = ('<circle cx="-38" cy="-30" r="14" fill="#22201C"/><circle cx="38" cy="-30" r="14" fill="#22201C"/>'
            '<circle cx="-33" cy="-35" r="5" fill="#FFF"/><circle cx="43" cy="-35" r="5" fill="#FFF"/>') if stare else \
           ('<path d="M-55 -30 Q-38 -18 -22 -30 M22 -30 Q38 -18 55 -30" fill="none" stroke="#22201C" stroke-width="8" stroke-linecap="round"/>')
    mouth = '<path d="M-26 30 Q0 18 26 30" fill="none" stroke="#22201C" stroke-width="8" stroke-linecap="round"/>'
    brow = '<path d="M-60 -62 L-20 -52 M60 -62 L20 -52" stroke="#22201C" stroke-width="8" stroke-linecap="round"/>' if stare else \
           '<path d="M-60 -52 L-20 -62 M60 -52 L20 -62" stroke="#22201C" stroke-width="8" stroke-linecap="round"/>'
    sob = math.sin(t * 14) * 4 if cry else 0
    return (f'<g transform="translate({x} {y + sob:.1f}) scale({s:.3f})">'
            f'<path d="M-150 330 Q-150 120 0 110 Q150 120 150 330 Z" fill="#7E8898" stroke="{LINE}" stroke-width="9"/>'
            f'<path d="M-30 120 L0 210 L30 120" fill="#FFFFFF" stroke="{LINE}" stroke-width="6"/><path d="M-12 130 L0 220 L12 130 Z" fill="#C85050"/>'
            f'<circle cx="0" cy="0" r="120" fill="#B9C2CE" stroke="{LINE}" stroke-width="9"/>'
            f'<path d="M-115 -40 Q-100 -135 0 -125 Q100 -135 115 -40 Q60 -95 0 -90 Q-60 -95 -115 -40 Z" fill="#4A4F5E"/>'
            f'{brow}{eyes}{mouth}{tear}'
            f'<rect x="-60" y="-150" width="120" height="44" rx="18" fill="#7A8A9A" stroke="{LINE}" stroke-width="6"/>'
            f'<text x="0" y="-118" font-family="{J}" font-size="32" fill="#FFF" text-anchor="middle">팀장님</text></g>')


def bg_subway(t):
    s = [f'<rect width="{W}" height="{H}" fill="#DCE6EE"/>',
         f'<rect x="0" y="1380" width="{W}" height="540" fill="#8E9AA8" stroke="{LINE}" stroke-width="8"/>']
    off = (t * 900) % 420
    for i in range(-1, 4):
        x = 60 + i * 420 - off
        s.append(f'<rect x="{x:.0f}" y="520" width="330" height="360" rx="30" fill="#2B3350" stroke="{LINE}" stroke-width="9"/>')
        s.append(f'<rect x="{x + 30:.0f}" y="760" width="{140 + 60 * math.sin(i):.0f}" height="20" rx="10" fill="#FFE04D" opacity="0.6"/>')
    s.append(f'<rect x="0" y="440" width="{W}" height="26" fill="#B0BAC6" stroke="{LINE}" stroke-width="6"/>')
    for x in (180, 540, 900):
        s.append(f'<path d="M{x} 466 V560" stroke="{LINE}" stroke-width="6"/><circle cx="{x}" cy="590" r="30" fill="none" stroke="{LINE}" stroke-width="8"/>')
    s.append(f'<rect x="0" y="1240" width="{W}" height="140" fill="#3F7FBF" stroke="{LINE}" stroke-width="8"/>')
    return "".join(s)


def door(open_p):
    w = 300 * (1 - open_p)
    return (f'<rect x="40" y="560" width="320" height="820" fill="#3A3F55" stroke="{LINE}" stroke-width="9"/>'
            f'<rect x="50" y="570" width="{w:.0f}" height="800" fill="#B58B62" stroke="{LINE}" stroke-width="7"/>')


def dark(a):
    return f'<rect width="{W}" height="{H}" fill="#101428" opacity="{a:.2f}"/>'


def run_pose(t, speed=3.2):
    b = t * 2 * math.pi * speed
    return dict(foot_l=max(0, math.sin(b)) * 34, foot_r=max(0, -math.sin(b)) * 34,
                up_l=max(0, -math.sin(b)) * 0.45, up_r=max(0, math.sin(b)) * 0.45,
                ear_l=-14, ear_r=14, head_rot=-6), abs(math.sin(b)) * 40


def frame(t):
    s, ch, ov = [], [], []
    z, fx, fy = 1.0, 540, 960
    X, Y, SC = 400, 1600, 1.15
    if t < S2:  # 1. 훅: 팀장님 울먹 + 넵쮜 리듬 + 17:59
        s.append(bg_office()); s.append(clock("17:59"))
        ov.append(boss(t, 850, 1150, 0.9))
        bop = math.sin(t * 2 * math.pi * 2)
        ch.append(place(sq(t, eyes="happy", tail="wag", extras=("phones", "noacorn"), head_rot=5 * bop), X, Y - abs(bop) * 10, SC))
        ov.append(desk())
        ov.append(words(t, -2, "팀장님 우는데", 540, 330, 100, ORG, -2))
        ov.append(words(t, -2, "신입이 한 행동", 540, 470, 100, ORG, -2, hl={"한": (RED, 1.2), "행동": (RED, 1.2)}))
    elif t < S3:  # 2. 18:00 땡 → 눈 반짝
        s.append(bg_office())
        flip = t >= S2 + 0.4
        s.append(clock("18:00" if flip else "17:59", s=1 + (0.25 * (1 - pop(t, S2 + 0.4)) if flip else 0)))
        ov.append(boss(t, 850, 1150, 0.9))
        ov.append(my_bubble(t, S2 + 0.1, ["흑.. 거래처가.."], cps=20, who="팀장님", fill="#FFFFFF", tag="#7A8A9A") if t < S2 + 0.9 else "")
        if flip:
            pose, dy = hook_pose(t, S2 + 0.4)
            ch.append(place(sq(t, eyes="shine", mouth="o", tail="wag", extras=("phones", "noacorn", "sparkle"), **pose), X, Y + dy * 0.3, SC))
            ov.append(sub(t, S2 + 0.4, "땡!", 800, 470, 130, YEL, 8, shake=8))
            ov.append(sub(t, S2 + 0.6, "(헤드폰이라 못 들음)", 540, 1760, 74, MNT, -3))
        else:
            ch.append(place(sq(t, eyes="happy", tail="wag", extras=("phones", "noacorn")), X, Y, SC))
        ov.append(desk())
    elif t < S4:  # 3. 전력 질주 퇴근
        s.append(bg_hallway())
        pose, bob = run_pose(t)
        x = -200 + (t - S3) / (S4 - S3) * 1500
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn", "speed"), **pose), x, 1480 - bob, 0.85, 8))
        ov.append(words(t, S3 + 0.1, "칼퇴 성공", 540, 330, 110, YEL, -3, hl={"칼퇴": (RED, 1.2)}))
        ov.append(sub(t, S3 + 0.8, "(뒤도 안 돌아봄)", 540, 1760, 80, MNT, -3))
    elif t < S5:  # 4. 지하철 → 사원증 없음
        s.append(bg_subway(t))
        lost = S4 + 1.0
        if t < lost:
            ch.append(place(sq(t, eyes="happy", tail="wag", extras=("phones", "noacorn")), 540, 1700, 1.05))
            ov.append(sub(t, S4 + 0.1, "(행복한 퇴근길)", 540, 330, 88, MNT, -2))
        else:
            pose, dy = hook_pose(t, lost)
            z = zoom_punch(t, lost, 99, 1.3); fx, fy = 540, 1150
            ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn", "question"), **pose), 540, 1700 + dy * 0.3, 1.05))
            ov.append(words(t, lost + 0.1, "..사원증?", 540, 330, 110, RED, -3))
            ov.append(sub(t, lost + 0.5, "(책상에 두고 옴)", 540, 1760, 80, PNK, -3, shake=4))
    elif t < S6:  # 5. 회사 복귀 → 문 열자마자 눈 마주침
        s.append(bg_office()); s.append(clock("18:47", col="#FFE04D"))
        op = min(1, (t - S5) / 0.4)
        s.append(door(op))
        meet = S5 + 0.7
        ov.append(boss(t, 760, 1100, 1.1, cry=t < meet + 0.3, stare=t >= meet))
        if t >= meet:
            z = zoom_punch(t, meet, 99, 1.18); fx, fy = 560, 1100
            ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=("phones", "noacorn"), mo=0.5), 200, 1560, 0.8))
            ov.append(sub(t, meet, "눈 마주침", 540, 360, 120, RED, -3, shake=8))
            ov.append(skull(t, meet + 0.4, 180, 900, 0.45))
        else:
            ch.append(place(sq(t, eyes="shine", extras=("phones", "noacorn")), 200, 1560, 0.8))
    else:  # 6. 밤 11시까지 같이 야근
        s.append(bg_office()); s.append(dark(0.55)); s.append(clock("23:00", col="#FF8F8F"))
        ov.append(boss(t, 850, 1150, 0.9, cry=False))
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn", "tear"), ear_l=12, ear_r=-12,
                           up_l=0.15 * abs(math.sin(t * 9)), up_r=0.15 * abs(math.cos(t * 9))), X, Y, SC))
        ov.append(desk())
        ov.append(words(t, S6 + 0.1, "결국 밤 11시까지", 540, 330, 100, ORG, -2, hl={"11시까지": (RED, 1.2)}))
        ov.append(sub(t, S6 + 0.8, "(사원증 가지러 왔을 뿐인데)", 540, 1760, 70, MNT, -3))
    ov = [o for o in ov if o]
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
        ts = (0.0, 2.6, 4.5, 6.3, 7.4, 9.5, 12.6)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep7_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep7_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep7_kaltoe.mp4"], check=True)
        print("video ok", n)
