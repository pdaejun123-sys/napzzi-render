"""EP.12 AI로 에이스 된 신입, 비밀 프롬프트의 정체 (약 10.6초) — 실제 화제 사연(2026.8) 가볍게 비틀기"""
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
from reel_ep7 import boss
from reel_ep8 import boss_happy
from reel_ep12 import head, series_tag

FPS, DUR = 30, 10.6
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep12ai"
S2, S3, S4, S5, S6 = 1.8, 3.4, 5.0, 6.6, 7.8
NX, NY, NS = 300, 1600, 1.05
PROMPT = ["제발 팀장님 마음에", "들게 해주세요", "부탁드립니다 부탁드립니다"]
BOSS_PROMPT = ["제발 사장님 마음에", "들게 해주세요", "부탁드립니다 부탁드립니다"]


def crowd(t, mood="stare"):
    """넵쮜 뒤로 몰려든 팀원들"""
    return (head(760, 1000, 0.85, mood, "#5A3C2E", "#E8C8A8") + head(960, 1060, 0.8, mood, "#2B2F40", "#D9C2A6"))


def monitor(t, lines, typed_from=None, cps=20, big=False, title="AI 채팅"):
    """채팅형 AI 화면. big=True면 화면 중앙에 크게"""
    if big:
        x, y, w, h = 90, 520, 900, 760
    else:
        x, y, w, h = 560, 1130, 420, 300
    fs = 64 if big else 30
    total = sum(len(l) for l in lines)
    n = total if typed_from is None else min(total, int(max(0, t - typed_from) * cps) + 1)
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{30 if big else 16}" fill="#2F3346" stroke="{LINE}" stroke-width="{10 if big else 7}"/>',
           f'<rect x="{x + 20}" y="{y + 20}" width="{w - 40}" height="{h - 40}" rx="{16 if big else 8}" fill="#F4F6FB"/>',
           f'<rect x="{x + 20}" y="{y + 20}" width="{w - 40}" height="{90 if big else 44}" rx="{16 if big else 8}" fill="#7FA3C0"/>',
           f'<text x="{x + w / 2}" y="{y + (82 if big else 52)}" font-family="{J}" font-size="{46 if big else 24}" fill="#FFFFFF" text-anchor="middle">{title}</text>']
    if big:
        bx, by = x + 60, y + 170
        out.append(f'<rect x="{bx - 20}" y="{by - 20}" width="{w - 80}" height="{len(lines) * 95 + 50}" rx="30" fill="#FFF3B0" stroke="{LINE}" stroke-width="7"/>')
        used = 0
        for i, l in enumerate(lines):
            k = max(0, min(len(l), n - used)); used += len(l)
            out.append(f'<text x="{bx + 10}" y="{by + 60 + i * 95}" font-family="{J}" font-size="{fs}" fill="{LINE}">{l[:k]}</text>')
        out.append(f'<rect x="{x + 60}" y="{y + h - 130}" width="{w - 120}" height="70" rx="35" fill="#FFFFFF" stroke="#A9AFB8" stroke-width="5"/>'
                   f'<text x="{x + 100}" y="{y + h - 82}" font-family="{J}" font-size="36" fill="#A9AFB8">메시지 입력..</text>')
    else:
        for i in range(3):
            out.append(f'<rect x="{x + 50}" y="{y + 100 + i * 50}" width="{w - 100 - i * 60}" height="22" rx="11" fill="#C9D3E0"/>')
    return "".join(out)


def slides(t, t0):
    """완성된 슬라이드가 착착 쌓임"""
    out = []
    for k in range(3):
        tk = t0 + k * 0.25
        if t < tk:
            continue
        s = pop(t, tk, 0.2)
        out.append(f'<g transform="translate({640 + k * 40} {760 + k * 60}) rotate({(-6, 3, -2)[k]}) scale({s:.3f})">'
                   f'<rect x="-200" y="-130" width="400" height="260" rx="14" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
                   f'<rect x="-170" y="-100" width="200" height="30" rx="10" fill="{(ORG, SKY, PNK)[k]}"/>'
                   f'<path d="M-160 80 L-90 10 L-30 50 L40 -30 L160 60" fill="none" stroke="{(RED, "#4A90E2", MNT)[k]}" stroke-width="10" stroke-linejoin="round"/></g>')
    return "".join(out)


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅: 팀원들이 넵쮜 화면을 노려봄, 넵쮜는 화면 가림
        s.append(bg_office())
        ov.append(crowd(t, "stare"))
        ch.append(place(sq(t, eyes="shine", mouth="pout", tail="puff", extras=("phones", "noacorn", "tear"), up_r=0.9, up_l=0.9), NX, NY, NS))
        ov.append(desk()); ov.append(monitor(t, PROMPT))
        ov.append(words(t, -2, "AI로 에이스 된 신입", 540, 300, 92, ORG, -2, hl={"AI로": (SKY, 1.2), "에이스": (RED, 1.15)}))
        ov.append(words(t, -2, "비밀 프롬프트의 정체", 540, 430, 96, ORG, -2, hl={"정체": (RED, 1.25)}))
    elif t < S3:  # 2. 회상: 1분 만에 자료 완성 → 칭찬
        s.append(bg_office())
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn", "sunglasses"),
                           up_r=0.3 * abs(math.sin(t * 20)), up_l=0.3 * abs(math.cos(t * 20))), NX, NY, NS))
        ov.append(desk()); ov.append(monitor(t, PROMPT))
        ov.append(slides(t, S2 + 0.1))
        ov.append(sub(t, S2 + 0.2, "(1시간 걸릴 걸 1분 컷)", 540, 330, 80, MNT, -2))
        ov.append(sub(t, S2 + 0.9, "사내 에이스 등극", 540, 1760, 96, YEL, -3, shake=3))
    elif t < S4:  # 3. 팀장님: 프롬프트 공유 좀~ → 넵쮜 화면 가림
        s.append(bg_office())
        ov.append(boss_happy(t, 860, 1100, 1.0))
        ch.append(place(sq(t, eyes="shine", mouth="pout", tail="puff", extras=("phones", "noacorn", "tear"), up_r=0.9, up_l=0.9), NX, NY, NS))
        ov.append(desk()); ov.append(monitor(t, PROMPT))
        ov.append(my_bubble(t, S3, ["넵쮜씨, 그 프롬프트", "팀에 공유 좀 해줘~"], cps=26, who="팀장님", fill="#FFFFFF", tag="#7A8A9A"))
        ov.append(sub(t, S3 + 0.8, "(절대 안 됨)", 540, 1760, 96, RED, -3, shake=5))
    elif t < S6:  # 4. 마지못해 공개 → 화면 크게: 프롬프트 정체 → 정적
        s.append(bg_office())
        ov.append(desk())
        ov.append(monitor(t, PROMPT, typed_from=S4 + 0.2, cps=28, big=True))
        if t > S5:
            ov.append(crowd(t, "stare").replace('translate(760 1000)', 'translate(250 1500)').replace('translate(960 1060)', 'translate(830 1520)'))
            ov.append(sub(t, S5 + 0.05, "(정적)", 540, 330, 110, SKY, -3))
        else:
            ov.append(sub(t, S4 + 0.05, "공개합니다..", 540, 330, 96, ORG, -3))
    else:  # 5. 반전(한 컷): 같은 시각 팀장님 자리 — 똑같이 침 (대상만 사장님)
        s.append(bg_office())
        ov.append(f'<g transform="translate(560 1150) scale(1.1) translate(-560 -1150)">' + boss(t, 560, 1180, 1.0, cry=False, stare=True) + '</g>')
        ov.append(monitor(t, BOSS_PROMPT, typed_from=S6 + 0.05, cps=40, big=True, title="AI 채팅 (팀장님 PC)").replace(
            'x="90" y="520"', 'x="90" y="470"'))
        ov.append(sub(t, S6, "같은 시각, 팀장님 자리", 540, 330, 84, MNT, -2))
        if t > S6 + 0.9:
            top.append(f'<g transform="translate(540 1560) rotate(-4) scale({pop(t, S6 + 0.9, 0.2):.3f})">'
                       f'<rect x="-430" y="-110" width="860" height="200" rx="40" fill="{RED}" stroke="#22201C" stroke-width="10"/>'
                       f'<text x="0" y="40" font-family="{J}" font-size="104" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="8" paint-order="stroke">팀장님도 똑같이 침</text></g>')
            top.append(sub(t, S6 + 1.3, "(대상만 사장님)", 540, 1770, 80, YEL, -3))
    ov = [o for o in ov if o]
    ov.append(series_tag().replace("EP.12", "EP.12"))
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
        ts = (0.0, 2.8, 4.2, 6.2, 7.2, 8.5, 10.2)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep12ai_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep12ai_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep12_ai.mp4"], check=True)
        print("video ok", n)
