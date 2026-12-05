"""EP.14 팀 단톡방에 잘못 보냈을 때 (약 11초) — 1 줄어듦 → 광속 삭제 → 휴 → 팀장님 '뭐 지웠어?' → 지운 게 더 수상함"""
import math, os, sys, shutil, subprocess
from multiprocessing import Pool
sys.argv = sys.argv[:1] + ["lib"]
from reel_hwacance import place, ease, W, H, LINE, skull
from reel_hwacance import YEL, ORG, PNK, SKY, RED, MNT
from captions import sub, words, pop
from handdrawn import render_layer, clean, composite
from reel_ep2 import bg_office
from reel_ep3 import sq, J, wrap
from reel_ep3b import cam, zoom_punch, hook_pose, tmsg
from reel_ep4 import desk
from reel_ep8 import boss_happy

FPS, DUR = 30, 11.0
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep14"
S2, S3, S4, S5 = 2.8, 4.4, 5.8, 8.6
READS = [0.5, 0.85, 1.15, 1.45, 1.75, 2.05, 2.4]   # 8 → 1
DEL1, DEL2 = 3.3, 3.85                             # 삭제 탭, 모두에게서 삭제 탭
BOSS_T = 6.0


def series_tag():
    return (f'<g transform="translate(50 120) rotate(-3)"><rect x="0" y="0" width="360" height="76" rx="38" fill="#FFFFFF" stroke="#22201C" stroke-width="7"/>'
            f'<text x="36" y="53" font-family="{J}" font-size="42" fill="{LINE}" text-anchor="start">신입 넵쮜 <tspan fill="{RED}">EP.14</tspan></text></g>')


def phone_frame(inner):
    return (f'<rect x="110" y="540" width="860" height="1060" rx="70" fill="#2E3047" stroke="{LINE}" stroke-width="10"/>'
            f'<rect x="140" y="620" width="800" height="940" rx="30" fill="#B9CCE0"/>'
            f'<rect x="140" y="620" width="800" height="100" fill="#A5BBD3"/>'
            f'<text x="540" y="688" font-family="{J}" font-size="46" fill="{LINE}" text-anchor="middle">기획팀 단톡방 <tspan fill="#5A5F70">9</tspan></text>'
            + inner)


def meme(x, y):
    """짤: 눈썹 찌푸린 고양이 (원본 캐릭터)"""
    return (f'<g transform="translate({x} {y})"><rect x="0" y="0" width="300" height="250" rx="24" fill="#FFFFFF" stroke="{LINE}" stroke-width="6"/>'
            f'<path d="M80 200 Q70 90 110 70 L120 30 L150 70 L180 30 L190 70 Q230 90 220 200 Z" fill="#F2B880" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M115 105 L140 118 M185 105 L160 118" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="132" cy="132" r="7" fill="{LINE}"/><circle cx="168" cy="132" r="7" fill="{LINE}"/>'
            f'<path d="M135 165 Q150 155 165 165" fill="none" stroke="{LINE}" stroke-width="6" stroke-linecap="round"/>'
            f'<text x="150" y="238" font-family="{J}" font-size="30" fill="{LINE}" text-anchor="middle">"다시 해와"</text></g>')


def unread_at(t):
    return 8 - sum(1 for r in READS if t >= r)


def unread_num(t, x, y):
    n = unread_at(t)
    if n <= 0:
        return ""
    last = max([r for r in READS if t >= r] + [-9])
    s = 1 + 0.8 * max(0, 1 - (t - last) / 0.22)
    return (f'<g transform="translate({x} {y}) scale({s:.3f})"><text x="0" y="0" font-family="{J}" font-size="58" fill="#E5A400" '
            f'text-anchor="end" stroke="#FFFFFF" stroke-width="6" paint-order="stroke">{n}</text></g>')


def chat_before(t):
    rows = [tmsg(t, -5, 790, "오늘 점심 뭐 먹죠", who="주임님")]
    rows.append(meme(600, 860))
    rows.append(tmsg(t, -5, 1140, "ㅋㅋㅋ 완전 우리 팀장님", mine=True))
    rows.append(unread_num(t, 585, 1105))
    rows.append(unread_num(t, 255, 1210))
    return "".join(rows)


def deleted_row(y):
    return (f'<rect x="560" y="{y}" width="340" height="84" rx="30" fill="#E3E6EC" stroke="{LINE}" stroke-width="6"/>'
            f'<text x="730" y="{y + 54}" font-family="{J}" font-size="36" fill="#8A8F9C" text-anchor="middle">삭제된 메시지입니다</text>')


def menu(t):
    out = []
    if t >= DEL1 - 0.45:
        s = pop(t, DEL1 - 0.45)
        hl = t >= DEL1
        out.append(f'<g transform="translate(540 1080) scale({s:.3f}) translate(-540 -1080)">'
                   f'<rect x="300" y="900" width="480" height="330" rx="30" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
                   f'<text x="360" y="975" font-family="{J}" font-size="48" fill="{LINE}">답장</text>'
                   f'<text x="360" y="1075" font-family="{J}" font-size="48" fill="{LINE}">복사</text>'
                   f'<rect x="320" y="1115" width="440" height="90" rx="20" fill="{RED if hl else "#FFFFFF"}"/>'
                   f'<text x="360" y="1178" font-family="{J}" font-size="52" fill="{"#FFFFFF" if hl else RED}">삭제</text></g>')
    if t >= DEL1 + 0.15:
        s = pop(t, DEL1 + 0.15)
        hl = t >= DEL2
        out.append(f'<g transform="translate(540 1300) scale({s:.3f}) translate(-540 -1300)">'
                   f'<rect x="220" y="1230" width="640" height="150" rx="30" fill="{RED if hl else "#FFFFFF"}" stroke="{LINE}" stroke-width="8"/>'
                   f'<text x="540" y="1328" font-family="{J}" font-size="60" fill="{"#FFFFFF" if hl else RED}" text-anchor="middle">모두에게서 삭제</text></g>')
    # 덜덜 떨리는 손가락 (동그라미 손)
    tx, ty = (540, 1185) if t < DEL1 + 0.15 else (540, 1320)
    sh = 6 * math.sin(t * 55)
    out.append(f'<circle cx="{tx + 160 + sh:.0f}" cy="{ty + 60:.0f}" r="44" fill="#C98A5B" stroke="{LINE}" stroke-width="7"/>')
    return "".join(out)


def chat_after(t, replies=True):
    rows = [tmsg(t, -5, 790, "오늘 점심 뭐 먹죠", who="주임님"), deleted_row(900)]
    if replies:
        rows.append(tmsg(t, BOSS_T, 1060, "넵쮜씨 뭐 지웠어?", who="팀장님", typing=0.6, cps=14))
        rows.append(tmsg(t, 7.5, 1230, "??", who="대리님", typing=0.25))
        rows.append(tmsg(t, 7.95, 1400, "ㅋㅋㅋ 뭔데", who="주임님", typing=0.25))
    return "".join(rows)


def hook_caps(t):
    return (words(t, -2, "팀 단톡방에 잘못 보냈을 때", 540, 300, 86, ORG, -2, hl={"잘못": (RED, 1.2)}) +
            words(t, -2, "1 사라지는 속도", 540, 430, 100, ORG, -2, hl={"1": (YEL, 1.4)}))


def frame(t):
    s, ch, ov, top = [], [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅: 잘못 보낸 메시지 + 숫자 빠르게 줄어듦
        s.append('<rect width="1080" height="1920" fill="#FBE9E1"/>')
        z = zoom_punch(t, 1.4, 2.6, 1.25); fx, fy = 470, 1150
        ov.append(phone_frame(chat_before(t)))
        eyes = "shock" if t < 1.2 else "spiral"
        ch.append(place(sq(t, eyes=eyes, mouth="o", tail="puff", extras=("phones", "noacorn", "tear"), mo=0.6,
                           head_rot=4 * math.sin(t * 30) if t > 1.2 else 0), 860, 1900, 0.55))
        top.append(hook_caps(t))
        if t > 1.2:
            top.append(sub(t, 1.2, "(동공지진)", 820, 1480, 64, MNT, 4, shake=5))
    elif t < S3:  # 2. 광속 삭제
        s.append('<rect width="1080" height="1920" fill="#FBE9E1"/>')
        ov.append(phone_frame(chat_before(t) if t < DEL2 + 0.15 else chat_after(t, False)))
        if t < DEL2 + 0.15:
            ov.append(menu(t))
        ch.append(place(sq(t, eyes="angry", mouth="o", tail="puff", extras=("phones", "noacorn", "speed"), mo=0.4, up_r=1.0), 860, 1900, 0.55))
        top.append(sub(t, S2 + 0.05, "(빛의 속도로 삭제)", 540, 380, 90, MNT, -3, shake=4))
    elif t < S4:  # 3. 휴.. 살았다
        s.append('<rect width="1080" height="1920" fill="#FBE9E1"/>')
        ov.append(phone_frame(chat_after(t, False)))
        ch.append(place(sq(t, eyes="closed", mouth="omega", tail="normal", extras=("phones", "noacorn"), sy=1 - 0.04 * math.sin((t - S3) * 4)), 860, 1900, 0.55))
        top.append(sub(t, S3 + 0.1, "휴.. 아무도 못 봤겠지", 540, 380, 84, ORG, -2))
    elif t < S5:  # 4. 띠링 → 팀장님: 뭐 지웠어?
        s.append('<rect width="1080" height="1920" fill="#FBE9E1"/>')
        z = zoom_punch(t, 6.7, 8.3, 1.15); fx, fy = 500, 1100
        ov.append(phone_frame(chat_after(t)))
        pose, dy = hook_pose(t, BOSS_T)
        pose = {k: v for k, v in pose.items() if k not in ("up_r", "up_l")}
        ch.append(place(sq(t, eyes="shock", mouth="o", tail="puff", extras=("phones", "noacorn"), **pose), 860, 1900 + dy * 0.3, 0.55))
        top.append(sub(t, BOSS_T, "띠링", 760, 820, 90, YEL, 6, shake=6))
    else:  # 5. 반전 한 컷: 지운 게 더 수상함
        s.append(bg_office())
        ov.append(boss_happy(t, 800, 1040, 1.0))
        ov.append(sub(t, S5 + 0.2, "(큭)", 860, 760, 70, PNK, 6))
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn", "tear"), ear_l=14, ear_r=-14), 300, 1600, 1.05))
        ov.append(desk())
        if t > S5 + 0.15:
            top.append(f'<g transform="translate(540 1720) rotate(-4) scale({pop(t, S5 + 0.15, 0.2):.3f})">'
                       f'<rect x="-460" y="-105" width="920" height="190" rx="44" fill="{RED}" stroke="#22201C" stroke-width="10"/>'
                       f'<text x="0" y="42" font-family="{J}" font-size="100" fill="#FFFFFF" text-anchor="middle" stroke="#22201C" stroke-width="9" paint-order="stroke">지운 게 더 수상함</text></g>')
            top.append(skull(t, S5 + 0.4, 130, 1050, 0.4))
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
        ts = (0.0, 1.6, 3.5, 4.0, 5.0, 6.9, 8.2, 10.0)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep14_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep14_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep14_katalk.mp4"], check=True)
        print("video ok", n)
