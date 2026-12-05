"""넵쮜 릴스 #1 화캉스 (B안: 칼퇴 엔딩) — 14.5초, 1080x1920"""
import math, os, re, subprocess, shutil, sys
from multiprocessing import Pool
from squirrel3 import squirrel
from handdrawn import render as hd

W, H, FPS, DUR = 1080, 1920, 30, 14.5
O = os.path.dirname(os.path.abspath(__file__))
FR = f"{O}/frames_hw"
FONT = "Noto Sans CJK KR"
LINE = "#4E3A2E"

T1, T2, T3, T4, T5 = 0.0, 2.2, 5.2, 8.0, 10.8   # 컷 시작 시각


def ease(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


def inner(svg):
    body = re.sub(r'^<svg[^>]*>', '', svg).replace('</svg>', '')
    return re.sub(r'<rect width="1080" height="1080" fill="[^"]*"/>', '', body, count=1)


_cache = {}


def char(**kw):
    k = repr(sorted(kw.items()))
    if k not in _cache:
        _cache[k] = inner(squirrel(**kw))
    return _cache[k]


def place(c, x, y, s=1.0, rot=0.0):
    # 캐릭터 발끝(540, 920)을 (x, y)에 둔다
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.2f}) scale({s:.3f}) translate(-540 -920)">{c}</g>'


def bubble(text, who=None, y=170, size=62):
    lbl = f'<text x="130" y="{y+64}" font-family="{FONT}" font-weight="900" font-size="44" fill="{LINE}">{who} :</text>' if who else ""
    ty = y + 152 if who else y + 128
    return (f'<rect x="80" y="{y}" width="920" height="{200 if who else 190}" rx="44" fill="#FFFFFF" stroke="{LINE}" stroke-width="8"/>'
            f'{lbl}<text x="{130 if who else 540}" y="{ty}" font-family="{FONT}" font-weight="900" font-size="{size}" fill="{LINE}"'
            f'{"" if who else " text-anchor=\"middle\""}>{text}</text>')


def big_text(text, y, size=96, color=LINE, fill_bg=None):
    bg = ""
    if fill_bg:
        bg = f'<rect x="90" y="{y-size-30}" width="900" height="{size+70}" rx="40" fill="{fill_bg}" stroke="{LINE}" stroke-width="8"/>'
    return bg + f'<text x="540" y="{y}" font-family="{FONT}" font-weight="900" font-size="{size}" fill="{color}" text-anchor="middle">{text}</text>'


# ---------------- 배경 ----------------
def bg_hallway():
    return (f'<rect width="{W}" height="{H}" fill="#F3E9D8"/>'
            f'<rect x="0" y="1380" width="{W}" height="540" fill="#D9C7AE" stroke="{LINE}" stroke-width="8"/>'
            f'<rect x="0" y="1330" width="{W}" height="50" fill="#E8DCC6" stroke="{LINE}" stroke-width="6"/>'
            # 화장실 문
            f'<rect x="600" y="600" width="380" height="740" rx="14" fill="#A9C7D9" stroke="{LINE}" stroke-width="9"/>'
            f'<circle cx="920" cy="980" r="18" fill="#FFFFFF" stroke="{LINE}" stroke-width="6"/>'
            f'<rect x="680" y="690" width="220" height="110" rx="20" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
            f'<text x="790" y="768" font-family="{FONT}" font-weight="900" font-size="56" fill="{LINE}" text-anchor="middle">화장실</text>'
            # 액자 & 화분
            f'<rect x="110" y="700" width="220" height="160" rx="10" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/>'
            f'<path d="M130 840 L190 760 L235 810 L265 780 L310 840 Z" fill="#9BD07A" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>')


def bg_stall(clock=None):
    s = [f'<rect width="{W}" height="{H}" fill="#E4EEF1"/>']
    for x in range(0, W, 135):
        s.append(f'<path d="M{x} 0 V1440" stroke="#CFDDE2" stroke-width="4"/>')
    for y in range(0, 1440, 135):
        s.append(f'<path d="M0 {y} H{W}" stroke="#CFDDE2" stroke-width="4"/>')
    s.append(f'<rect x="0" y="1440" width="{W}" height="480" fill="#B9C9CF" stroke="{LINE}" stroke-width="8"/>')
    # 칸막이
    s.append(f'<rect x="-20" y="430" width="120" height="1150" fill="#9DB4BE" stroke="{LINE}" stroke-width="9"/>')
    s.append(f'<rect x="980" y="430" width="120" height="1150" fill="#9DB4BE" stroke="{LINE}" stroke-width="9"/>')
    # 변기 (뚜껑 닫힘)
    s.append(f'<rect x="370" y="1000" width="340" height="230" rx="30" fill="#FFFFFF" stroke="{LINE}" stroke-width="9"/>')
    s.append(f'<path d="M330 1380 Q540 1300 750 1380 L700 1560 Q540 1600 380 1560 Z" fill="#FFFFFF" stroke="{LINE}" stroke-width="9" stroke-linejoin="round"/>')
    s.append(f'<ellipse cx="540" cy="1370" rx="225" ry="62" fill="#F2F5F7" stroke="{LINE}" stroke-width="9"/>')
    # 휴지
    s.append(f'<rect x="830" y="1000" width="110" height="34" rx="10" fill="#C9D6DC" stroke="{LINE}" stroke-width="6"/>')
    s.append(f'<circle cx="885" cy="1070" r="48" fill="#FFFFFF" stroke="{LINE}" stroke-width="7"/><circle cx="885" cy="1070" r="14" fill="#C9D6DC"/>')
    if clock:
        s.append(f'<rect x="700" y="560" width="250" height="120" rx="24" fill="#2F3346" stroke="{LINE}" stroke-width="8"/>'
                 f'<text x="825" y="645" font-family="{FONT}" font-weight="900" font-size="72" fill="#FFD25A" text-anchor="middle">{clock}</text>')
    return "".join(s)


def beach(r):
    # 원형으로 열리는 상상 속 해변
    return (f'<defs><clipPath id="beachclip"><circle cx="540" cy="900" r="{r:.0f}"/></clipPath></defs>'
            f'<g clip-path="url(#beachclip)">'
            f'<rect width="{W}" height="{H}" fill="#BFE6F7"/>'
            f'<circle cx="820" cy="560" r="110" fill="#FFD25A" stroke="{LINE}" stroke-width="8"/>'
            f'<path d="M0 1000 Q270 960 540 1000 T1080 1000 V1300 H0 Z" fill="#6EC1E4" stroke="{LINE}" stroke-width="8"/>'
            f'<path d="M0 1250 Q300 1200 600 1250 T1080 1240 V1920 H0 Z" fill="#F7DFA8" stroke="{LINE}" stroke-width="8"/>'
            f'<path d="M150 1250 Q175 900 230 700" fill="none" stroke="{LINE}" stroke-width="30" stroke-linecap="round"/>'
            f'<path d="M150 1250 Q175 900 230 700" fill="none" stroke="#B9824F" stroke-width="18" stroke-linecap="round"/>'
            + "".join(f'<path d="M230 700 Q{230+dx} {700+dy-60} {230+dx*1.6:.0f} {700+dy}" fill="none" stroke="{LINE}" stroke-width="26" stroke-linecap="round"/>'
                      f'<path d="M230 700 Q{230+dx} {700+dy-60} {230+dx*1.6:.0f} {700+dy}" fill="none" stroke="#7CC36A" stroke-width="16" stroke-linecap="round"/>'
                      for dx, dy in ((-110, 40), (110, 30), (-60, 110), (80, 120)))
            + f'</g><circle cx="540" cy="900" r="{r:.0f}" fill="none" stroke="{LINE}" stroke-width="10"/>')


def bg_office_dark():
    s = [f'<rect width="{W}" height="{H}" fill="#2C3045"/>',
         f'<rect x="120" y="300" width="360" height="420" rx="12" fill="#1F2234" stroke="{LINE}" stroke-width="8"/>',
         f'<circle cx="380" cy="420" r="60" fill="#FFF3B0" stroke="{LINE}" stroke-width="6"/>',
         f'<circle cx="400" cy="405" r="55" fill="#1F2234"/>',
         f'<rect x="0" y="1380" width="{W}" height="540" fill="#23263A" stroke="{LINE}" stroke-width="8"/>']
    for x in (40, 600):
        s.append(f'<rect x="{x}" y="1060" width="440" height="40" fill="#4A5068" stroke="{LINE}" stroke-width="7"/>')
        s.append(f'<rect x="{x+120}" y="880" width="200" height="150" rx="10" fill="#151726" stroke="{LINE}" stroke-width="7"/>')
        s.append(f'<rect x="{x+205}" y="1030" width="30" height="32" fill="#4A5068" stroke="{LINE}" stroke-width="5"/>')
    s.append(f'<rect x="690" y="420" width="250" height="120" rx="24" fill="#151726" stroke="{LINE}" stroke-width="8"/>'
             f'<text x="815" y="505" font-family="{FONT}" font-weight="900" font-size="72" fill="#FF8F8F" text-anchor="middle">18:01</text>')
    return "".join(s)


def star(cx, cy, r, color="#FFD25A"):
    pts = " ".join(f"{cx + (r if i % 2 == 0 else r*.35)*math.cos(math.pi/4*i - math.pi/2):.1f},{cy + (r if i % 2 == 0 else r*.35)*math.sin(math.pi/4*i - math.pi/2):.1f}" for i in range(8))
    return f'<polygon points="{pts}" fill="{color}" stroke="{LINE}" stroke-width="6" stroke-linejoin="round"/>'


def clock_at(t):
    # 14:03 → 17:5x 로 휙휙 (t: T3~T5)
    p = ease((t - (T3 + 0.8)) / (T5 - T3 - 0.9))
    mins = int(14 * 60 + 3 + p * (17 * 60 + 58 - (14 * 60 + 3)))
    return f"{mins // 60:02d}:{mins % 60:02d}"


# ---------------- 프레임 ----------------
def frame(t):
    s = []
    if t < T2:  # 1. 복도 → 화장실로
        s.append(bg_hallway())
        p = ease(t / (T2 - 0.4))
        x = -260 + p * 760
        walk = math.sin(t * 2 * math.pi * 3)
        c = char(eyes="shine", mouth="omega", extras=("phones", "sunglasses", "tube", "nonotes"))
        s.append(place(c, x, 1460 - abs(walk) * 30, 0.82, walk * 4))
        s.append(bubble("직장인 공식 휴양지", y=170, size=72))
        if t > 0.6:
            s.append(big_text("화캉스 가는 넵쮜", 470, 58, "#D9823F"))
    elif t < T3:  # 2. 칸 안, 해변 상상
        s.append(bg_stall())
        r = ease((t - (T2 + 0.6)) / 0.7) * 1250
        if r > 1:
            s.append(beach(r))
        wag = math.sin(t * 2 * math.pi * 1.5) * 6
        c = char(eyes="shine", mouth="grin", tail="wag", extras=("phones", "sunglasses", "nonotes"))
        s.append(place(c, 540, 1345 + math.sin(t * 6) * 6, 0.86, wag * 0.3))
        s.append(bubble("화캉스 시작~!", who="넵쮜", y=170))
    elif t < T4:  # 3. 폰 보다가 시간 순삭
        s.append(bg_stall(clock_at(t)))
        blink = abs(t - 6.3) < 0.05
        c = char(eyes="closed" if blink else "shine", mouth="omega", extras=("phones", "phone", "nonotes"))
        s.append(place(c, 540, 1345 + math.sin(t * 5) * 5, 0.86))
        s.append(bubble("딱 5분만 쉬어야지…", who="넵쮜", y=170))
    elif t < T5:  # 4. 노크 → 넵! (안 들림)
        s.append(bg_stall(clock_at(t)))
        knock = t < T4 + 1.4
        tilt = 0 if knock else -12 * ease((t - (T4 + 1.4)) / 0.3)
        c = char(eyes="shine", mouth="omega", extras=("phones", "phone", "nonotes") + (() if knock else ("question",)), tilt=tilt)
        s.append(place(c, 540, 1345, 0.86))
        if knock:
            sh = math.sin(t * 50) * 8
            s.append(f'<text x="{150+sh:.0f}" y="760" font-family="{FONT}" font-weight="900" font-size="110" fill="{LINE}">똑똑</text>')
            s.append(bubble("넵쮜씨… 회의 시작했어요", who="팀장님", y=170, size=58))
        else:
            s.append(bubble("넵! (안 들림)", who="넵쮜", y=170))
    else:  # 5. 개운하게 나왔더니 불 꺼진 사무실 → 칼퇴
        s.append(bg_office_dark())
        pop = ease((t - T5) / 0.4)
        if t < T5 + 1.6:
            c = char(eyes="shine", mouth="omega", extras=("phones", "nonotes", "question"))
            s.append(place(c, 540, 1500, 0.9 * (0.8 + 0.2 * pop)))
            s.append(bubble("개운~ 어? 다들 어디 갔지?", who="넵쮜", y=170, size=58))
        else:
            hop = abs(math.sin((t - T5) * 2 * math.pi * 1.4)) * 50
            c = char(eyes="happy", mouth="grin", tail="wag", extras=("phones", "nonotes"))
            s.append(place(c, 540, 1500 - hop, 0.9))
            for i, (sx, sy, sr) in enumerate(((180, 760, 46), (900, 700, 38), (860, 980, 28), (220, 1060, 30))):
                tw = 1 + 0.25 * math.sin(t * 8 + i)
                s.append(star(sx, sy, sr * tw))
            s.append(big_text("6시 땡! 칼퇴 성공", 320, 92, LINE, fill_bg="#FFD25A"))
            if t > T5 + 2.4:
                s.append(big_text("여러분의 화캉스 최고 기록은?", 1790, 54, "#FFFFFF"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(s) + "</svg>")


def work(i):
    hd(frame(i / FPS), f"{FR}/{i:04d}.png", w=W, h=H, seed=(i // 3) * 11)
    return i


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "full"
    if mode == "stills":
        os.makedirs(f"{O}/hw_stills", exist_ok=True)
        from PIL import Image
        ts = (1.2, 4.2, 6.5, 8.8, 10.2, 11.5, 13.6)
        ims = []
        for k, t in enumerate(ts):
            p = f"{O}/hw_stills/s{k}.png"
            hd(frame(t), p, w=W, h=H, seed=k)
            ims.append(Image.open(p).resize((360, 640)))
        strip = Image.new("RGB", (360 * len(ims), 640), "white")
        for k, im in enumerate(ims):
            strip.paste(im, (k * 360, 0))
        strip.save(f"{O}/hw_stills.png")
        print("stills ok")
    else:
        shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
        n = int(DUR * FPS)
        with Pool(2) as pool:
            for _ in pool.imap_unordered(work, range(n), chunksize=4):
                pass
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{FR}/%04d.png",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", f"{O}/napzzi_ep1_hwacance.mp4"], check=True)
        print("video ok", n)


# ---- 공용 색상·아이콘 (복원) ----
YEL, ORG, PNK, SKY, RED, WHT, MNT = "#FFE14D", "#FFB23F", "#FF8FB8", "#7CC8FF", "#F25555", "#FFFFFF", "#7EE0C3"
from captions import sub, pop  # noqa: E402


def skull(t, t0, x, y, s=0.4):
    """해골 아이콘 팝인 (멘붕 표시)"""
    if t < t0:
        return ""
    k = pop(t, t0) * s
    wob = 6 * math.sin((t - t0) * 9)
    return (f'<g transform="translate({x} {y}) rotate({wob:.1f}) scale({k:.3f})">'
            f'<path d="M-130 20 Q-140 -150 0 -160 Q140 -150 130 20 Q130 80 80 95 L80 150 L-80 150 L-80 95 Q-130 80 -130 20 Z" fill="#FFFFFF" stroke="#22201C" stroke-width="14" stroke-linejoin="round"/>'
            f'<ellipse cx="-55" cy="-10" rx="38" ry="44" fill="#22201C"/><ellipse cx="55" cy="-10" rx="38" ry="44" fill="#22201C"/>'
            f'<path d="M0 45 L-18 80 L18 80 Z" fill="#22201C"/>'
            f'<path d="M-45 150 V115 M0 150 V115 M45 150 V115" stroke="#22201C" stroke-width="10"/></g>')
