"""EP.6 회식비 제 몫 주세요 — 실제 화제 사연 모티브 (약 13.6초)"""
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
from reel_ep4 import boss_bubble

FPS, DUR = 30, 13.6
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep6"
S2, S3, S4, S5 = 2.0, 4.6, 7.2, 10.6
RECEIPT = [("삼겹살 6인분", 96000), ("목살 4인분", 64000), ("소주 7병", 35000), ("맥주 5병", 30000),
           ("공깃밥 4개", 4000), ("볶음밥 3개", 15000), ("계란찜 2개", 10000), ("2차 노래방", 60000), ("3차 편의점", 18000)]


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="330" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.6</tspan></text></g>')


def my_bubble(t, t0, lines, cps=18):
    """넵쮜 말풍선 (오른쪽 위, 꼬리가 아래로) — 한 글자씩"""
    s = pop(t, t0)
    if s <= 0:
        return ""
    total = sum(len(l) for l in lines)
    n = min(total, int(max(0, t - t0 - 0.12) * cps) + 1)
    w = 120 + max(len(l) for l in lines) * 64
    h = 70 + 90 * len(lines)
    x = 980 - w
    out, used = [], 0
    for i, l in enumerate(lines):
        k = max(0, min(len(l), n - used)); used += len(l)
        out.append(f'<text x="{x + 50}" y="{620 + 95 + i * 90}" font-family="{J}" font-size="68" fill="{LINE}">{l[:k]}</text>')
    return (f'<g transform="translate(540 700) scale({s:.3f}) translate(-540 -700)">'
            f'<path d="M{x + w - 260} {600 + h - 6} L{x + w - 330} {600 + h + 90} L{x + w - 190} {600 + h - 6} Z" fill="#FFF3B0" stroke="{LINE}" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="{x}" y="600" width="{w}" height="{h}" rx="50" fill="#FFF3B0" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="{x + 20}" y="566" width="130" height="56" rx="20" fill="{ORG}" stroke="{LINE}" stroke-width="6"/>'
            f'<text x="{x + 85}" y="605" font-family="{J}" font-size="38" fill="#FFFFFF" text-anchor="middle">넵쮜</text>'
            + "".join(out) + '</g>')


def calc(t, t0):
    """도토리 계산기: 400,000 ÷ 8명 = 50,000"""
    s = pop(t, t0)
    if s <= 0:
        return ""
    p = min(1, max(0, (t - t0 - 0.5) / 0.9))
    val = int(50000 * ease(p) / 1000) * 1000
    done = p >= 1
    return (f'<g transform="translate(540 760) rotate(-2) scale({s:.3f})">'
            f'<rect x="-330" y="-230" width="660" height="460" rx="40" fill="#5A4636" stroke="#22201C" stroke-width="10"/>'
            f'<rect x="-280" y="-185" width="560" height="190" rx="20" fill="#CFE8C8" stroke="#22201C" stroke-width="7"/>'
            f'<text x="250" y="-125" font-family="{J}" font-size="44" fill="#3E5A3A" text-anchor="end">어제 회식비 400,000 ÷ 8명</text>'
            f'<text x="250" y="-25" font-family="{J}" font-size="92" fill="{RED if done else "#22201C"}" text-anchor="end">{val:,}</text>'
            + "".join(f'<rect x="{-280 + c * 145}" y="{40 + r * 85}" width="125" height="70" rx="16" fill="{"#F2B57C" if (r + c) % 3 else "#FFE04D"}" stroke="#22201C" stroke-width="5"/>'
                      for r in range(2) for c in range(4))
            + f'<text x="0" y="300" font-family="{J}" font-size="52" fill="{LINE}" text-anchor="middle">도토리 계산기</text></g>')


def receipt(t, t0):
    """영수증이 위에서 아래로 쭉 늘어남 + 합계 증가"""
    if t < t0:
        return ""
    n = min(len(RECEIPT), int((t - t0) / 0.22) + 1)
    rows = RECEIPT[:n]
    total = sum(v for _, v in rows)
    h = 230 + n * 82
    out = [f'<rect x="200" y="470" width="680" height="{h}" fill="#FFFFFF" stroke="#22201C" stroke-width="8"/>',
           f'<text x="540" y="545" font-family="{J}" font-size="52" fill="{LINE}" text-anchor="middle">지난 회식 영수증</text>',
           f'<path d="M230 575 H850" stroke="#BBBBBB" stroke-width="4" stroke-dasharray="14 10"/>']
    for i, (k, v) in enumerate(rows):
        y = 640 + i * 82
        out.append(f'<text x="240" y="{y}" font-family="{J}" font-size="46" fill="{LINE}">{k}</text>'
                   f'<text x="840" y="{y}" font-family="{J}" font-size="46" fill="{LINE}" text-anchor="end">{v:,}</text>')
    yb = 470 + h - 70
    out.append(f'<path d="M230 {yb - 40} H850" stroke="#BBBBBB" stroke-width="4" stroke-dasharray="14 10"/>'
               f'<text x="240" y="{yb + 20}" font-family="{J}" font-size="52" fill="{RED}">넵쮜 몫 (1/n)</text>'
               f'<text x="840" y="{yb + 20}" font-family="{J}" font-size="56" fill="{RED}" text-anchor="end">{total // 8:,}</text>')
    zig = " ".join(f"{200 + i * 40},{470 + h + (14 if i % 2 else 0)}" for i in range(18))
    out.append(f'<polyline points="{zig}" fill="none" stroke="#22201C" stroke-width="6"/>')
    return f'<g transform="rotate(2 540 900)">{"".join(out)}</g>'


def wallet(t, t0, before, after):
    s = pop(t, t0)
    if s <= 0:
        return ""
    p = min(1, max(0, (t - t0 - 0.4) / 0.6))
    v = int(round(before + (after - before) * ease(p)))
    return (f'<g transform="translate(540 760) rotate(3) scale({s:.3f})">'
            f'<rect x="-300" y="-150" width="600" height="300" rx="40" fill="#FFFFFF" stroke="#22201C" stroke-width="10"/>'
            f'<text x="0" y="-60" font-family="{J}" font-size="54" fill="{LINE}" text-anchor="middle">넵쮜 통장 잔고</text>'
            f'<text x="0" y="90" font-family="{J}" font-size="130" fill="{RED if v == 0 else LINE}" text-anchor="middle">{v:,}원</text></g>')


def frame(t):
    s, ch, ov = [bg_office()], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅
        ch.append(place(sq(t, eyes="shine", tail="wag", extras=("phones", "noacorn", "sparkle")), 540, 1620, 1.2))
        ov.append(words(t, -2, "회식 빠진 신입이", 540, 330, 96, ORG, -2))
        ov.append(words(t, -2, "다음 날 팀장님한테 한 말", 540, 470, 92, ORG, -2, hl={"한": (RED, 1.2), "말": (RED, 1.2)}))
    elif t < S3:  # 2. 당당 요구
        ch.append(place(sq(t, eyes="shine", mouth="grin", tail="wag", extras=("phones", "noacorn"), up_r=1.0, arm_r=-10), 540, 1680, 1.1))
        ov.append(my_bubble(t, S2, ["팀장님! 어제 회식비", "제 몫 주세요!"]))
        ov.append(sub(t, S2 + 1.6, "(당당)", 200, 1300, 90, MNT, -8))
        ov.append(words(t, S2 + 0.1, "실화임", 540, 330, 96, RED, -3))
    elif t < S3 + 2.6:  # 3. 도토리 계산기
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn")), 540, 1760, 0.9))
        ov.append(calc(t, S3))
        if t > S3 + 1.4:
            ov.append(words(t, S3 + 1.4, "넵쮜 몫 50,000원", 540, 330, 92, YEL, -2, hl={"50,000원": (RED, 1.25)}))
            ov += [star(150, 1250, 40), star(930, 1180, 34)]
    elif t < S5:  # 4. 팀장님 역공 → 영수증 쭉
        if t < S4 + 0.9:
            ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn")), 540, 1760, 0.9))
            ov.append(boss_bubble(t, S4, "그래? 그럼 지난번 것도 1/n 하자", cps=22, angry=False))
        else:
            pose, dy = hook_pose(t, S4 + 0.9)
            ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), **pose), 860, 1820 + dy * 0.3, 0.72, -6))
            ov.append(receipt(t, S4 + 0.9))
            ov.append(sub(t, S4 + 2.4, "(끝이 안 남)", 250, 1760, 80, MNT, -6, shake=4))
    else:  # 5. 잔고 0원 → 망연자실
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn", "tear"), ear_l=12, ear_r=-12), 540, 1760, 0.9))
        ov.append(wallet(t, S5, 37000, 0))
        ov.append(skull(t, S5 + 1.1, 880, 1130, 0.45))
        ov.append(words(t, S5 + 1.2, "..없던 일로 해주세요", 540, 330, 92, ORG, -2, hl={"없던": (RED, 1.2)}))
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
        ts = (0.0, 3.8, 6.4, 7.8, 9.0, 10.2, 12.8)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep6_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep6_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep6_hoesik.mp4"], check=True)
        print("video ok", n)
