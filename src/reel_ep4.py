"""EP.4 똑바로 해 — 팀장님 한마디에 넵쮜 머릿속 노래 자동 재생 (약 12.6초)
레퍼런스 모티브: 상사 말 → 노래 가사로 들림 → 입이 먼저 반응. 가사는 화면에 쓰지 않고 ♪ + 앱 음악으로 처리"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, skull
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from motion_test import lerp
from reel_ep2 import bg_office
from reel_ep3 import sq, eye_scale, J, wrap
from reel_ep3b import cam, zoom_punch, hook_pose

FPS, DUR = 30, 12.6
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep4"
S2, S3, S4, S5 = 1.8, 4.2, 7.2, 9.6
LOOP = 11.9
NOTE = "Noto Sans CJK KR"


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="330" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.4</tspan></text></g>')


def desk():
    return (f'<rect x="590" y="1180" width="300" height="200" rx="14" fill="#2F3346" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="612" y="1200" width="256" height="156" rx="8" fill="#9FC8F0"/>'
            f'<rect x="720" y="1378" width="40" height="34" fill="#4A5068" stroke="{LINE}" stroke-width="6"/>'
            f'<rect x="60" y="1405" width="960" height="60" rx="10" fill="#C9A27A" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="100" y="1465" width="880" height="455" fill="#B58B62" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="150" y="1360" width="150" height="50" rx="6" fill="#FFFFFF" stroke="{LINE}" stroke-width="6"/>')


def boss_bubble(t, t0, text, cps=14, angry=True):
    """화면 밖 팀장님 말풍선 (이름표 + 한 글자씩)"""
    s = pop(t, t0)
    if s <= 0:
        return ""
    n = min(len(text), int(max(0, t - t0 - 0.15) * cps) + 1)
    w = 120 + len(text) * 62
    sh = math.sin(t * 50) * 4 if angry and t - t0 < 0.5 else 0
    return (f'<g transform="translate({90 + sh:.1f} 560) scale({s:.3f})">'
            f'<path d="M0 60 L-60 140 L60 110 Z" fill="#FFFFFF" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="0" y="0" width="{w}" height="150" rx="50" fill="#FFFFFF" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="20" y="-34" width="150" height="56" rx="20" fill="#7A8A9A" stroke="{LINE}" stroke-width="6"/>'
            f'<text x="95" y="5" font-family="{J}" font-size="38" fill="#FFFFFF" text-anchor="middle">팀장님</text>'
            f'<text x="50" y="100" font-family="{J}" font-size="66" fill="{LINE}">{text[:n]}</text>'
            + (f'<g transform="translate({w - 20} -10)">' + "".join(
                f'<path d="{d}" fill="none" stroke="#E2453C" stroke-width="10" stroke-linecap="round"/>' for d in
                ("M-14 -30 Q-8 -6 -32 -2", "M14 -30 Q8 -6 32 -2", "M-32 22 Q-8 18 -14 42", "M32 22 Q8 18 14 42")) + '</g>' if angry else "")
            + '</g>')


def autoplay_pill(t, t0):
    """머릿속 자동재생 UI: ▶ + 진행바"""
    s = pop(t, t0)
    if s <= 0:
        return ""
    prog = min(1, (t - t0) / 3.0)
    return (f'<g transform="translate(540 330) rotate(-2) scale({s:.3f})">'
            f'<rect x="-380" y="-80" width="760" height="160" rx="40" fill="#22201C" stroke="#FFFFFF" stroke-width="6"/>'
            f'<polygon points="-320,-34 -320,34 -262,0" fill="{YEL}"/>'
            f'<text x="-225" y="-8" font-family="{J}" font-size="48" fill="#FFFFFF">넵쮜 플레이리스트</text>'
            f'<text x="-225" y="44" font-family="{J}" font-size="34" fill="{MNT}">자동 재생 중..</text>'
            f'<rect x="60" y="28" width="280" height="14" rx="7" fill="#555"/><rect x="60" y="28" width="{280 * prog:.0f}" height="14" rx="7" fill="{YEL}"/></g>')


def notes(t, t0, cx, cy, n=6):
    if t < t0:
        return ""
    out = []
    for k in range(n):
        ph = (t - t0) * 0.9 + k / n
        ph -= int(ph)
        a = k / n * 2 * math.pi
        r = 160 + ph * 260
        x, y = cx + r * math.cos(a), cy - 120 + r * math.sin(a) * 0.7 - ph * 120
        col = (YEL, PNK, SKY, MNT)[k % 4]
        out.append(f'<text x="{x:.0f}" y="{y:.0f}" font-family="{NOTE}" font-weight="900" font-size="{70 + 20 * math.sin(k)}" fill="{col}"'
                   f' stroke="#22201C" stroke-width="5" paint-order="stroke" opacity="{1 - ph:.2f}">{"♪♫"[k % 2]}</text>')
    return "".join(out)


def coworker(t, t0, x, flip=False):
    if t < t0:
        return ""
    p = 1 - (1 - min(1, (t - t0) / 0.25)) ** 3
    y = 1400 - 220 * p + math.sin((t - t0) * 30) * 6     # 웃참 들썩
    sx = -1 if flip else 1
    return (f'<g transform="translate({x} {y:.0f}) scale({sx} 1)">'
            f'<circle cx="0" cy="0" r="90" fill="#8E98A6" stroke="{LINE}" stroke-width="8"/>'
            f'<path d="M-40 -5 Q-25 -20 -10 -5 M10 -5 Q25 -20 40 -5" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M-25 30 Q0 50 25 30" fill="none" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/></g>')


def laugh_counter(t, t0, hits):
    s = pop(t, t0)
    if s <= 0:
        return ""
    n = sum(1 for h in hits if t >= h)
    bump = max([1 + 0.35 * (1 - min(1, (t - h) / 0.2)) for h in hits if t >= h] + [1])
    return (f'<g transform="translate(760 330) rotate(4) scale({s:.3f})">'
            f'<rect x="-240" y="-70" width="480" height="150" rx="34" fill="#FFFFFF" stroke="#22201C" stroke-width="9"/>'
            f'<text x="-200" y="25" font-family="{J}" font-size="54" fill="{LINE}">웃참 실패</text>'
            f'<g transform="translate(130 25) scale({bump:.3f})"><text x="0" y="0" font-family="{J}" font-size="78" fill="{RED}" text-anchor="middle">{n}명</text></g></g>')


def dance_pose(t, t0, amp=1.0):
    b = (t - t0) * 2 * math.pi * 2.2
    return dict(up_l=max(0, math.sin(b)) * amp, up_r=max(0, -math.sin(b)) * amp,
                arm_l=20 * math.sin(b * 2), arm_r=-20 * math.sin(b * 2),
                head_rot=8 * math.sin(b), ear_l=-10 * math.sin(b), ear_r=10 * math.sin(b),
                foot_l=max(0, math.sin(b)) * 22, foot_r=max(0, -math.sin(b)) * 22)


def frame(t):
    s, ch, ov = [bg_office()], [], []
    z, fx, fy = 1.0, 540, 960
    X, Y, SC = 400, 1500, 0.95
    if t < S2:  # 1. 훅: 0초부터 자막 완성 + 신나게 업무 중
        bop = math.sin(t * 2 * math.pi * 2)
        ch.append(place(sq(t, eyes="happy", mouth="omega", tail="wag", extras=("phones", "noacorn"), head_rot=5 * bop), X, Y - abs(bop) * 10, SC))
        ov.append(words(t, -2, "우리 팀 신입 드디어 돌아버림", 540, 360, 92, ORG, -2, hl={"돌아버림": (RED, 1.25)}))
        ov.append(notes(t, 0, X + 40, Y - 600, 3))
    elif t < S3:  # 2. 팀장님: 똑바로 해!  → 넵쮜 얼음 + 눈 커짐
        pose, dy = hook_pose(t, S2 + 0.9)
        ch.append(place(sq(t, eyes="shine", mouth="o" if t > S2 + 0.9 else "omega", tail="puff" if t > S2 + 0.9 else "normal",
                           extras=("phones", "noacorn"), **pose), X, Y + dy * 0.4, SC))
        ov.append(boss_bubble(t, S2, "넵쮜씨, 똑바로 해!"))
        ov.append(sub(t, S2 + 1.2, "(그 순간 넵쮜 머릿속)", 540, 1700, 72, MNT, -3))
    elif t < S4:  # 3. 머릿속 자동재생 → 입이 먼저 반응 (댄스)
        z = zoom_punch(t, S3, S3 + 1.4, 1.35); fx, fy = X, Y - 450
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn"), **dance_pose(t, S3 + 0.3)), X,
                        Y - abs(math.sin((t - S3) * 2 * math.pi * 2.2)) * 30, SC, 6 * math.sin((t - S3) * 2 * math.pi * 1.1)))
        ov.append(autoplay_pill(t, S3))
        ov.append(notes(t, S3 + 0.3, X, Y - 500, 8))
        ov.append(words(t, S3 + 1.2, "입이 먼저 반응함", 540, 1700, 88, PNK, -3, hl={"먼저": (RED, 1.25)}))
    elif t < S5:  # 4. 사무실 웃참 실패 카운터
        hits = [S4 + 0.3, S4 + 0.8, S4 + 1.3]
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn"), **dance_pose(t, S3 + 0.3, 0.8)), X, Y, SC))
        ov.append(coworker(t, hits[0], 120))
        ov.append(coworker(t, hits[1], 960, True))
        ov.append(coworker(t, hits[2], 860, True))
        ov.append(laugh_counter(t, S4 + 0.1, hits))
        ov.append(sub(t, S4 + 0.35, "푸흡", 200, 1050, 80, YEL, -10, shake=5))
        ov.append(sub(t, S4 + 0.85, "크흡..", 900, 1000, 70, YEL, 8, shake=5))
        ov.append(sub(t, S4 + 1.6, "(사무실 초토화)", 540, 1700, 80, MNT, -3))
    else:  # 5. 정신 차림 → 다시 '똑바로—' → ♪ (루프)
        if t < LOOP:
            ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn", "tear"), ear_l=12, ear_r=-12), X, Y, SC))
            ov.append(skull(t, S5 + 0.2, 880, 900, 0.5))
            ov.append(words(t, S5 + 0.3, "..제가 방금 뭘 한 거죠", 540, 1700, 80, ORG, -2))
            ov.append(boss_bubble(t, S5 + 1.1, "다시 말할게. 똑바로—", cps=16))
        else:
            pose, dy = hook_pose(t, LOOP)
            ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), **pose), X, Y + dy * 0.4, SC))
            ov.append(boss_bubble(t, S5 + 1.1, "다시 말할게. 똑바로—", cps=16))
            ov.append(notes(t, LOOP, X, Y - 500, 6))
            ov.append(sub(t, LOOP + 0.1, "(또 재생됨)", 540, 1700, 88, RED, -3, shake=4))
    ov.insert(0, desk())
    ov.append(series_tag())
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov[:1], z, fx, fy) + ov[1:])


def render_frame(t, out, seed):
    b, c, o = frame(t)
    composite([clean(b, W, H), render_layer(c, W, H, seed), clean(o, W, H)], out)


def work(i):
    render_frame(i / FPS, f"{FR}/{i:04d}.png", (i // 3) * 11)
    return i


if __name__ == "__main__":
    from PIL import Image
    if os.environ.get("MODE", "stills") == "stills":
        ts = (0.0, 2.6, 3.4, 5.2, 6.4, 8.8, 10.9, 12.3)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep4_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep4_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep4_ttokbaro.mp4"], check=True)
        print("video ok", n)
