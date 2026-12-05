"""넵쮜 EP.2 월·수·금 연차 — 12초, 1080x1920 (캐릭터만 손그림, 나머지 클린)"""
import math, os, sys, subprocess, shutil
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
import reel_hwacance as R
from reel_hwacance import char, place, sub, skull, star, ease, pop, W, H, LINE
from reel_hwacance import YEL, ORG, PNK, SKY, RED, WHT, MNT
from handdrawn import render_layer, clean, composite

FPS, DUR = 30, 12.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep2"
FONT = "Noto Sans CJK KR"
C1, C2, C3, C4 = 0.0, 2.4, 5.2, 8.0
FLIP = 10.0


def wrap(parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(parts) + "</svg>"


def bg_office():
    s = [f'<rect width="{W}" height="{H}" fill="#EEF2F5"/>',
         f'<rect x="0" y="1380" width="{W}" height="540" fill="#C9D3DB" stroke="{LINE}" stroke-width="8"/>',
         f'<rect x="80" y="420" width="300" height="200" rx="10" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>',
         f'<path d="M110 590 L180 500 L230 550 L270 520 L350 590 Z" fill="#9FC8F0"/>',
         f'<rect x="700" y="430" width="270" height="170" rx="12" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>',
         f'<text x="835" y="535" font-family="{FONT}" font-weight="900" font-size="54" fill="{LINE}" text-anchor="middle">D-3 마감</text>']
    return "".join(s)


def leave_form(t, t0):
    s = pop(t, t0)
    if s <= 0:
        return ""
    days = ["월", "화", "수", "목", "금"]
    p = [f'<rect x="-360" y="-170" width="720" height="340" rx="28" fill="#FFFFFF" stroke="{LINE}" stroke-width="10"/>',
         f'<rect x="-360" y="-170" width="720" height="80" rx="28" fill="#FFE27A" stroke="{LINE}" stroke-width="10"/>',
         f'<text x="0" y="-112" font-family="Jua" font-size="54" fill="{LINE}" text-anchor="middle">연차 신청서</text>']
    for i, d in enumerate(days):
        x = -280 + i * 140
        on = d in ("월", "수", "금")
        p.append(f'<rect x="{x-40}" y="-60" width="80" height="80" rx="14" fill="{"#FF7FA8" if on else "#FFFFFF"}" stroke="{LINE}" stroke-width="7"/>')
        p.append(f'<text x="{x}" y="-5" font-family="Jua" font-size="48" fill="{LINE}" text-anchor="middle">{d}</text>')
        if on:
            p.append(f'<path d="M{x-26} {-60-6} L{x-6} {-60+14} L{x+30} {-60-30}" fill="none" stroke="#E2453C" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
    p.append(f'<text x="-300" y="110" font-family="Jua" font-size="56" fill="{LINE}">사유 : 휴식</text>')
    return f'<g transform="translate(540 470) rotate(-3) scale({s:.3f})">{"".join(p)}</g>'


def bg_floor():
    s = [f'<rect width="{W}" height="{H}" fill="#EEF2F5"/>',
         f'<rect x="0" y="1380" width="{W}" height="540" fill="#C9D3DB" stroke="{LINE}" stroke-width="8"/>',
         # 대리 책상
         f'<rect x="60" y="1100" width="360" height="40" fill="#B58B62" stroke="{LINE}" stroke-width="7"/>',
         f'<rect x="90" y="1140" width="30" height="240" fill="#B58B62" stroke="{LINE}" stroke-width="6"/>',
         f'<rect x="360" y="1140" width="30" height="240" fill="#B58B62" stroke="{LINE}" stroke-width="6"/>',
         f'<rect x="150" y="940" width="200" height="140" rx="10" fill="#2F3346" stroke="{LINE}" stroke-width="7"/>',
         f'<rect x="230" y="1080" width="40" height="24" fill="#4A5068"/>',
         f'<rect x="110" y="1040" width="120" height="50" rx="8" fill="#FFFFFF" stroke="{LINE}" stroke-width="5"/>',
         f'<text x="170" y="1077" font-family="Jua" font-size="36" fill="{LINE}" text-anchor="middle">대리</text>',
         # 대리 실루엣 (등)
         f'<path d="M190 1300 Q190 1160 255 1150 Q320 1160 320 1300 Z" fill="#8E98A6" stroke="{LINE}" stroke-width="7"/>',
         f'<circle cx="255" cy="1110" r="52" fill="#8E98A6" stroke="{LINE}" stroke-width="7"/>',
         # 부장실 문
         f'<rect x="700" y="620" width="320" height="760" rx="12" fill="#B58B62" stroke="{LINE}" stroke-width="9"/>',
         f'<rect x="760" y="700" width="200" height="90" rx="14" fill="#FFFFFF" stroke="{LINE}" stroke-width="6"/>',
         f'<text x="860" y="762" font-family="Jua" font-size="54" fill="{LINE}" text-anchor="middle">부장실</text>',
         f'<circle cx="740" cy="1030" r="18" fill="#FFE27A" stroke="{LINE}" stroke-width="6"/>']
    return "".join(s)


def ghost(t, t0, x, y0):
    if t < t0:
        return ""
    p = ease((t - t0) / 1.2)
    y = y0 - 260 * p
    wob = math.sin(t * 8) * 8
    a = 0.95 - 0.2 * p
    return (f'<g transform="translate({x + wob:.0f} {y:.0f})" opacity="{a:.2f}">'
            f'<path d="M-55 40 Q-55 -70 0 -70 Q55 -70 55 40 L35 25 L15 45 L-5 25 L-25 45 L-45 25 Z" fill="#FFFFFF" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>'
            f'<circle cx="-18" cy="-15" r="7" fill="{LINE}"/><circle cx="18" cy="-15" r="7" fill="{LINE}"/>'
            f'<path d="M-10 10 Q0 2 10 10" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/></g>')


def bg_boss(dark=False):
    s = [f'<rect width="{W}" height="{H}" fill="#F3E9D8"/>',
         f'<rect x="0" y="1380" width="{W}" height="540" fill="#D9C7AE" stroke="{LINE}" stroke-width="8"/>',
         f'<rect x="300" y="380" width="480" height="300" rx="10" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>',
         f'<text x="540" y="560" font-family="Jua" font-size="80" fill="#C9A27A" text-anchor="middle">근면 성실</text>']
    return "".join(s)


def calendar(t, t0):
    s = pop(t, t0)
    if s <= 0:
        return ""
    p = [f'<rect x="-300" y="-230" width="600" height="460" rx="30" fill="#FFFFFF" stroke="{LINE}" stroke-width="10"/>',
         f'<rect x="-300" y="-230" width="600" height="110" rx="30" fill="#FF5A5A" stroke="{LINE}" stroke-width="10"/>',
         f'<text x="0" y="-150" font-family="Jua" font-size="64" fill="#FFFFFF" text-anchor="middle">다음 달</text>',
         f'<text x="0" y="0" font-family="Jua" font-size="66" fill="{LINE}" text-anchor="middle">남은 연차</text>',
         f'<text x="0" y="170" font-family="Jua" font-size="170" fill="#FF5A5A" text-anchor="middle">0개</text>']
    return f'<g transform="translate(540 600) rotate(2) scale({s:.3f})">{"".join(p)}</g>'


def frame(t):
    s, ch, ov = [], [], []
    bob = math.sin(t * 2 * math.pi * 1.4) * 8
    if t < C2:  # 1. 훅: 연차 신청서 + 해골
        s.append(bg_office())
        c = char(eyes="shine", mouth="omega", extras=("phones", "nonotes"))
        ch.append(place(c, 540, 1660 + bob, 1.3))
        ov.append(sub(t, 0.0, "입사 5개월 차 신입의 연차 신청서", 540, 210, 66, YEL, -2))
        ov.append(leave_form(t, 0.25))
        ov.append(skull(t, 1.3, 880, 360, 0.55))
    elif t < C3:  # 2. 오해
        s.append(bg_office())
        tilt = -12 * ease((t - C2) / 0.3)
        c = char(eyes="shine", mouth="omega", extras=("phones", "nonotes", "question"), tilt=tilt)
        ch.append(place(c, 540, 1560 + bob, 1.15))
        ov.append(sub(t, C2 + 0.05, "연차 20개 주는 거 아니에요?", 540, 300, 76, ORG, -2))
        ov.append(sub(t, C2 + 1.4, "(아님)", 540, 1720, 130, MNT, -4))
    elif t < C4:  # 3. 대리 패싱 → 영혼 이탈
        s.append(bg_floor())
        p = ease((t - C3) / 1.8)
        x = -150 + p * 760
        walk = math.sin(t * 2 * math.pi * 3)
        c = char(eyes="shine", mouth="grin", tail="wag", extras=("phones", "nonotes"))
        ch.append(place(c, x, 1500 - abs(walk) * 24, 0.72, walk * 3))
        ov.append(sub(t, C3 + 0.05, "결재는 바로 부장님께", 540, 300, 80, ORG, -2))
        ov.append(sub(t, C3 + 1.1, "대리님 패싱", 540, 1720, 104, PNK, -3))
        ov.append(ghost(t, C3 + 1.3, 255, 1060))
        ov.append(sub(t, C3 + 1.6, "(영혼 이탈)", 255, 780, 60, MNT, -8))
    else:  # 4. 승인 → 남은 연차 0개
        s.append(bg_boss())
        if t < FLIP:
            hop = abs(math.sin((t - C4) * 2 * math.pi * 1.5)) * 40
            c = char(eyes="happy", mouth="grin", tail="wag", extras=("phones", "nonotes"))
            ch.append(place(c, 540, 1600 - hop, 1.05))
            ov.append(sub(t, C4 + 0.05, "부장님 : …그래, 쉬어", 540, 300, 80, SKY, -2))
            ov.append(sub(t, C4 + 0.7, "(신남)", 200, 900, 70, MNT, -8))
            for i, (sx, sy, sr) in enumerate(((170, 1150, 40), (900, 1000, 34), (880, 1300, 26))):
                ov.append(star(sx, sy, sr * (1 + 0.25 * math.sin(t * 8 + i))))
        else:
            c = char(eyes="sad", mouth="sad", tail="droop", extras=("phones", "nonotes", "tear"))
            ch.append(place(c, 540, 1660, 1.0))
            ov.append(calendar(t, FLIP))
            ov.append(sub(t, FLIP + 0.5, "(1년 미만은 한 달에 1개)", 540, 1760, 66, YEL, -2))
    return wrap(s), wrap(ch), wrap(ov)


def render_frame(t, out, seed):
    b, c, o = frame(t)
    composite([clean(b, W, H), render_layer(c, W, H, seed), clean(o, W, H)], out)


def work(i):
    render_frame(i / FPS, f"{FR}/{i:04d}.png", (i // 3) * 11)
    return i


if __name__ == "__main__":
    mode = os.environ.get("MODE", "full")
    if mode == "stills":
        from PIL import Image
        os.makedirs(f"{O}/ep2_stills", exist_ok=True)
        ts = (0.4, 1.9, 4.2, 6.9, 8.9, 11.3)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep2_stills/s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((360, 640)))
        strip = Image.new("RGB", (360 * len(ims), 640), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 360, 0))
        strip.save(f"{O}/ep2_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            for _ in pool.imap_unordered(work, range(n), chunksize=4):
                pass
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep2_yeoncha.mp4"], check=True)
        print("video ok", n)
