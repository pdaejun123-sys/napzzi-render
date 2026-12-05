"""새벽 기획용 공용 부품 (EP.18~)
- 편 번호는 환경변수 EP로 바꿀 수 있음 (고른 편이 다음 번호를 받도록)
- series_tag, counter_box(숫자 장치), banner(빨간 반전 배너), sweat(땀방울), run(stills/full 실행)"""
import os, shutil, subprocess
from multiprocessing import Pool
from reel_hwacance import W, H, LINE, RED
from captions import pop
from handdrawn import render_layer, clean, composite
from reel_ep3 import J

EPN = int(os.environ.get("EP", "0") or 0)


def series_tag(n):
    w = 330 if n < 10 else 360
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="{w}" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.{n}</tspan></text></g>')


def counter_box(label, value, x, y, bump=1.0, rot=-4, w=520, vcol=RED, lsize=50, vsize=78):
    """숫자 장치: 흰 박스 안에 라벨 + 빨간 숫자 (bump>1이면 튀는 중)"""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({bump:.3f})"><rect x="{-w / 2}" y="-68" width="{w}" height="136" rx="36" fill="#FFFFFF" stroke="#22201C" stroke-width="9"/>'
            f'<text x="{-w / 2 + 34}" y="20" font-family="{J}" font-size="{lsize}" fill="{LINE}">{label}</text>'
            f'<text x="{w / 2 - 30}" y="26" font-family="{J}" font-size="{vsize}" fill="{vcol}" text-anchor="end">{value}</text></g>')


def bump_at(t, hits, amp=0.35, dur=0.15):
    last = max([h for h in hits if t >= h] + [-9])
    return 1 + amp * max(0.0, 1 - (t - last) / dur)


def banner(t, t0, text, y=1730, size=92, w=920):
    s = pop(t, t0, 0.2)
    if s <= 0:
        return ""
    return (f'<g transform="translate(540 {y}) rotate(-4) scale({s:.3f})">'
            f'<rect x="{-w / 2}" y="-105" width="{w}" height="190" rx="44" fill="{RED}" stroke="#22201C" stroke-width="10"/>'
            f'<text x="0" y="{size * 0.43:.0f}" font-family="{J}" font-size="{size}" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="9" paint-order="stroke">{text}</text></g>')


def sweat(t, x, y, s=1.0, n=3):
    out = []
    for k in range(n):
        ph = (t * 1.8 + k / n) % 1
        dx = (k - (n - 1) / 2) * 60
        out.append(f'<path d="M{x + dx:.0f} {y + ph * 70:.0f} q14 26 0 40 q-14 -14 0 -40 Z" transform="scale(1)" fill="#9FD3F0" stroke="#4A90B8" stroke-width="5" opacity="{1 - ph:.2f}"/>')
    return f'<g transform="translate({x} {y}) scale({s:.3f}) translate({-x} {-y})">' + "".join(out) + "</g>"


def think(t, t0, lines, x, y, size=54, w=None):
    """생각 풍선 (구름 + 꼬리 동그라미)"""
    s = pop(t, t0)
    if s <= 0:
        return ""
    w = w or 80 + max(len(l) for l in lines) * size * 0.95
    h = 60 + len(lines) * size * 1.25
    txt = "".join(f'<text x="0" y="{-h / 2 + 50 + size * 0.8 + i * size * 1.25:.0f}" font-family="{J}" font-size="{size}" fill="{LINE}" text-anchor="middle">{l}</text>' for i, l in enumerate(lines))
    return (f'<g transform="translate({x} {y}) scale({s:.3f})">'
            f'<circle cx="{-w / 2 + 40}" cy="{h / 2 + 40}" r="20" fill="#FFFFFF" stroke="{LINE}" stroke-width="6"/>'
            f'<circle cx="{-w / 2 + 10}" cy="{h / 2 + 80}" r="12" fill="#FFFFFF" stroke="{LINE}" stroke-width="5"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="{min(h, w) / 2 - 4:.0f}" fill="#FFFFFF" stroke="{LINE}" stroke-width="7" stroke-dasharray="2 0"/>'
            f'{txt}</g>')


def run(frame, n, name, ts, dur, fps=30):
    """MODE=stills → epN_stills.png (콘티 띠) / MODE=full → napzzi_epN_<name>.mp4"""
    from PIL import Image
    O = os.path.dirname(os.path.abspath(__file__))

    def render_frame(t, out, seed):
        b, c, o = frame(t)
        composite([clean(b, W, H), render_layer(c, W, H, seed), clean(o, W, H)], out)

    if os.environ.get("MODE", "stills") == "stills":
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep{n}_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep{n}_stills.png")
        print("stills ok", f"{O}/ep{n}_stills.png")
        return
    fr = f"{O}/frames_ep{n}"
    shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
    total = int(dur * fps)
    global _RF
    _RF = (render_frame, fr, fps)
    if os.name == "nt":  # 윈도우는 새 프로세스가 _RF를 못 물려받음(spawn 방식) → 한 장씩 차례로
        for i in range(total):
            _work(i)
    else:
        with Pool(2) as pool:
            list(pool.imap_unordered(_work, range(total), chunksize=4))
    out = f"{O}/napzzi_ep{n}_{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", f"{fr}/%04d.png",
                    "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart", out], check=True)
    print("video ok", out, total)


_RF = None


def _work(i):
    rf, fr, fps = _RF
    rf(i / fps, f"{fr}/{i:04d}.png", (i // 3) * 11)
    return i
