"""EP.3 팀장님 퇴근 후 카톡 — 12.5초 (캐릭터만 손그림, 나머지 클린)"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import inner, place, ease, W, H, LINE, skull, star
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from squirrel3 import squirrel
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from motion_test import bg_night, lerp

FPS, DUR = 30, 12.5
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep3"
S2, S3, S4, S5 = 2.6, 5.2, 7.8, 10.2
J = "Jua"


def wrap(p):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(p) + "</svg>"


def sq(t, eyes="shine", mouth="omega", tail="normal", extras=("phones", "phone", "nonotes"), **pose):
    breath = math.sin(t * 2 * math.pi * 0.9)
    p = dict(tail=6 * math.sin(t * 2 * math.pi * 1.1), sy=1 + 0.025 * breath, sx=1 - 0.015 * breath)
    p.update(pose)
    return inner(squirrel(eyes=eyes, mouth=mouth, tail=tail, extras=extras, pose=p))


# ---------- 단톡방 화면 (클린) ----------
def msg(y, text, who=None, mine=False, unread=None, file=False):
    w = 40 + len(text) * 40
    if mine:
        x = 900 - w
        b = f'<rect x="{x}" y="{y}" width="{w}" height="84" rx="30" fill="#FFE04D" stroke="{LINE}" stroke-width="6"/>'
        b += f'<text x="{x+w/2}" y="{y+56}" font-family="{J}" font-size="40" fill="{LINE}" text-anchor="middle">{text}</text>'
        if unread is not None:
            b += f'<text x="{x-14}" y="{y+76}" font-family="{J}" font-size="34" fill="#E5A400" text-anchor="end">{unread}</text>'
        return b
    x = 250
    b = ""
    if who:
        b += (f'<circle cx="200" cy="{y-10}" r="38" fill="#9AA6B8" stroke="{LINE}" stroke-width="6"/>'
              f'<text x="250" y="{y-14}" font-family="{J}" font-size="32" fill="#5A5F70">{who}</text>')
    fill = "#EAF2FF" if file else "#FFFFFF"
    b += f'<rect x="{x}" y="{y}" width="{w}" height="84" rx="30" fill="{fill}" stroke="{LINE}" stroke-width="6"/>'
    b += f'<text x="{x+w/2}" y="{y+56}" font-family="{J}" font-size="40" fill="{LINE}" text-anchor="middle">{text}</text>'
    if unread is not None:
        b += f'<text x="{x+w+14}" y="{y+76}" font-family="{J}" font-size="34" fill="#E5A400">{unread}</text>'
    return b


def phone(t, t0, rows):
    """rows: [(등장시각, svg)]"""
    s = pop(t, t0)
    if s <= 0:
        return ""
    p = [f'<rect x="110" y="470" width="860" height="1080" rx="70" fill="#2E3047" stroke="{LINE}" stroke-width="10"/>',
         f'<rect x="140" y="560" width="800" height="960" rx="30" fill="#B9CCE0"/>',
         f'<rect x="140" y="560" width="800" height="100" fill="#A5BBD3"/>',
         f'<text x="540" y="628" font-family="{J}" font-size="44" fill="{LINE}" text-anchor="middle">기획팀 단톡방  5</text>']
    p += [r for ts, r in rows if t >= ts]
    return f'<g transform="translate(540 1010) scale({s:.3f}) translate(-540 -1010)">{"".join(p)}</g>'


def bg_dawn():
    return bg_night().replace("#3A3F66", "#2A2D4A") + (
        f'<rect x="120" y="560" width="300" height="140" rx="26" fill="#151726" stroke="{LINE}" stroke-width="8"/>'
        f'<text x="270" y="660" font-family="{J}" font-size="84" fill="#FF8F8F" text-anchor="middle">03:12</text>')


def frame(t):
    s, ch, ov = [], [], []
    if t < S2:  # 1. 훅: 밤 11시 띠링 → 점프
        s.append(bg_night())
        pose, y, tail = {}, 1560, "normal"
        if 1.0 <= t < 1.12:
            p = ease((t - 1.0) / 0.12); pose = dict(sy=lerp(1, .84, p), sx=lerp(1, 1.12, p))
        elif 1.12 <= t < 1.5:
            p = (t - 1.12) / 0.38; y -= math.sin(p * math.pi) * 170
            pose = dict(sy=lerp(1.14, 1, p), sx=lerp(.9, 1, p), ear_l=-14, ear_r=14, up_l=.6 * math.sin(p * math.pi), up_r=.6 * math.sin(p * math.pi))
        elif 1.5 <= t < 1.8:
            k = math.exp(-5 * (t - 1.5) / .3) * math.cos((t - 1.5) / .3 * 9); pose = dict(sy=1 - .14 * k, sx=1 + .1 * k)
        if t >= 1.0:
            tail = "puff"
        ch.append(place(sq(t, tail=tail, **pose), 540, y, 1.22))
        ov.append(words(t, 0.15, "밤 11시 팀장님 카톡", 540, 360, 100, ORG, -2, hl={"11시": (RED, 1.3)}))
        ov.append(sub(t, 1.0, "띠링!!", 870, 900, 110, YEL, 8, shake=9))
    elif t < S3:  # 2. 단톡: 다들 미리보기로만 확인
        s.append(bg_night())
        rows = [(S2 + .3, msg(760, "다들 자나?", who="팀장님", unread=4)),
                (S2 + .8, msg(880, "내일 회의자료 좀..", unread=4))]
        ov.append(phone(t, S2, rows))
        ch.append(place(sq(t, eyes="shine"), 860, 1900, 0.62, -8))
        ov.append(words(t, S2 + .2, "직장인 국룰", 540, 300, 96, ORG, -2))
        ov.append(words(t, S2 + 1.3, "미리보기로만 확인", 540, 1720, 84, MNT, -2, hl={"미리보기로만": (SKY, 1.15)}))
    elif t < S4:  # 3. 넵쮜 즉시 읽음 + 답장
        s.append(bg_night())
        read = t >= S3 + .5
        n = 3 if read else 4
        rows = [(0, msg(760, "다들 자나?", who="팀장님", unread=n)), (0, msg(880, "내일 회의자료 좀..", unread=n)),
                (S3 + 1.0, msg(1010, "넵! 바로 확인하겠습니다!", mine=True)),
                (S3 + 1.3, msg(1120, "(이모티콘 3개)", mine=True))]
        ov.append(phone(t, S2, rows))
        p = ease((t - (S3 + 1.0)) / .2)
        ch.append(place(sq(t, eyes="happy" if t > S3 + 1 else "shine", mouth="grin" if t > S3 + 1 else "omega", tail="wag",
                           up_l=p, arm_l=22 * math.sin(t * 2 * math.pi * 2.6) * p), 860, 1900, 0.62, -8))
        ov.append(sub(t, S3 + .5, "읽음 4 → 3", 540, 300, 96, RED, -3, shake=6 if t < S3 + 1 else 0))
        ov.append(skull(t, S3 + 1.4, 200, 1700, 0.5))
        ov.append(sub(t, S3 + 1.5, "넌씨눈 모드 ON", 600, 1740, 84, PNK, -3))
    elif t < S5:  # 4. 팀장님 신남 → 업무 폭탄
        s.append(bg_night())
        rows = [(0, msg(680, "넵! 바로 확인하겠습니다!", mine=True)),
                (S4 + .2, msg(830, "오 넵쮜씨 깨어있네~?", who="팀장님", unread=3)),
                (S4 + .7, msg(950, "그럼 이것도", unread=3)),
                (S4 + 1.0, msg(1060, "기획안_최종.pptx", unread=3, file=True)),
                (S4 + 1.3, msg(1170, "기획안_진짜최종.pptx", unread=3, file=True)),
                (S4 + 1.6, msg(1280, "이것도 부탁해요^^", unread=3))]
        ov.append(phone(t, S2, rows))
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="normal", extras=("phones", "phone", "nonotes", "question")), 860, 1900, 0.62, -8))
        ov.append(words(t, S4 + .2, "읽은 사람 = 일할 사람", 540, 300, 92, ORG, -2, hl={"일할": (RED, 1.3)}))
    else:  # 5. 새벽 3시 망연자실
        s.append(bg_dawn())
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "phone", "nonotes", "tear"),
                           head_rot=4 * math.sin(t * 2), ear_l=10, ear_r=-10), 540, 1560, 1.22))
        ov.append(sub(t, S5 + .2, "새벽 3시", 760, 640, 80, SKY, 4))
        ov.append(words(t, S5 + .5, "..이게 아닌데", 540, 360, 104, ORG, -2))
        ov.append(sub(t, S5 + 1.2, "(나만 읽음)", 540, 1720, 80, MNT, -3))
    return wrap(s), wrap(ch), wrap(ov)


def render_frame(t, out, seed):
    b, c, o = frame(t)
    composite([clean(b, W, H), render_layer(c, W, H, seed), clean(o, W, H)], out)


def work(i):
    render_frame(i / FPS, f"{FR}/{i:04d}.png", (i // 3) * 11)
    return i


if __name__ == "__main__":
    from PIL import Image
    if os.environ.get("MODE", "stills") == "stills":
        ts = (1.3, 4.3, 6.8, 9.9, 11.8)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep3_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((360, 640)))
        strip = Image.new("RGB", (360 * len(ims), 640), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 360, 0))
        strip.save(f"{O}/ep3_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep3_katalk.mp4"], check=True)
        print("video ok", n)


def eye_scale(u):
    """훅 순간 눈 확대: 0→1.35로 튀었다가 1.15로 안착"""
    if u <= 0:
        return 1.0
    if u < 0.12:
        return 1 + 0.35 * (u / 0.12)
    return 1.15 + 0.2 * math.exp(-(u - 0.12) * 6)
