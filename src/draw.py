import os, math, random, sys, cairosvg
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
LINE = "#4E3A2E"
SW = 9


def harmonic_noise(seed, k=4, amp=1.0):
    rnd = random.Random(seed)
    terms = [(rnd.uniform(0.3, 1.0) / (i + 1), i + 2, rnd.uniform(0, 6.28)) for i in range(k)]
    def f(t):
        return amp * sum(a * math.sin(n * t + p) for a, n, p in terms)
    return f


def catmull(points, closed=True):
    pts = points[:]
    n = len(pts)
    if n < 2:
        return ""
    d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f} "
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if closed or i > 0 else pts[i]
        p1 = pts[i]
        p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if closed or i + 2 < n else pts[(i + 1) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} "
    if closed:
        d += "Z"
    return d


def blob(cx, cy, rx, ry, seed, wob=0.025, n=40, rot=0):
    f = harmonic_noise(seed)
    pts = []
    r = math.radians(rot)
    for i in range(n):
        t = 2 * math.pi * i / n
        k = 1 + wob * f(t)
        x, y = rx * k * math.cos(t), ry * k * math.sin(t)
        pts.append((cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)))
    return catmull(pts)


def shape(ctrl, seed, wob=6, dens=4):
    """closed freeform from control points, resampled + jittered"""
    base = catmull(ctrl)
    rnd = random.Random(seed)
    pts = []
    n = len(ctrl)
    for i in range(n):
        p1, p2 = ctrl[i], ctrl[(i + 1) % n]
        for s in range(dens):
            t = s / dens
            pts.append((p1[0] + (p2[0] - p1[0]) * t, p1[1] + (p2[1] - p1[1]) * t))
    # smooth the polygon by chaikin then jitter
    for _ in range(3):
        new = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            new += [(a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75)]
        pts = new
    f = harmonic_noise(seed, 5, wob)
    out = []
    L = len(pts)
    for i, (x, y) in enumerate(pts[::3]):
        t = 2 * math.pi * i / (L / 3)
        out.append((x + f(t) * 0.6, y + f(t + 1.7) * 0.6))
    return catmull(out)


def stroke(pts, seed, w=SW, color=LINE, wob=2.0, cap="round"):
    rnd = random.Random(seed)
    jp = [(x + rnd.uniform(-wob, wob), y + rnd.uniform(-wob, wob)) for x, y in pts]
    return f'<path d="{catmull(jp, closed=False)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round"/>'


def fillp(d, fill, line=True, w=SW, opacity=1):
    s = f' stroke="{LINE}" stroke-width="{w}" stroke-linejoin="round"' if line else ""
    return f'<path d="{d}" fill="{fill}"{s} opacity="{opacity}"/>'


def svg(body, bg):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080"><rect width="1080" height="1080" fill="{bg}"/>{body}</svg>'


# ---------------- 다람쥐 ----------------
def squirrel():
    B = "#E9A867"   # body
    T = "#DE9550"   # tail (조금 진하게)
    C = "#FCEBD3"   # cream
    P = "#F4A6A0"   # pink
    s = []
    tail = [(600, 830), (800, 815), (905, 660), (900, 470), (830, 330), (720, 285), (640, 330), (650, 420), (730, 450), (775, 540), (760, 660), (690, 730), (620, 740)]
    s.append(fillp(shape(tail, 3, 10), T))
    s.append(stroke([(705, 345), (800, 400), (840, 520), (820, 640), (760, 720)], 4, w=12, color="#F6CC98"))
    # feet
    s.append(fillp(blob(445, 885, 62, 34, 5), B))
    s.append(fillp(blob(615, 885, 62, 34, 6), B))
    # body
    s.append(fillp(blob(530, 735, 185, 165, 7), B))
    s.append(fillp(blob(530, 770, 115, 105, 8), C, line=False))
    # ears
    s.append(fillp(blob(345, 300, 58, 62, 9), B))
    s.append(fillp(blob(705, 300, 58, 62, 10), B))
    s.append(fillp(blob(347, 306, 28, 32, 11), P, line=False))
    s.append(fillp(blob(703, 306, 28, 32, 12), P, line=False))
    # head
    s.append(fillp(blob(525, 500, 260, 222, 13, wob=0.02), B))
    # forehead stripes (다람쥐 시그니처)
    for i, x in enumerate([485, 525, 565]):
        s.append(stroke([(x, 300 if x == 525 else 312), (x + 2, 360 if x == 525 else 350)], 20 + i, w=16, color="#C47A3A", wob=1))
    # muzzle
    s.append(fillp(blob(525, 600, 105, 70, 14), C, line=False))
    # blush
    s.append(fillp(blob(355, 610, 46, 26, 15), P, line=False, opacity=.75))
    s.append(fillp(blob(695, 610, 46, 26, 16), P, line=False, opacity=.75))
    # eyes
    for ex in (430, 620):
        s.append(f'<ellipse cx="{ex}" cy="545" rx="20" ry="25" fill="#2B201A"/>')
        s.append(f'<circle cx="{ex+6}" cy="535" r="7" fill="#fff"/>')
    # nose / mouth / teeth
    s.append(fillp(blob(525, 578, 14, 10, 17), "#3A2A20", line=False))
    s.append(f'<rect x="512" y="603" width="26" height="22" rx="5" fill="#fff" stroke="{LINE}" stroke-width="5"/>')
    s.append(stroke([(490, 595), (507, 610), (525, 597), (543, 610), (560, 595)], 18, w=8, wob=0.8))
    # acorn hugged
    s.append(fillp(blob(530, 730, 48, 56, 19), "#B9733A"))
    s.append(fillp(blob(530, 680, 62, 30, 20), "#7B4B2A"))
    s.append(stroke([(530, 652), (538, 625)], 21, w=10))
    # little arms
    s.append(fillp(blob(462, 742, 34, 44, 22, rot=-15), B))
    s.append(fillp(blob(598, 742, 34, 44, 23, rot=15), B))
    return svg("".join(s), "#FFF6EA")


# ---------------- 나무늘보 ----------------
def sloth():
    B = "#CDBBA5"
    C = "#F4EBDD"
    E = "#8E7462"
    P = "#F4A6A0"
    s = []
    # strap + ring
    s.append('<rect x="745" y="0" width="34" height="130" rx="6" fill="#AEB9C4"/>')
    s.append('<circle cx="762" cy="190" r="62" fill="none" stroke="#AEB9C4" stroke-width="22"/>')
    # raised arm (outline then fill)
    arm = [(640, 600), (690, 450), (740, 300), (760, 245)]
    s.append(stroke(arm, 30, w=96, color=LINE, wob=1))
    s.append(stroke(arm, 30, w=78, color=B, wob=1))
    s.append(stroke([(735, 238), (742, 205)], 31, w=9))
    s.append(stroke([(765, 236), (768, 202)], 32, w=9))
    # legs
    s.append(fillp(blob(425, 905, 58, 44, 33), B))
    s.append(fillp(blob(615, 905, 58, 44, 34), B))
    # body (볼록 배)
    s.append(fillp(blob(520, 735, 215, 190, 35), B))
    s.append(fillp(blob(520, 770, 145, 128, 36), C, line=False))
    s.append(stroke([(505, 790), (520, 802), (535, 790)], 37, w=6, color="#B49A80", wob=.5))
    # head
    s.append(fillp(blob(500, 450, 250, 215, 38, wob=0.02), B))
    for i, (x, y) in enumerate([(455, 245), (500, 236), (545, 247)]):
        s.append(stroke([(x - 10, y + 12), (x, y - 14), (x + 10, y + 12)], 40 + i, w=8, wob=1))
    # face mask
    s.append(fillp(blob(500, 495, 190, 135, 44), C, line=False))
    # eye patches (아래로 처진)
    s.append(fillp(blob(405, 478, 68, 40, 45, rot=-18), E, line=False))
    s.append(fillp(blob(595, 478, 68, 40, 46, rot=18), E, line=False))
    # sleepy closed eyes
    s.append(stroke([(380, 482), (405, 500), (432, 485)], 47, w=9, color="#2B201A", wob=.5))
    s.append(stroke([(568, 485), (595, 500), (620, 482)], 48, w=9, color="#2B201A", wob=.5))
    # dark circles (은은하게)
    s.append(fillp(blob(405, 540, 52, 15, 49, rot=-8), "#B39DDB", line=False, opacity=.55))
    s.append(fillp(blob(595, 540, 52, 15, 50, rot=8), "#B39DDB", line=False, opacity=.55))
    # blush
    s.append(fillp(blob(320, 575, 40, 22, 51), P, line=False, opacity=.7))
    s.append(fillp(blob(680, 575, 40, 22, 52), P, line=False, opacity=.7))
    # nose / mouth
    s.append(fillp(blob(500, 530, 20, 14, 53), "#3A2A20", line=False))
    s.append(stroke([(478, 565), (500, 578), (522, 565)], 54, w=8, wob=.5))
    # coffee cup + arm
    s.append(f'<rect x="318" y="660" width="100" height="125" rx="12" fill="#fff" stroke="{LINE}" stroke-width="{SW}"/>')
    s.append('<rect x="318" y="700" width="100" height="38" fill="#D7B28A"/>')
    s.append(f'<rect x="306" y="640" width="124" height="30" rx="9" fill="#8C6A55" stroke="{LINE}" stroke-width="7"/>')
    s.append(fillp(blob(420, 760, 44, 54, 55, rot=20), B))
    # zz
    s.append(stroke([(180, 250), (225, 250), (180, 300), (225, 300)], 56, w=9, color="#9AA8B5", wob=.5, cap="round"))
    s.append(stroke([(130, 175), (160, 175), (130, 210), (160, 210)], 57, w=7, color="#9AA8B5", wob=.5))
    return svg("".join(s), "#EEF4F1")


for name, fn in (("squirrel", squirrel), ("sloth", sloth)):
    sv = fn()
    open(f"{OUT}/{name}.svg", "w").write(sv)
    cairosvg.svg2png(bytestring=sv.encode(), write_to=f"{OUT}/{name}.png")

a, b = Image.open(f"{OUT}/squirrel.png"), Image.open(f"{OUT}/sloth.png")
sheet = Image.new("RGB", (2200, 1080), "white")
sheet.paste(a, (0, 0)); sheet.paste(b, (1120, 0))
sheet.resize((1100, 540)).save(f"{OUT}/preview.png")
print("done")


def fluffy(ctrl, seed, bump=16, k=11):
    """closed outline through ctrl with k scalloped fur tufts bulging outward"""
    pts = list(ctrl)
    for _ in range(3):  # chaikin smoothing
        new = []
        for i in range(len(pts)):
            a, b = pts[i], pts[(i + 1) % len(pts)]
            new += [(a[0] * .75 + b[0] * .25, a[1] * .75 + b[1] * .25), (a[0] * .25 + b[0] * .75, a[1] * .25 + b[1] * .75)]
        pts = new
    L = len(pts)
    seg = [math.dist(pts[i], pts[(i + 1) % L]) for i in range(L)]
    total = sum(seg)
    area = sum(pts[i][0] * pts[(i + 1) % L][1] - pts[(i + 1) % L][0] * pts[i][1] for i in range(L))
    sign = 1 if area > 0 else -1
    samples, acc, j = [], 0.0, 0
    for n in range(k):
        target = total * n / k
        while acc + seg[j] < target:
            acc += seg[j]; j += 1
        u = (target - acc) / seg[j] if seg[j] else 0
        a, b = pts[j], pts[(j + 1) % L]
        samples.append((a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u))
    rnd = random.Random(seed)
    d = f"M{samples[0][0]:.1f},{samples[0][1]:.1f} "
    for n in range(k):
        a, b = samples[n], samples[(n + 1) % k]
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        dx, dy = b[0] - a[0], b[1] - a[1]
        ln = math.hypot(dx, dy) or 1
        nx, ny = dy / ln * sign, -dx / ln * sign
        h = bump * rnd.uniform(0.75, 1.2)
        d += f"Q{mx + nx * h * 2:.1f},{my + ny * h * 2:.1f} {b[0]:.1f},{b[1]:.1f} "
    return d + "Z"
