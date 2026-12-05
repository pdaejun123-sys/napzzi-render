"""EP.13 사무실 전화 울렸을 때 아무도 안 받는 이유 (약 11초) — 바쁜 척 몽타주 → 대본 → 끊김 → 다시 울림 → 넵쮜 = 전화 담당"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, skull, bg_hallway
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep2 import bg_office
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam, zoom_punch, hook_pose
from reel_ep4 import desk
from reel_ep6 import my_bubble
from reel_ep7 import run_pose
from reel_ep8 import boss_happy
from reel_ep12 import head

FPS, DUR = 30, 11.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep13"
S2, S3, S4, S5, S6, S7 = 1.8, 2.7, 3.6, 5.6, 7.2, 8.4
NX, NY, NS = 300, 1600, 1.05
PX, PY = 760, 1380    # 책상 전화 위치


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="360" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.13</tspan></text></g>')


def desk_phone(t, ringing=True, lifted=False):
    sh = math.sin(t * 60) * 6 if ringing else 0
    out = [f'<g transform="translate({PX + sh:.1f} {PY})">',
           f'<path d="M-130 20 L130 20 L110 -70 L-110 -70 Z" fill="#3A3F55" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/>',
           f'<rect x="-60" y="-50" width="120" height="50" rx="8" fill="#9FC8F0" stroke="{LINE}" stroke-width="5"/>']
    for r in range(2):
        for c in range(3):
            out.append(f'<circle cx="{-40 + c * 40}" cy="{-90 - r * 0}" r="0"/>')
    if not lifted:
        out.append(f'<path d="M-140 -80 Q-140 -130 -90 -130 L90 -130 Q140 -130 140 -80 L110 -80 Q100 -100 70 -100 L-70 -100 Q-100 -100 -110 -80 Z" fill="#3A3F55" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/>')
    out.append('</g>')
    if ringing:
        k = (t * 3) % 1
        for side in (-1, 1):
            for i in range(3):
                a = (i - 1) * 0.5
                x1, y1 = PX + side * (170 + 20 * k), PY - 90 + i * 0
                out.append(f'<path d="M{PX + side * 160:.0f} {PY - 120 + (i - 1) * 50:.0f} L{PX + side * (215 + 25 * k):.0f} {PY - 140 + (i - 1) * 70:.0f}" stroke="{RED}" stroke-width="10" stroke-linecap="round" opacity="{1 - k * 0.5:.2f}"/>')
    return "".join(out)


def ring_text(t, t0, x=760, y=1080, label="따르릉"):
    return sub(t, t0, label, x, y, 100, RED, 6, shake=8)


def receiver_at_ear(t):
    ex, ey = NX + (760 - 540) * NS, NY + (470 - 920) * NS
    return (f'<path d="M{ex + 10:.0f} {ey + 90:.0f} C{ex + 120:.0f} {ey + 220:.0f} {PX - 160} {PY - 160} {PX - 60} {PY - 80}" fill="none" stroke="{LINE}" stroke-width="7"/>'
            f'<g transform="translate({ex:.0f} {ey:.0f}) rotate(70)"><path d="M-110 -30 Q-110 -70 -70 -70 L70 -70 Q110 -70 110 -30 L80 -30 Q70 -46 50 -46 L-50 -46 Q-70 -46 -80 -30 Z" fill="#3A3F55" stroke="{LINE}" stroke-width="8"/></g>')


def memo(t, t0):
    """클로즈업: 덜덜 떨며 대본 쓰는 메모지"""
    lines = ["(전화 대본)", "1. 안녕하세요", "2. OO팀 넵쮜입니다", "3. 무엇을 도와드릴까요", "4. 못 알아들으면: 네??"]
    total = sum(len(l) for l in lines)
    n = min(total, int(max(0, t - t0) * 26) + 1)
    sh = math.sin(t * 45) * 4
    out = [f'<g transform="translate({540 + sh:.1f} 980) rotate(-3)"><rect x="-400" y="-420" width="800" height="840" rx="16" fill="#FFF7B8" stroke="{LINE}" stroke-width="9"/>',
           *[f'<path d="M-360 {-300 + i * 120} H360" stroke="#E5D88A" stroke-width="4"/>' for i in range(6)]]
    used, last = 0, (0, -320)
    for i, l in enumerate(lines):
        k = max(0, min(len(l), n - used)); used += len(l)
        y = -330 + i * 120
        out.append(f'<text x="-350" y="{y}" font-family="{J}" font-size="{56 if i else 50}" fill="{RED if i == 4 else LINE}">{l[:k]}</text>')
        if k:
            last = (-350 + k * (56 if i else 50) * 0.95, y)
    out.append('</g>')
    px, py = 540 + sh + last[0], 980 + last[1]
    out.append(f'<g transform="translate({px:.0f} {py:.0f}) rotate(35)"><rect x="-14" y="-200" width="28" height="200" rx="6" fill="#FFD25A" stroke="{LINE}" stroke-width="6"/>'
               f'<path d="M-14 0 L0 36 L14 0 Z" fill="#E8C8A8" stroke="{LINE}" stroke-width="5"/></g>')
    # 동그라미 손 (넵쮜 손 — 캐릭터 레이어 대신 클린하게 표현하지 않도록 간단히)
    return "".join(out)


def thumbs_up(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><rect x="-45" y="-30" width="90" height="80" rx="26" fill="#B9C2CE" stroke="{LINE}" stroke-width="7"/>'
            f'<rect x="-20" y="-100" width="36" height="85" rx="18" fill="#B9C2CE" stroke="{LINE}" stroke-width="7"/></g>')


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅: 울리는 전화 + 외면하는 사무실 + 얼어붙은 넵쮜
        s.append(bg_office())
        ov.append(head(760, 980, 0.8, "flat", "#5A3C2E", "#E8C8A8"))
        ov.append(head(960, 1040, 0.75, "flat", "#2B2F40", "#D9C2A6"))
        ch.append(place(sq(t, eyes="shine", mouth="pout", tail="puff", extras=("phones", "noacorn", "tear")), NX, NY, NS))
        ov.append(desk()); ov.append(desk_phone(t))
        ov.append(ring_text(t, 0.0))
        ov.append(words(t, -2, "사무실 전화 울렸을 때", 540, 300, 92, ORG, -2, hl={"전화": (RED, 1.2)}))
        ov.append(words(t, -2, "아무도 안 받는 이유", 540, 430, 96, ORG, -2, hl={"이유": (RED, 1.25)}))
    elif t < S3:  # 2a. 대리님: 갑자기 미친 타자
        s.append(bg_office())
        blur = "".join(f'<path d="M{620 + i * 40} {1300 + 20 * math.sin(t * 40 + i)} l30 -20" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>' for i in range(6))
        ov.append(head(700, 1080, 1.1, "stare", "#5A3C2E", "#E8C8A8"))
        ov.append(desk().replace('fill="#2F3346"', 'fill="#2F3346"')); ov.append(blur)
        ov.append(sub(t, S2 + 0.05, "(갑자기 바쁨)", 540, 330, 96, MNT, -3))
        ov.append(sub(t, S2 + 0.1, "타다다닥", 700, 900, 90, YEL, 6, shake=6))
    elif t < S4:  # 2b. 주임님: 화장실로 도망 (복도)
        s.append(bg_hallway())
        p = (t - S3) / (S4 - S3)
        ov.append(head(-100 + p * 900, 1240 - abs(math.sin(t * 18)) * 30, 1.0, "stare", "#2B2F40", "#D9C2A6"))
        ov.append(sub(t, S3 + 0.05, "(갑자기 화장실)", 540, 330, 96, MNT, -3))
        ov.append(ring_text(t, S3, 300, 700))
    elif t < S5:  # 3. 남은 건 넵쮜 → 대본 쓰기 (클로즈업)
        s.append('<rect width="1080" height="1920" fill="#E9E4D8"/>')
        ov.append(memo(t, S4 + 0.1))
        ov.append(sub(t, S4 + 0.05, "결국 넵쮜 혼자 남음", 540, 330, 88, ORG, -2))
        ov.append(ring_text(t, S4, 840, 1640, "따르릉 x7"))
    elif t < S6:  # 4. 용기 내서 받음 → 뚜— 뚜—
        s.append(bg_office())
        pose, dy = hook_pose(t, S5 + 0.15) if t < S5 + 0.9 else ({}, 0)
        got = S5 + 0.8
        ch.append(place(sq(t, eyes="shine" if t < got else "sad", mouth="o" if t < got else "pout", tail="puff" if t < got else "droop",
                           extras=("phones", "noacorn"), up_r=1.0, **pose), NX, NY + dy * 0.1, NS))
        ov.append(desk()); ov.append(desk_phone(t, ringing=False, lifted=True)); ov.append(receiver_at_ear(t))
        if t < got:
            ov.append(my_bubble(t, S5 + 0.1, ["넵!! 안녕하세요!!"], cps=30))
        else:
            ov.append(sub(t, got, "뚜— 뚜—", 760, 900, 100, SKY, 4).replace("—", "-"))
            ov.append(sub(t, got + 0.2, "(끊김)", 540, 1760, 100, RED, -3))
    elif t < S7:  # 5. 바로 다시 울림 → 전원 넵쮜 쳐다봄
        s.append(bg_office())
        ov.append(head(760, 980, 0.8, "stare", "#5A3C2E", "#E8C8A8"))
        ov.append(head(960, 1040, 0.75, "stare", "#2B2F40", "#D9C2A6"))
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=("phones", "noacorn"), mo=0.5), NX, NY, NS))
        ov.append(desk()); ov.append(desk_phone(t))
        ov.append(ring_text(t, S6))
        ov.append(sub(t, S6 + 0.3, "(전원 넵쮜 쳐다봄)", 540, 330, 90, MNT, -3))
    else:  # 6. 반전(한 컷): 팀장님 흐뭇 엄지척 + 넵쮜 = 전화 담당
        s.append(bg_office())
        ov.append(boss_happy(t, 820, 1060, 1.05))
        ov.append(thumbs_up(980, 1300 + 6 * math.sin(t * 10), 1.0))
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn", "tear"), ear_l=14, ear_r=-14, up_r=1.0), NX, NY, NS))
        ov.append(desk()); ov.append(desk_phone(t, ringing=False, lifted=True)); ov.append(receiver_at_ear(t))
        ov.append(my_bubble(t, S7, ["넵쮜씨, 전화 잘 받네~", "앞으로 부탁해!"], cps=30, who="팀장님", fill="#FFFFFF", tag="#7A8A9A"))
        if t > S7 + 0.9:
            top.append(f'<g transform="translate(540 1720) rotate(-4) scale({pop(t, S7 + 0.9, 0.2):.3f})">'
                       f'<rect x="-460" y="-105" width="920" height="190" rx="40" fill="{RED}" stroke="#22201C" stroke-width="10"/>'
                       f'<text x="0" y="38" font-family="{J}" font-size="96" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="8" paint-order="stroke">그날부터 넵쮜 = 전화 담당</text></g>')
            top.append(skull(t, S7 + 1.1, 130, 1050, 0.4))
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
        ts = (0.0, 2.2, 3.1, 4.8, 5.9, 6.7, 7.8, 10.2)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep13_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep13_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep13_phone.mp4"], check=True)
        print("video ok", n)
