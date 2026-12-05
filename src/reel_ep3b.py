"""EP.3 v2 팀장님 퇴근 후 카톡 — 레퍼런스 요소 차용판 (13.6초)
+ 메시지 타자 효과(입력 중 ●●● → 한 글자씩)  + 카메라 확대 펀치  + 숫자 게임화(할 일 카운터)  + 무한루프 엔딩"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, skull
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from motion_test import bg_night, lerp
from reel_ep3 import sq, bg_dawn, eye_scale, J, wrap

FPS, DUR = 30, 13.6
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep3b"
S2, S3, S4, S5 = 2.6, 5.4, 8.2, 10.8
LOOP = 12.9          # 엔딩에서 다시 띠링 → 첫 장면으로 루프


# ---------- 카메라 ----------
def cam(parts, z=1.0, fx=540, fy=960):
    if abs(z - 1) < 1e-3:
        return parts
    return [f'<g transform="translate({fx} {fy}) scale({z:.4f}) translate({-fx} {-fy})">'] + parts + ['</g>']


def zoom_punch(t, t_in, t_out, zmax):
    """t_in에 쑥 확대(0.25초) → t_out에 부드럽게 복귀(0.35초)"""
    if t < t_in:
        return 1.0
    if t < t_out:
        p = min(1, (t - t_in) / 0.25)
        return 1 + (zmax - 1) * (1 - (1 - p) ** 3)
    p = min(1, (t - t_out) / 0.35)
    return zmax + (1 - zmax) * ease(p)


# ---------- 메시지 (타자 효과) ----------
def bubble(x, y, w, text, mine, file=False):
    fill = "#FFE04D" if mine else ("#EAF2FF" if file else "#FFFFFF")
    return (f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="84" rx="30" fill="{fill}" stroke="{LINE}" stroke-width="6"/>'
            f'<text x="{x + 28:.0f}" y="{y+56}" font-family="{J}" font-size="46" fill="{LINE}">{text}</text>')


def tmsg(t, t0, y, text, who=None, mine=False, unread=None, file=False, typing=0.45, cps=16):
    """t0부터 '입력 중 ●●●' typing초 → 글자가 한 자씩"""
    if t < t0:
        return ""
    out = ""
    if who:
        out += (f'<circle cx="200" cy="{y-10}" r="38" fill="#9AA6B8" stroke="{LINE}" stroke-width="6"/>'
                f'<text x="250" y="{y-14}" font-family="{J}" font-size="32" fill="#5A5F70">{who}</text>')
    full_w = 56 + len(text) * 44
    if t < t0 + typing:  # 입력 중
        w = 150
        x = 900 - w if mine else 250
        out += f'<rect x="{x}" y="{y}" width="{w}" height="84" rx="30" fill="{"#FFE04D" if mine else "#FFFFFF"}" stroke="{LINE}" stroke-width="6"/>'
        for k in range(3):
            dy = -10 * max(0, math.sin((t - t0) * 12 - k * 0.9))
            out += f'<circle cx="{x + 45 + k * 30}" cy="{y + 42 + dy:.1f}" r="9" fill="#7A8090"/>'
        return out
    n = min(len(text), int((t - t0 - typing) * cps) + 1)
    shown = text[:n]
    w = 56 + n * 44 if not file else full_w
    x = 900 - full_w if mine else 250
    out += bubble(x, y, max(w, 120), shown, mine, file)
    if unread is not None:
        ux = x - 14 if mine else x + full_w + 14
        out += f'<text x="{ux}" y="{y+76}" font-family="{J}" font-size="40" fill="#E5A400" text-anchor="{"end" if mine else "start"}">{unread}</text>'
    return out


def unread_big(t, t0, x, y, before, after):
    """카메라가 붙는 순간의 숫자: 크게 4 → (팡) 3"""
    v = before if t < t0 else after
    s = 1 + (0.6 * (1 - pop(t, t0)) if t >= t0 else 0)
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><text x="0" y="0" font-family="{J}" font-size="40" fill="#E5A400"'
            f' text-anchor="start">{v}</text></g>')


def phone(t, t0, rows_svg):
    s = pop(t, t0)
    if s <= 0:
        return ""
    p = [f'<rect x="110" y="470" width="860" height="1080" rx="70" fill="#2E3047" stroke="{LINE}" stroke-width="10"/>',
         f'<rect x="140" y="560" width="800" height="960" rx="30" fill="#B9CCE0"/>',
         f'<rect x="140" y="560" width="800" height="100" fill="#A5BBD3"/>',
         f'<text x="540" y="628" font-family="{J}" font-size="44" fill="{LINE}" text-anchor="middle">기획팀 단톡방  5</text>', rows_svg]
    return f'<g transform="translate(540 1010) scale({s:.3f}) translate(-540 -1010)">{"".join(p)}</g>'


# ---------- 할 일 카운터 (게임 UI 느낌, 우리 자막 스타일) ----------
def todo_counter(t, t0, hits):
    s = pop(t, t0)
    if s <= 0:
        return ""
    n = sum(1 for h in hits if t >= h)
    bump = max([1 + 0.35 * (1 - min(1, (t - h) / 0.2)) for h in hits if t >= h] + [1])
    plus = ""
    for h in hits:
        if h <= t < h + 0.5:
            a = 1 - (t - h) / 0.5
            plus += (f'<text x="150" y="{-40 - 60 * (t - h):.0f}" font-family="{J}" font-size="56" fill="{RED}" opacity="{a:.2f}"'
                     f' stroke="#FFFFFF" stroke-width="6" paint-order="stroke">+1</text>')
    return (f'<g transform="translate(800 330) rotate(4) scale({s:.3f})">'
            f'<rect x="-200" y="-70" width="400" height="150" rx="34" fill="#FFFFFF" stroke="#22201C" stroke-width="9"/>'
            f'<text x="-150" y="25" font-family="{J}" font-size="56" fill="{LINE}">오늘 할 일</text>'
            f'<g transform="translate(140 25) scale({bump:.3f})"><text x="0" y="0" font-family="{J}" font-size="78" fill="{RED}" text-anchor="middle">{n}</text></g>'
            f'{plus}</g>')


def hook_pose(t, t0):
    """띠링 리액션 (움찔 → 점프 → 착지 + 눈 커짐 + 오 입)"""
    pose, dy = {}, 0
    if t0 <= t < t0 + .12:
        p = ease((t - t0) / .12); pose = dict(sy=lerp(1, .84, p), sx=lerp(1, 1.12, p))
    elif t0 + .12 <= t < t0 + .5:
        p = (t - t0 - .12) / .38; dy = -math.sin(p * math.pi) * 170
        pose = dict(sy=lerp(1.14, 1, p), sx=lerp(.9, 1, p), ear_l=-14, ear_r=14, up_l=.6 * math.sin(p * math.pi), up_r=.6 * math.sin(p * math.pi))
    elif t0 + .5 <= t < t0 + .8:
        k = math.exp(-5 * (t - t0 - .5) / .3) * math.cos((t - t0 - .5) / .3 * 9); pose = dict(sy=1 - .14 * k, sx=1 + .1 * k)
    pose["eye_s"] = eye_scale(t - t0 + 1.0)
    pose["mo"] = max(0.0, min(1.0, (pose["eye_s"] - 1) / 0.42))
    return pose, dy


def frame(t):
    s, ch, ov = [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅
        s.append(bg_night())
        pose, dy = hook_pose(t, 1.0)
        ch.append(place(sq(t, tail="puff" if t >= 1.0 else "normal", mouth="o" if 1.0 <= t < 2.0 else "omega", **pose), 540, 1560 + dy, 1.22))
        ov.append(words(t, 0.15, "밤 11시 팀장님 카톡", 540, 360, 100, ORG, -2, hl={"11시": (RED, 1.3)}))
        ov.append(sub(t, 1.0, "띠링!!", 870, 900, 110, YEL, 8, shake=9))
    elif t < S3:  # 2. 단톡: 입력 중… → 한 글자씩 / 다들 미리보기
        s.append(bg_night())
        rows = tmsg(t, S2 + .25, 760, "다들 자나?", who="팀장님", unread=4) + tmsg(t, S2 + 1.2, 880, "내일 회의자료 좀..", unread=4, typing=.35)
        s.append(phone(t, S2, rows))
        ch.append(place(sq(t), 900, 1880, 0.6, -8))
        ov.append(words(t, S2 + .2, "직장인 국룰", 540, 300, 96, ORG, -2))
        ov.append(words(t, S2 + 2.0, "미리보기로만 확인", 400, 1680, 84, MNT, -2, hl={"미리보기로만": (SKY, 1.15)}))
    elif t < S4:  # 3. 넵쮜 읽음 — 카메라가 숫자에 확 붙음 → 답장 타자
        s.append(bg_night())
        rd = S3 + .45
        rows = (tmsg(t, 0, 760, "다들 자나?", who="팀장님", typing=0) + tmsg(t, 0, 880, "내일 회의자료 좀..", typing=0)
                + unread_big(t, rd, 250 + 56 + 5 * 44 + 14, 760 + 76, 4, 3) + unread_big(t, rd, 250 + 56 + 10 * 44 + 14, 880 + 76, 4, 3)
                + tmsg(t, S3 + 1.4, 1010, "넵! 바로 확인하겠습니다!", mine=True, typing=.3, cps=22))
        s.append(phone(t, S2, rows))
        z = zoom_punch(t, S3 + .2, S3 + 1.2, 2.3); fx, fy = 640, 830
        p = ease((t - (S3 + 1.4)) / .2)
        ch.append(place(sq(t, eyes="happy" if t > S3 + 1.4 else "shine", mouth="grin" if t > S3 + 1.4 else "omega", tail="wag",
                           up_l=p, arm_l=22 * math.sin(t * 2 * math.pi * 2.6) * p), 900, 1880, 0.6, -8))
        ov.append(sub(t, rd, "숫자 4가 3이 됨", 540, 300, 96, RED, -3, shake=6 if t < S3 + 1.2 else 0))
        ov.append(skull(t, S3 + 2.1, 110, 1650, 0.38))
        ov.append(sub(t, S3 + 2.2, "넌씨눈 모드 ON", 500, 1690, 84, PNK, -3))
    elif t < S5:  # 4. 업무 폭탄 + 할 일 카운터
        s.append(bg_night())
        hits = [S4 + .9, S4 + 1.25, S4 + 1.6, S4 + 1.95]
        rows = (tmsg(t, 0, 680, "넵! 바로 확인하겠습니다!", mine=True, typing=0)
                + tmsg(t, S4 + .1, 830, "오 넵쮜씨 깨어있네~?", who="팀장님", unread=3, typing=.3, cps=24)
                + tmsg(t, hits[0] - .05, 950, "그럼 이것도", unread=3, typing=0, cps=40)
                + tmsg(t, hits[1] - .05, 1060, "기획안_최종.pptx", unread=3, file=True, typing=0, cps=60)
                + tmsg(t, hits[2] - .05, 1170, "기획안_진짜최종.pptx", unread=3, file=True, typing=0, cps=60)
                + tmsg(t, hits[3] - .05, 1280, "이것도 부탁해요^^", unread=3, typing=0, cps=40))
        s.append(phone(t, S2, rows))
        ch.append(place(sq(t, eyes="sad", mouth="sad", extras=("phones", "phone", "nonotes", "question")), 900, 1880, 0.6, -8))
        ov.append(todo_counter(t, S4 + .5, hits))
        ov.append(words(t, S4 + 2.2, "읽은 사람 = 일할 사람", 540, 1690, 84, ORG, -2, hl={"일할": (RED, 1.3)}))
    else:  # 5. 새벽 3시 — 얼굴로 천천히 줌인 → 다시 띠링 (루프)
        s.append(bg_dawn())
        z = 1 + 0.32 * ease((t - S5) / 1.6); fx, fy = 540, 1050
        if t < LOOP:
            ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "phone", "nonotes", "tear"),
                               head_rot=4 * math.sin(t * 2), ear_l=10, ear_r=-10), 540, 1560, 1.22))
            ov.append(sub(t, S5 + .2, "새벽 3시", 270, 450, 72, SKY, -4))
            ov.append(words(t, S5 + .5, "..이게 아닌데", 540, 360, 104, ORG, -2))
            ov.append(sub(t, S5 + 1.2, "(나만 읽음)", 540, 1720, 80, MNT, -3))
        else:
            pose, dy = hook_pose(t, LOOP)
            ch.append(place(sq(t, tail="puff", mouth="o", extras=("phones", "phone", "nonotes", "tear"), **pose), 540, 1560 + dy, 1.22))
            ov.append(sub(t, LOOP, "띠링!!", 870, 900, 110, YEL, 8, shake=9))
            ov.append(sub(t, LOOP + .15, "(또 옴)", 540, 1720, 90, RED, -3, shake=4))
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
        ts = (1.3, 3.2, 4.6, 5.9, 7.4, 10.3, 12.2, 13.3)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep3b_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep3b_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep3_katalk_v2.mp4"], check=True)
        print("video ok", n)
