"""EP.10 v2 회식은 업무의 연장이라던 팀장님께 — 현실 결말판 (약 13.2초)
연장근무 신청 → 반려(회식은 업무 아님) → 자율 회식 칼퇴 → 다음 날 업무분장: 넵쮜 = 나머지 전부"""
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
from reel_ep4 import desk
from reel_ep6 import my_bubble
from reel_ep7 import boss, clock
from reel_ep8 import boss_happy
from reel_ep10 import bg_bbq, grill_table, series_tag

FPS, DUR = 30, 13.2
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_ep10b"
S2, S3, S4, S5, S6 = 1.8, 3.2, 4.6, 6.2, 8.4
X, Y, SC = 300, 1600, 1.05


def form(t, t0, reject_t=None):
    s = pop(t, t0)
    if s <= 0:
        return ""
    rows = [("일시", "회식날 19:00~23:00"), ("사유", "회식 (업무의 연장)"), ("신청", "연장근무 4시간")]
    p = [f'<rect x="-380" y="-250" width="760" height="500" rx="28" fill="#FFFFFF" stroke="{LINE}" stroke-width="10"/>',
         f'<rect x="-380" y="-250" width="760" height="100" rx="28" fill="#FFE04D" stroke="{LINE}" stroke-width="10"/>',
         f'<text x="0" y="-180" font-family="{J}" font-size="58" fill="{LINE}" text-anchor="middle">연장근무 신청서</text>']
    for i, (k, v) in enumerate(rows):
        y = -60 + i * 100
        p.append(f'<text x="-320" y="{y}" font-family="{J}" font-size="48" fill="#9A7B66">{k}</text>'
                 f'<text x="-180" y="{y}" font-family="{J}" font-size="52" fill="{LINE}">{v}</text>')
    if reject_t is not None and t >= reject_t:
        st = pop(t, reject_t, 0.22)
        p.append(f'<g transform="translate(130 40) rotate(-14) scale({st * 1.1:.3f})">'
                 f'<rect x="-210" y="-95" width="420" height="190" rx="24" fill="#FFFFFF" fill-opacity="0.85" stroke="{RED}" stroke-width="14"/>'
                 f'<text x="0" y="45" font-family="{J}" font-size="140" fill="{RED}" text-anchor="middle">반려</text></g>')
        if t >= reject_t + 0.45:
            p.append(f'<text x="0" y="215" font-family="{J}" font-size="46" fill="{RED}" text-anchor="middle">사유: 회식은 업무가 아님</text>')
    return f'<g transform="translate(540 820) rotate(-2) scale({s:.3f})">{"".join(p)}</g>'


def board(t, t0, reveal_t):
    """업무 분장표 화이트보드"""
    s = pop(t, t0)
    if s <= 0:
        return ""
    rows = [("팀장님", "최종 보고", LINE), ("대리님", "신규 기획", LINE), ("주임님", "거래처 미팅", LINE)]
    p = [f'<rect x="-420" y="-300" width="840" height="600" rx="20" fill="#FFFFFF" stroke="#8A8F99" stroke-width="16"/>',
         f'<text x="0" y="-215" font-family="{J}" font-size="62" fill="{LINE}" text-anchor="middle">이번 분기 업무 분장</text>',
         f'<path d="M-360 -180 H360" stroke="#CCCCCC" stroke-width="5"/>']
    for i, (who, job, col) in enumerate(rows):
        y = -100 + i * 95
        p.append(f'<text x="-340" y="{y}" font-family="{J}" font-size="54" fill="#4A6FA5">{who}</text>'
                 f'<text x="-90" y="{y}" font-family="{J}" font-size="54" fill="{col}">{job}</text>')
    if t >= reveal_t:
        sc = pop(t, reveal_t, 0.25)
        p.append(f'<text x="-340" y="190" font-family="{J}" font-size="58" fill="{RED}">넵쮜</text>'
                 f'<g transform="translate(130 190) scale({sc:.3f})"><text x="0" y="0" font-family="{J}" font-size="72" fill="{RED}" text-anchor="middle">나머지 전부</text></g>'
                 f'<ellipse cx="130" cy="168" rx="250" ry="70" fill="none" stroke="{RED}" stroke-width="8" transform="rotate(-3 130 168)"/>')
    return f'<g transform="translate(560 820) scale({s:.3f})">{"".join(p)}</g>'


def frame(t):
    s, ch, ov = [], [], []
    z, fx, fy = 1.0, 540, 960
    if t < S2:  # 1. 훅
        s.append(bg_bbq()); s.append(clock("23:00", x=820, y=720))
        ov.append(boss_happy(t, 820, 1120, 1.0))
        ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn"), ear_l=14, ear_r=-14, head_rot=-4), X, 1560, 1.0))
        ov.append(grill_table())
        ov.append(words(t, -2, "회식은 업무의 연장이라던", 540, 330, 84, ORG, -2, hl={"업무의": (RED, 1.15), "연장이라던": (RED, 1.15)}))
        ov.append(words(t, -2, "팀장님께 신입이 보낸 것", 540, 460, 86, ORG, -2, hl={"보낸": (RED, 1.2), "것": (RED, 1.2)}))
    elif t < S3:  # 2. "회식은 업무의 연장이야~" → 번뜩
        s.append(bg_bbq()); s.append(clock("23:00", x=820, y=720))
        ov.append(boss_happy(t, 820, 1120, 1.0))
        idea = t >= S2 + 0.8
        if idea:
            pose, dy = hook_pose(t, S2 + 0.8)
            ch.append(place(sq(t, eyes="shine", mouth="o", tail="wag", extras=("phones", "noacorn", "sparkle"), **pose), X, 1560 + dy * 0.3, 1.0))
            ov.append(sub(t, S2 + 0.8, "(번뜩)", 300, 760, 96, YEL, -8, shake=6))
        else:
            ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn")), X, 1560, 1.0))
        ov.append(grill_table())
        ov.append(my_bubble(t, S2, ["회식은 업무의", "연장이야~"], cps=24, who="팀장님", fill="#FFFFFF", tag="#7A8A9A"))
    elif t < S5:  # 3~4. 다음 날 연장근무 신청 → 반려
        s.append(bg_office())
        rej = S4
        if t < rej + 0.2:
            ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn"), up_r=0.8), X, Y, SC))
        else:
            pose, dy = hook_pose(t, rej + 0.2)
            ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), **pose), X, Y + dy * 0.2, SC))
        ov.append(desk())
        ov.append(form(t, S3, rej))
        ov.append(words(t, S3 + 0.05, "다음 날, 당당하게 제출", 540, 330, 86, MNT, -2))
    elif t < S6:  # 5. 자율 회식 → 칼퇴 선언
        s.append(bg_office()); s.append(clock("18:00", x=820, y=640, col="#FFE04D"))
        ov.append(boss_happy(t, 840, 1080, 1.0))
        ch.append(place(sq(t, eyes="happy", mouth="grin", tail="wag", extras=("phones", "noacorn", "sparkle"), up_l=0.9 if t > S5 + 0.9 else 0), X, Y, SC))
        ov.append(desk())
        ov.append(my_bubble(t, S5, ["오늘 회식은", "자율 참석이야~"], cps=26, who="팀장님", fill="#FFFFFF", tag="#7A8A9A") if t < S5 + 0.9 else
                  my_bubble(t, S5 + 0.9, ["그럼 퇴근하겠습니다!"], cps=28))
        if t > S5 + 1.3:
            ov.append(sub(t, S5 + 1.3, "(칼퇴)", 220, 1180, 90, MNT, -8))
    else:  # 6. 다음 날 업무 분장: 넵쮜 = 나머지 전부
        s.append(bg_office())
        rev = S6 + 1.0
        ov.append(board(t, S6, rev))
        ov.append(boss_happy(t, 900, 1330, 0.75))
        if t < rev + 0.15:
            ch.append(place(sq(t, eyes="happy", mouth="omega", tail="wag", extras=("phones", "noacorn")), X, 1720, 0.95))
        elif t < rev + 1.6:
            es = 1 + 0.42 * (1 - (1 - min(1, (t - rev - 0.15) / 0.18)) ** 3)
            ch.append(place(sq(t, eyes="shine", mouth="o", tail="puff", extras=("phones", "noacorn"), eye_s=es, mo=min(1, (es - 1) / 0.42)), X, 1720, 0.95))
        else:
            ch.append(place(sq(t, eyes="sad", mouth="sad", tail="droop", extras=("phones", "noacorn", "tear"), ear_l=14, ear_r=-14), X, 1720, 0.95))
        if t >= rev + 0.5:
            ov.append(my_bubble(t, rev + 0.5, ["어제 회식에서 정했어~"], cps=26, who="팀장님", fill="#FFFFFF", tag="#7A8A9A").replace(
                'translate(540 700)', 'translate(540 1500)').replace('translate(-540 -700)', 'translate(-540 -500)'))
        if t >= rev + 1.8:
            ov.append(words(t, rev + 1.8, "회식은 업무가 아니었다", 540, 300, 84, ORG, -2))
            ov.append(words(t, rev + 2.4, "업무는 회식에서 정해졌다", 540, 430, 84, RED, -2, hl={"회식에서": (RED, 1.2)}))
            ov.append(skull(t, rev + 2.6, 880, 1150, 0.4))
    ov = [o for o in ov if o]
    ov.append(series_tag())
    return wrap(cam(s, z, fx, fy)), wrap(cam(ch, z, fx, fy)), wrap(cam(ov[:-1], z, fx, fy) + ov[-1:])


def render_frame(t, out, seed):
    b, c, o = frame(t)
    composite([clean(b, W, H), render_layer(c, W, H, seed), clean(o, W, H)], out)


def work(i):
    render_frame(i / FPS, f"{FR}/{i:04d}.png", (i // 3) * 11)
    return i


if __name__ == "__main__":
    from PIL import Image
    if os.environ.get("MODE", "stills") == "stills":
        ts = (0.0, 2.5, 4.0, 5.6, 6.7, 7.8, 9.8, 12.8)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/ep10b_s{k}.png"
            render_frame(t, p, k)
            ims.append(Image.open(p).resize((315, 560)))
        strip = Image.new("RGB", (315 * len(ims), 560), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 315, 0))
        strip.save(f"{O}/ep10b_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            list(pool.imap_unordered(work, range(n), chunksize=4))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-shortest",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-c:a", "aac", "-movflags", "+faststart",
                        f"{O}/napzzi_ep10_overtime_v2.mp4"], check=True)
        print("video ok", n)
