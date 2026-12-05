"""모션 리깅 + 자막 v2 테스트 (3초) — EP.3 '팀장님 퇴근 후 카톡' 맛보기
MODE=stills → 콘티 스틸, MODE=gif → 미리보기 GIF (영상 렌더 X)"""
import math, os, sys, shutil
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import inner, place, ease, W, H, LINE, skull
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from squirrel3 import squirrel
from captions import sub, words
from handdrawn import render_layer, clean, composite

FPS, DUR = 30, 3.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_mt"


def wrap(p):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(p) + "</svg>"


def bg_night():
    return (f'<rect width="{W}" height="{H}" fill="#3A3F66"/>'
            f'<rect x="620" y="560" width="330" height="380" rx="18" fill="#1F2240" stroke="{LINE}" stroke-width="9"/>'
            f'<path d="M785 560 V940 M620 750 H950" stroke="{LINE}" stroke-width="8"/>'
            f'<circle cx="880" cy="640" r="42" fill="#FFF3B0"/><circle cx="898" cy="628" r="38" fill="#1F2240"/>'
            f'<rect x="0" y="1520" width="{W}" height="400" fill="#2B2F50" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="60" y="1380" width="560" height="150" rx="40" fill="#E9B8C8" stroke="{LINE}" stroke-width="9"/>'
            f'<rect x="80" y="1330" width="180" height="90" rx="36" fill="#FFFFFF" stroke="{LINE}" stroke-width="8"/>')


def lerp(a, b, p):
    return a + (b - a) * p


def frame(t):
    s, ch, ov = [bg_night()], [], []
    pose = dict(tail=6 * math.sin(t * 2 * math.pi * 1.1))
    breath = math.sin(t * 2 * math.pi * 0.9)
    pose.update(sy=1 + 0.025 * breath, sx=1 - 0.015 * breath)
    y, eyes, mouth, tail, extra = 1560, "shine", "omega", "normal", ()
    if t < 1.0:  # 1) 편하게 폰 보는 중 + 귀 쫑긋
        if 0.55 < t < 0.75:
            pose["ear_r"] = -22 * math.sin((t - 0.55) / 0.2 * math.pi)
        if 0.35 < t < 0.42:
            eyes = "closed"
        ov.append(words(t, 0.1, "밤 11시 팀장님 카톡", 540, 330, 88, ORG, -2, hl={"11시": (RED, 1.3)}))
    elif t < 1.75:  # 2) 띠링! 예비동작 → 점프 → 착지
        ov.append(words(t, 0.1, "밤 11시 팀장님 카톡", 540, 330, 88, ORG, -2, hl={"11시": (RED, 1.3)}))
        ov.append(sub(t, 1.0, "띠링!!", 820, 1060, 104, YEL, 8, shake=9))
        tail, extra = "puff", ("question",) if t > 1.5 else ()
        if t < 1.12:  # 움찔 (스쿼시)
            p = ease((t - 1.0) / 0.12); pose.update(sy=lerp(1, .84, p), sx=lerp(1, 1.12, p))
        elif t < 1.5:  # 점프 (스트레치)
            p = (t - 1.12) / 0.38
            y -= math.sin(p * math.pi) * 170
            pose.update(sy=lerp(1.14, 1.0, p), sx=lerp(.9, 1.0, p), ear_l=-14, ear_r=14,
                        foot_l=18 * (1 - p), foot_r=18 * (1 - p), up_l=.5 * math.sin(p * math.pi), up_r=.5 * math.sin(p * math.pi))
        else:  # 착지 출렁
            p = (t - 1.5) / 0.25
            k = math.exp(-5 * p) * math.cos(p * 9)
            pose.update(sy=1 - 0.14 * k, sx=1 + 0.1 * k)
    else:  # 3) 넵! 손 번쩍 + 흔들기 (퇴근했는데)
        p = ease((t - 1.75) / 0.22)
        eyes, mouth, tail = "happy", "grin", "wag"
        pose.update(up_r=p, arm_r=22 * math.sin((t - 1.75) * 2 * math.pi * 2.6) * p,
                    head_rot=-5 * p, ear_r=-10 * p, foot_l=max(0, math.sin((t - 1.75) * 2 * math.pi * 2)) * 14)
        ov.append(words(t, 1.8, "넵! 바로 확인하겠습니다!", 540, 330, 84, ORG, -2, hl={"넵!": (YEL, 1.45)}, step=0.13))
        ov.append(sub(t, 2.35, "(퇴근함)", 230, 820, 66, MNT, -8))
    c = inner(squirrel(eyes=eyes, mouth=mouth, tail=tail, extras=("phones", "phone", "nonotes") + extra, pose=pose))
    ch.append(place(c, 540, y, 1.05))
    return wrap(s), wrap(ch), wrap(ov)


def render_frame(t, out, seed):
    b, c, o = frame(t)
    composite([clean(b, W, H), render_layer(c, W, H, seed), clean(o, W, H)], out)


def work(i):
    render_frame(i / FPS, f"{FR}/{i:04d}.png", (i // 3) * 11)
    return i


if __name__ == "__main__":
    from PIL import Image
    mode = os.environ.get("MODE", "stills")
    if mode == "stills":
        ts = (0.45, 0.65, 1.08, 1.3, 1.6, 2.1, 2.8)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/mt_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/motion_test_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=3))
        fr = [Image.open(f"{FR}/{i:04d}.png").resize((432, 768)).convert("P", palette=Image.ADAPTIVE, colors=128) for i in range(n)]
        fr[0].save(f"{O}/motion_test.gif", save_all=True, append_images=fr[1:], duration=int(1000 / FPS), loop=0, optimize=True)
        print("gif ok", n)
