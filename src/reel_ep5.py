"""EP.5 넵의 정석 — 상사 메신저 답장 등급표 (약 13초)"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, skull
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from motion_test import lerp
from reel_ep2 import bg_office
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam, zoom_punch, hook_pose, tmsg

FPS, DUR = 30, 13.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep5"
S2, S3, S4, S5 = 2.0, 4.6, 7.6, 10.2
TIERS = [("네", "무난", SKY), ("넵", "공손", MNT), ("넵!", "열정", YEL), ("넵넵", "다급", ORG), ("넹", "위험", PNK), ("ㅇㅇ", "퇴사각", RED)]


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="330" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.5</tspan></text></g>')


def meter(t, t0, cx, cy, sc, pos, desc=True, shake=0.0):
    """답장 등급 게이지: 6칸 + 바늘(pos=0~5 실수)"""
    s = pop(t, t0) * sc
    if s <= 0:
        return ""
    cw, gap = 140, 8
    total = 6 * cw + 5 * gap
    x0 = -total / 2
    p = [f'<rect x="{x0 - 30}" y="-150" width="{total + 60}" height="{330 if desc else 250}" rx="40" fill="#FFFFFF" stroke="#22201C" stroke-width="9"/>',
         f'<text x="0" y="-95" font-family="{J}" font-size="50" fill="{LINE}" text-anchor="middle">상사 답장 등급표</text>']
    for i, (lab, d, col) in enumerate(TIERS):
        x = x0 + i * (cw + gap)
        hot = abs(pos - i) < 0.5
        p.append(f'<rect x="{x}" y="-50" width="{cw}" height="110" rx="20" fill="{col}" stroke="#22201C" stroke-width="{8 if hot else 5}"/>')
        p.append(f'<text x="{x + cw/2}" y="25" font-family="{J}" font-size="{60 if hot else 52}" fill="{LINE}" text-anchor="middle">{lab}</text>')
        if desc:
            p.append(f'<text x="{x + cw/2}" y="120" font-family="{J}" font-size="38" fill="{RED if i == 5 else "#6B6F80"}" text-anchor="middle">{d}</text>')
    nx = x0 + pos * (cw + gap) + cw / 2
    p.append(f'<polygon points="{nx-26:.0f},-92 {nx+26:.0f},-92 {nx:.0f},-52" fill="#22201C"/>' if not desc else
             f'<polygon points="{nx-30:.0f},{150} {nx+30:.0f},{150} {nx:.0f},{100}" fill="#22201C"/>')
    dx = math.sin(t * 55) * shake
    return f'<g transform="translate({cx + dx:.1f} {cy}) scale({s:.3f})">{"".join(p)}</g>'


def phone(t, t0, rows_svg, title="팀장님"):
    s = pop(t, t0)
    if s <= 0:
        return ""
    p = [f'<rect x="110" y="470" width="860" height="1080" rx="70" fill="#2E3047" stroke="{LINE}" stroke-width="10"/>',
         f'<rect x="140" y="560" width="800" height="960" rx="30" fill="#B9CCE0"/>',
         f'<rect x="140" y="560" width="800" height="100" fill="#A5BBD3"/>',
         f'<text x="540" y="628" font-family="{J}" font-size="44" fill="{LINE}" text-anchor="middle">{title}</text>', rows_svg]
    return f'<g transform="translate(540 1010) scale({s:.3f}) translate(-540 -1010)">{"".join(p)}</g>'


def nep_counter(t, t0, n):
    s = pop(t, t0)
    if s <= 0:
        return ""
    return (f'<g transform="translate(790 330) rotate(4) scale({s:.3f})">'
            f'<rect x="-230" y="-70" width="460" height="150" rx="34" fill="#FFFFFF" stroke="#22201C" stroke-width="9"/>'
            f'<text x="-190" y="25" font-family="{J}" font-size="54" fill="{LINE}">보낸 넵</text>'
            f'<text x="120" y="28" font-family="{J}" font-size="80" fill="{RED}" text-anchor="middle">{n}개</text></g>')


def frame(t):
    s, ch, ov = [bg_office()], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅
        ch.append(place(sq(t, eyes="shine", extras=("phones", "phone", "nonotes")), 540, 1620, 1.2))
        ov.append(words(t, -2, "상사 메신저 답장", 540, 330, 96, ORG, -2))
        ov.append(words(t, -2, "한 글자로 인생 갈림", 540, 470, 104, ORG, -2, hl={"한": (RED, 1.25), "글자로": (RED, 1.25)}))
    elif t < S3:  # 2. 등급표 소개 — 바늘이 네→ㅇㅇ까지 훑음
        pos = 5 * ease((t - S2 - 0.4) / 1.6)
        ov.append(meter(t, S2, 540, 760, 1.0, pos))
        ch.append(place(sq(t, eyes="shine", mouth="omega", tail="wag", extras=("phones", "phone", "nonotes")), 540, 1700, 0.95))
        ov.append(words(t, S2 + 0.3, "직장인 필수 교양", 540, 330, 92, MNT, -2))
    elif t < S4:  # 3. 넌씨눈 발동: ㅇㅇ 전송 → 퇴사각
        sent = S3 + 1.6
        rows = (tmsg(t, S3 + 0.15, 760, "넵쮜씨, 보고서 오늘 가능?", who="팀장님", typing=0.3, cps=22)
                + tmsg(t, S3 + 1.1, 900, "ㅇㅇ", mine=True, typing=0.25, cps=4))
        s.append(phone(t, S3, rows))
        pos = 2 if t < sent else 2 + 3 * min(1, (t - sent) / 0.15)
        ov.append(meter(t, S3, 540, 300, 0.62, pos, desc=False, shake=10 if sent <= t < sent + 0.6 else 0))
        z = zoom_punch(t, sent, sent + 0.9, 1.45); fx, fy = 780, 940
        if t < sent:
            ch.append(place(sq(t, eyes="shine", extras=("phones", "phone", "nonotes")), 900, 1880, 0.6, -8))
        else:
            pose, dy = hook_pose(t, sent)
            ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "phone", "nonotes"), **pose), 900, 1880 + dy * 0.3, 0.6, -8))
            ov.append(skull(t, sent + 0.1, 150, 1650, 0.4))
            ov.append(sub(t, sent + 0.15, "퇴사각", 520, 1690, 110, RED, -4, shake=7))
    elif t < S5:  # 4. 수습 시도: 넹~ → 넵넵넵 연타
        bursts = [S4 + 1.0 + k * 0.12 for k in range(12)]
        n = 1 + sum(1 for b in bursts if t >= b) * 4
        rows = (tmsg(t, 0, 680, "넵쮜씨, 보고서 오늘 가능?", who="팀장님", typing=0)
                + tmsg(t, 0, 800, "ㅇㅇ", mine=True, typing=0)
                + tmsg(t, S4 + 0.2, 910, "넹~", mine=True, typing=0.2, cps=10))
        for k, b in enumerate(bursts[:5]):
            rows += tmsg(t, b, 1020 + k * 100, "넵넵넵넵!!!", mine=True, typing=0, cps=60)
        s.append(phone(t, S3, rows))
        ov.append(meter(t, S3, 540, 300, 0.62, 4 if t < S4 + 1.0 else 3, desc=False))
        shake = math.sin(t * 40) * 6 if t >= S4 + 1.0 else 0
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=("phones", "phone", "nonotes", "tear"), mo=0.6), 900 + shake, 1880, 0.6, -8))
        if t >= S4 + 1.0:
            ov.insert(0, "")
            ov.append(nep_counter(t, S4 + 1.0, n))
        ov.append(sub(t, S4 + 0.35, "(더 망함)", 300, 1700, 80, PNK, -4))
        ov.append(sub(t, S4 + 1.3, "(수습 중)", 760, 1700, 80, MNT, 4, shake=4))
    else:  # 5. 반전: 팀장님 ㅇㅇ
        rows = (tmsg(t, 0, 680, "넵넵넵넵!!!", mine=True, typing=0)
                + tmsg(t, 0, 790, "넵넵넵넵!!!", mine=True, typing=0)
                + tmsg(t, S5 + 0.2, 930, "ㅇㅇ", who="팀장님", typing=0.6, cps=4))
        s.append(phone(t, S3, rows))
        got = S5 + 0.9
        z = zoom_punch(t, got, 99, 1.35); fx, fy = 400, 980
        if t < got:
            ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=("phones", "phone", "nonotes"), mo=0.6), 900, 1880, 0.6, -8))
        else:
            ch.append(place(sq(t, eyes="sad", mouth="pout", tail="droop", extras=("phones", "phone", "nonotes", "question"),
                               head_rot=-6, ear_l=12, ear_r=-12), 900, 1880, 0.6, -8))
            ov.append(words(t, got + 0.3, "..팀장님은 되는 거예요?", 540, 330, 88, ORG, -2, hl={"되는": (RED, 1.25)}))
            ov.append(sub(t, got + 1.0, "(억울)", 330, 1700, 90, SKY, -6))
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
        ts = (0.0, 3.6, 5.8, 6.5, 8.0, 9.6, 10.6, 12.5)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep5_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep5_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep5_nep.mp4"], check=True)
        print("video ok", n)
