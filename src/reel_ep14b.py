"""EP.14 근무 중 몰래 쇼핑하다가 (약 11초) — 뚜벅 → 광속 알트탭 → 열일하는 척 → 팀장님 '그거..' → 오늘까지 세일이야 / 팀장님 장바구니에도 있음"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep2 import bg_office
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam, zoom_punch, hook_pose
from reel_ep4 import boss_bubble
from reel_ep6 import my_bubble
from reel_ep7 import boss
from reel_ep8 import boss_happy

FPS, DUR = 30, 11.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep14b"
S2, S3, S4, S5 = 2.0, 3.2, 5.0, 7.4
NX, NY, NS = 290, 1620, 1.0
MX, MY, MW, MH = 500, 880, 520, 380     # 모니터 화면 영역


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="360" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.14</tspan></text></g>')


def padding(x, y, s=1.0):
    """패딩 점퍼 (원본 일러스트)"""
    return (f'<g transform="translate({x} {y}) scale({s:.3f})">'
            f'<path d="M-70 -80 Q0 -100 70 -80 L110 60 L70 70 L60 -10 L60 90 L-60 90 L-60 -10 L-70 70 L-110 60 Z" fill="#FF8A5B" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M-60 0 H60 M-60 40 H60 M0 -90 V90" stroke="{LINE}" stroke-width="4"/>'
            f'<path d="M-30 -92 Q0 -70 30 -92" fill="none" stroke="{LINE}" stroke-width="5"/></g>')


def shop_screen(x=MX, y=MY, w=MW, h=MH):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FFFFFF"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="50" fill="#FFD6E0"/>'
            f'<text x="{x + 20}" y="{y + 36}" font-family="{J}" font-size="30" fill="{LINE}">장바구니 (3)</text>'
            + padding(x + 130, y + 190, 0.95) +
            f'<text x="{x + 260}" y="{y + 130}" font-family="{J}" font-size="34" fill="{LINE}">겨울 패딩</text>'
            f'<text x="{x + 260}" y="{y + 190}" font-family="{J}" font-size="50" fill="{RED}">70% SALE</text>'
            f'<rect x="{x + 260}" y="{y + 240}" width="230" height="70" rx="20" fill="{RED}" stroke="{LINE}" stroke-width="5"/>'
            f'<text x="{x + 375}" y="{y + 287}" font-family="{J}" font-size="34" fill="#FFFFFF" text-anchor="middle">결제하기</text>')


def excel_screen(x=MX, y=MY, w=MW, h=MH):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FFFFFF" stroke="{LINE}" stroke-width="4"/>',
           f'<rect x="{x}" y="{y}" width="{w}" height="50" fill="#3E8E5E"/>',
           f'<text x="{x + 20}" y="{y + 36}" font-family="{J}" font-size="30" fill="#FFFFFF">업무보고_최종.xlsx</text>']
    for r in range(1, 7):
        out.append(f'<path d="M{x} {y + 50 + r * 50} H{x + w}" stroke="#C9D3CC" stroke-width="3"/>')
    for c in range(1, 5):
        out.append(f'<path d="M{x + c * w / 5:.0f} {y + 50} V{y + h}" stroke="#C9D3CC" stroke-width="3"/>')
    return "".join(out)


def monitor(inner):
    return (f'<rect x="{MX - 24}" y="{MY - 24}" width="{MW + 48}" height="{MH + 48}" rx="18" fill="#2F3346" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="{MX + MW / 2 - 25:.0f}" y="{MY + MH + 24}" width="50" height="{1515 - MY - MH - 24}" fill="#4A5068" stroke="{LINE}" stroke-width="6"/>'
            + inner)


def desk_front():
    return (f'<rect x="40" y="1515" width="1000" height="60" rx="10" fill="#C9A27A" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="80" y="1575" width="920" height="345" fill="#B58B62" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="560" y="1460" width="380" height="60" rx="10" fill="#E6E9F0" stroke="{LINE}" stroke-width="6"/>')


def keys(t, t0):
    """클로즈업: Alt + Tab 연타"""
    out = ['<rect width="1080" height="1920" fill="#D9DEE8"/>',
           f'<rect x="60" y="760" width="960" height="620" rx="40" fill="#3A3F55" stroke="{LINE}" stroke-width="10"/>']
    for r in range(3):
        for c in range(6):
            out.append(f'<rect x="{100 + c * 150}" y="{800 + r * 190}" width="130" height="160" rx="18" fill="#5A607A" stroke="{LINE}" stroke-width="6"/>')
    hit = int((t - t0) * 12) % 2 == 0
    for (x, label) in ((150, "Alt"), (560, "Tab")):
        d = 18 if hit else 0
        out.append(f'<rect x="{x}" y="{990 + d}" width="{360}" height="230" rx="30" fill="#FFFFFF" stroke="{LINE}" stroke-width="10"/>'
                   f'<text x="{x + 180}" y="{1135 + d}" font-family="{J}" font-size="110" fill="{LINE}" text-anchor="middle">{label}</text>')
    out.append(f'<text x="540" y="1140" font-family="{J}" font-size="90" fill="#FFFFFF" text-anchor="middle">+</text>')
    for i in range(5):
        y = 900 + i * 90
        k = ((t * 4 + i * 0.3) % 1)
        out.append(f'<path d="M{20 + k * 40:.0f} {y} h70 M{990 - k * 40:.0f} {y} h70" stroke="{LINE}" stroke-width="8" stroke-linecap="round"/>')
    return "".join(out)


def peek_screen(t, t0):
    """엑셀 창 뒤로 쇼핑창이 반쯤 보이는 화면 + 빨간 동그라미"""
    out = shop_screen() + excel_screen(MX, MY, MW - 150, MH)
    if t > t0:
        p = min(1, (t - t0) / 0.35)
        out += (f'<ellipse cx="{MX + MW - 70}" cy="{MY + MH - 110}" rx="110" ry="120" fill="none" stroke="{RED}" stroke-width="12" '
                f'stroke-dasharray="{760 * p:.0f} 760"/>')
    return out


def phone_cart(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) rotate(8) scale({s:.3f})"><rect x="-110" y="-190" width="220" height="380" rx="30" fill="#2E3047" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="-92" y="-160" width="184" height="320" rx="12" fill="#FFFFFF"/>'
            f'<rect x="-92" y="-160" width="184" height="44" fill="#FFD6E0"/>'
            f'<text x="0" y="-128" font-family="{J}" font-size="24" fill="{LINE}" text-anchor="middle">장바구니</text>'
            + padding(0, -10, 0.7) +
            f'<text x="0" y="120" font-family="{J}" font-size="34" fill="{RED}" text-anchor="middle">70% SALE</text></g>')


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅: 신나게 쇼핑 중 + 뚜벅뚜벅
        s.append(bg_office()); s.append(monitor(shop_screen()))
        heard = 1.0
        if t < heard:
            ch.append(place(sq(t, eyes="happy", mouth="omega", tail="wag", extras=("phones", "noacorn", "sparkle"), up_r=0.6), NX, NY, NS))
        else:
            pose, dy = hook_pose(t, heard)
            pose = {k: v for k, v in pose.items() if k not in ("up_r", "up_l")}
            ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=("phones", "noacorn"), **pose), NX, NY + dy * 0.3, NS))
        ov.append(desk_front())
        ov.append(sub(t, 0.0, "뚜벅", 170, 760, 80, MNT, -8))
        ov.append(sub(t, 0.6, "뚜벅", 300, 880, 90, MNT, 6))
        ov.append(words(t, -2, "근무 중 몰래 쇼핑하다가", 540, 300, 88, ORG, -2, hl={"쇼핑": (RED, 1.2)}))
        ov.append(words(t, -2, "뒤에 인기척 느껴지면?", 540, 430, 96, ORG, -2, hl={"인기척": (RED, 1.25)}))
    elif t < S3:  # 2. 광속 알트탭 (클로즈업)
        s.append(keys(t, S2))
        top.append(sub(t, S2 + 0.05, "(광속 알트탭)", 540, 520, 100, YEL, -3, shake=7))
    elif t < S4:  # 3. 갑자기 열일 + 뒤에 팀장님 등장
        s.append(bg_office())
        if t > S3 + 0.6:
            rise = ease((t - S3 - 0.6) / 0.4)
            s.append(boss(t, 170, 1020 + 200 * (1 - rise), 0.85, cry=False, stare=True))
        s.append(monitor(excel_screen()))
        typing = abs(math.sin(t * 30))
        ch.append(place(sq(t, eyes="angry", mouth="pout", tail="normal", extras=("phones", "noacorn", "tear"), up_r=0.4 + 0.3 * typing, up_l=0.4 + 0.3 * (1 - typing)), NX + 40, NY, NS))
        ov.append(desk_front())
        ov.append(sub(t, S3 + 0.05, "(갑자기 열일)", 540, 330, 96, MNT, -3))
        ov.append(sub(t, S3 + 0.1, "타닥타닥", 760, 1400, 70, YEL, 4, shake=4))
    elif t < S5:  # 4. 팀장님 "넵쮜씨, 그거.." → 쇼핑창 반쯤 보임
        s.append(bg_office())
        s.append(boss(t, 170, 1020, 0.85, cry=False, stare=True))
        s.append(monitor(peek_screen(t, S4 + 1.0)))
        z = zoom_punch(t, S4 + 0.9, S5 - 0.1, 1.3); fx, fy = 800, 1100
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=("phones", "noacorn", "tear"), mo=0.5, eye_s=1.3), NX + 40, NY, NS))
        ov.append(desk_front())
        top.append(boss_bubble(t, S4 + 0.1, "넵쮜씨, 그거..", angry=False))
        top.append(sub(t, S4 + 1.2, "(창 다 안 닫힘)", 540, 1780, 88, RED, -3, shake=4))
    else:  # 5. 반전 한 컷: 오늘까지 세일이야 + 팀장님 장바구니에도 있음
        s.append(bg_office())
        s.append(boss_happy(t, 760, 1040, 1.0))
        s.append(phone_cart(930, 1250, 0.9))
        ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn", "question"), mo=0.5, eye_s=1.25), NX, NY, NS))
        ov.append(desk_front())
        top.append(my_bubble(t, S5, ["그거 오늘까지 세일이야~"], cps=30, who="팀장님", fill="#FFFFFF", tag="#7A8A9A"))
        if t > S5 + 1.0:
            top.append(f'<g transform="translate(540 1720) rotate(-4) scale({pop(t, S5 + 1.0, 0.2):.3f})">'
                       f'<rect x="-500" y="-100" width="1000" height="180" rx="44" fill="{RED}" stroke="#22201C" stroke-width="10"/>'
                       f'<text x="0" y="36" font-family="{J}" font-size="80" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="9" paint-order="stroke">팀장님 장바구니에도 있음</text></g>')
    ov = [o for o in ov if o]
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
        ts = (0.0, 1.5, 2.5, 3.5, 4.5, 6.6, 8.0, 9.8)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep14b_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep14b_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep14_shopping.mp4"], check=True)
        print("video ok", n)
