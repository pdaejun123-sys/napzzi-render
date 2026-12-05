"""넵쮜 캐릭터 리그 (복원판) — squirrel(eyes, mouth, tail, extras, pose)
pose 키: tail, ear_l, ear_r, arm_l, arm_r, up_l, up_r, foot_l, foot_r, eye_s, mo, head_dx, head_dy, head_rot, sx, sy
손은 동그라미 손(팔뚝 없음). 발끝 기준점 (540, 920)."""
import os, sys, math
sys.argv = ["x", os.path.dirname(os.path.abspath(__file__))]
from draw import blob, fluffy, stroke, fillp, LINE, SW
from squirrel2 import star, heart
import cairosvg
from PIL import Image

B, T, C, P = "#E9A867", "#DE9550", "#FCEBD3", "#F4A6A0"
INK = "#2B201A"
FONT = "Noto Sans CJK KR"
TAIL = [(600, 815), (770, 830), (895, 730), (935, 560), (890, 390), (790, 290), (680, 280), (615, 345), (640, 430), (720, 445), (775, 510), (780, 620), (720, 700), (630, 725)]
EYE_X, EYE_Y = (418, 632), 545
HAND_REST = ((462, 800), (598, 800))
HAND_UP = ((315, 700), (745, 700))
SHOULDER = ((440, 700), (620, 700))


def tail_svg(state, rot=0.0):
    s = [f'<g transform="rotate({rot:.2f} 640 800)">']
    if state == "puff":
        s.append('<g transform="translate(720 560) scale(1.22) translate(-720 -560)">')
        s.append(fillp(fluffy(TAIL, 3, bump=40, k=17), "#D97F3C"))
        s.append(stroke([(700, 340), (800, 380), (855, 500), (840, 640), (770, 740)], 4, w=13, color="#F2B57C"))
        s.append("</g>")
    elif state == "droop":
        low = [(600, 860), (760, 880), (930, 905), (1005, 870), (985, 810), (880, 795), (740, 790), (640, 800)]
        s.append(fillp(fluffy(low, 7, bump=10, k=8), "#CF9258"))
        s.append(stroke([(690, 840), (830, 845), (950, 860)], 8, w=11, color="#EFC594"))
    elif state == "wag":
        s.append('<g transform="rotate(12 640 780)">')
        s.append(fillp(fluffy(TAIL, 3, bump=16, k=11), T))
        s.append(stroke([(700, 340), (800, 380), (855, 500), (840, 640), (770, 740)], 4, w=13, color="#F6CC98"))
        s.append("</g>")
        for i, (a, b) in enumerate((((930, 300), (975, 360)), ((965, 420), (1005, 470)), ((960, 545), (995, 585)))):
            s.append(stroke([a, b], 95 + i, w=10, color="#E0B98A", wob=.5))
    else:
        s.append(fillp(fluffy(TAIL, 3, bump=16, k=11), T))
        s.append(stroke([(700, 340), (800, 380), (855, 500), (840, 640), (770, 740)], 4, w=13, color="#F6CC98"))
    s.append("</g>")
    return "".join(s)


def eye_pair(kind, es=1.0):
    s = []
    rx, ry, hx, hr = 38, 46, 12, 16
    cy = EYE_Y
    for i, ex in enumerate(EYE_X):
        sign = -1 if i == 0 else 1
        g = [f'<g transform="translate({ex} {cy}) scale({es:.3f}) translate({-ex} {-cy})">']
        if kind in ("shine", "angry", "sad"):
            g.append(f'<ellipse cx="{ex}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{INK}"/>')
            g.append(f'<circle cx="{ex + hx}" cy="{cy - ry * 0.42:.0f}" r="{hr}" fill="#fff"/><circle cx="{ex - hx}" cy="{cy + ry * 0.38:.0f}" r="{hr * 0.5:.0f}" fill="#fff"/>')
        elif kind == "happy":
            g.append(stroke([(ex - 30, cy + 10), (ex, cy - 22), (ex + 30, cy + 10)], 70 + i, w=12, color=INK, wob=.5))
        elif kind == "closed":
            g.append(stroke([(ex - 30, cy - 4), (ex, cy + 16), (ex + 30, cy - 4)], 72 + i, w=12, color=INK, wob=.5))
        elif kind == "blank":
            g.append(f'<circle cx="{ex}" cy="{cy}" r="11" fill="{INK}"/>')
        elif kind == "shock":
            g.append(f'<ellipse cx="{ex}" cy="{cy}" rx="52" ry="58" fill="#FFFFFF" stroke="{LINE}" stroke-width="{SW}"/>')
            g.append(f'<circle cx="{ex}" cy="{cy + 4}" r="12" fill="{INK}"/>')
        elif kind == "spiral":
            pts = [(ex + 4 * a / 6.28 * 6 * math.cos(a), cy + 4 * a / 6.28 * 6 * math.sin(a)) for a in [k * 0.4 for k in range(40)]]
            g.append(f'<circle cx="{ex}" cy="{cy}" r="46" fill="#FFFFFF" stroke="{LINE}" stroke-width="{SW}"/>')
            g.append(stroke(pts, 74 + i, w=7, color=INK, wob=.2))
        elif kind == "cool":
            g.append(stroke([(ex - 32, cy), (ex + 32, cy)], 76 + i, w=12, color=INK, wob=.4))
        if kind == "angry":
            g.append(stroke([(ex - 40, cy - 62 + (-14 if sign < 0 else 14)), (ex + 40, cy - 62 + (14 if sign < 0 else -14))], 80 + i, w=12, color=INK, wob=.5))
        if kind == "sad":
            g.append(stroke([(ex - 40, cy - 60 + (14 if sign < 0 else -14)), (ex + 40, cy - 60 + (-14 if sign < 0 else 14))], 84 + i, w=11, color=INK, wob=.5))
        g.append("</g>")
        s += g
    return "".join(s)


def mouth_svg(kind, mo=0.5):
    s = []
    teeth = (f'<rect x="500" y="603" width="25" height="36" rx="7" fill="#fff" stroke="{LINE}" stroke-width="5"/>'
             f'<rect x="525" y="603" width="25" height="36" rx="7" fill="#fff" stroke="{LINE}" stroke-width="5"/>')
    if kind == "omega":
        s.append(teeth)
        s.append(stroke([(478, 592), (500, 609), (525, 596), (550, 609), (572, 592)], 18, w=8, wob=.6))
    elif kind == "grin":
        s.append(f'<path d="M466 594 Q525 600 584 594 Q578 672 525 676 Q472 672 466 594 Z" fill="#6B2F33" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>')
        s.append('<ellipse cx="525" cy="655" rx="32" ry="15" fill="#F08A93"/>')
        s.append(teeth.replace('y="603"', 'y="598"').replace('height="36"', 'height="30"'))
    elif kind == "o":
        h = 18 + 52 * max(0.0, min(1.0, mo))
        s.append(f'<path d="M490 596 Q525 590 560 596 Q566 {600 + h:.0f} 525 {604 + h:.0f} Q484 {600 + h:.0f} 490 596 Z" fill="#6B2F33" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>')
        s.append(f'<ellipse cx="525" cy="{596 + h * 0.8:.0f}" rx="{14 + h * 0.2:.0f}" ry="{4 + h * 0.15:.0f}" fill="#F08A93"/>')
        s.append(teeth.replace('y="603"', 'y="595"').replace('height="36"', 'height="22"').replace('width="25"', 'width="20"').replace('x="525"', 'x="526"').replace('x="500"', 'x="505"'))
    elif kind == "pout":
        s.append(teeth.replace('height="36"', 'height="30"'))
        s.append(stroke([(480, 606), (500, 596), (525, 604), (550, 596), (570, 606)], 19, w=8, wob=.5))
    elif kind == "sad":
        s.append(teeth.replace('height="36"', 'height="26"'))
        s.append(stroke([(488, 606), (525, 594), (562, 606)], 20, w=8, wob=.5))
    else:  # flat
        s.append(stroke([(495, 605), (555, 605)], 21, w=8, wob=.4))
    return "".join(s)


def hand(x, y, seed):
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="36" fill="{B}" stroke="{LINE}" stroke-width="{SW}"/>'
            f'<circle cx="{x:.0f}" cy="{y + 2:.0f}" r="15" fill="none" stroke="{LINE}" stroke-width="5"/>')


def hand_pos(i, up, ang):
    (rx, ry), (ux, uy) = HAND_REST[i], HAND_UP[i]
    x, y = rx + (ux - rx) * up, ry + (uy - ry) * up
    if ang:
        sx, sy = SHOULDER[i]
        a = math.radians(ang)
        dx, dy = x - sx, y - sy
        x, y = sx + dx * math.cos(a) - dy * math.sin(a), sy + dx * math.sin(a) + dy * math.cos(a)
    return x, y


def squirrel(eyes="shine", mouth="omega", tail="normal", big=True, extras=("phones",), caption=None, bg="#FFF6EA", pose=None):
    p = dict(tail=0, ear_l=0, ear_r=0, arm_l=0, arm_r=0, up_l=0, up_r=0, foot_l=0, foot_r=0, eye_s=1.0, mo=0.5,
             head_dx=0, head_dy=0, head_rot=0, sx=1.0, sy=1.0)
    if pose:
        p.update(pose)
    s = [tail_svg(tail, p["tail"])]
    if "speed" in extras:
        for i, y in enumerate((420, 520, 620)):
            s.append(stroke([(70, y), (230, y + 4)], 90 + i, w=12, color="#E0B98A", wob=1))
    # 몸통 (발끝 기준 스쿼시)
    s.append(f'<g transform="translate(530 920) scale({p["sx"]:.3f} {p["sy"]:.3f}) translate(-530 -920)">')
    s.append(fillp(blob(445, 885 + p["foot_l"], 62, 34, 5), B))
    s.append(fillp(blob(615, 885 + p["foot_r"], 62, 34, 6), B))
    s.append(fillp(blob(530, 735, 185, 165, 7), B))
    s.append(fillp(blob(530, 770, 115, 105, 8), C, line=False))
    s.append("</g>")
    # 머리 (몸 스쿼시만큼 내려옴)
    hy = p["head_dy"] + (1 - p["sy"]) * 400
    s.append(f'<g transform="translate({p["head_dx"]:.1f} {hy:.1f}) rotate({p["head_rot"]:.2f} 525 640) translate(525 330) scale(0.9) translate(-525 -330)">')
    for i, (ex, ey) in enumerate(((345, 300), (705, 300))):
        r = p["ear_l"] if i == 0 else p["ear_r"]
        s.append(f'<g transform="rotate({r:.1f} {ex} {ey + 60})">')
        s.append(fillp(blob(ex, ey, 58, 62, 9 + i), B))
        s.append(fillp(blob(ex + (2 if i == 0 else -2), ey + 6, 28, 32, 11 + i), P, line=False))
        s.append("</g>")
    s.append(fillp(blob(525, 500, 260, 222, 13, wob=0.02), B))
    for i, x in enumerate([485, 525, 565]):
        s.append(stroke([(x, 300 if x == 525 else 312), (x + 2, 360 if x == 525 else 350)], 20 + i, w=16, color="#C47A3A", wob=1))
    if "sprout" in extras:
        s.append(stroke([(560, 290), (566, 240), (572, 195)], 30, w=10, color="#4E8A3A", wob=.5))
        s.append(fillp(blob(535, 188, 40, 20, 31, rot=25), "#9BD07A", w=6))
        s.append(fillp(blob(608, 180, 40, 20, 32, rot=-25), "#9BD07A", w=6))
    if "phones" in extras:
        band = "M262 470 Q525 30 788 470"
        s.append(f'<path d="{band}" fill="none" stroke="{LINE}" stroke-width="40" stroke-linecap="round"/>')
        s.append(f'<path d="{band}" fill="none" stroke="#EEEEF2" stroke-width="27" stroke-linecap="round"/>')
        for x in (222, 740):
            s.append(f'<rect x="{x + 10}" y="410" width="100" height="142" rx="46" fill="#9EC5EA" stroke="{LINE}" stroke-width="{SW}"/>')
            s.append(f'<rect x="{x + 28}" y="434" width="64" height="94" rx="30" fill="#C8DEF3"/>')
        if "nonotes" not in extras:
            s.append(f'<text x="120" y="330" font-family="{FONT}" font-weight="900" font-size="70" fill="#8AA3C2">♪</text>')
            s.append(f'<text x="880" y="300" font-family="{FONT}" font-weight="900" font-size="58" fill="#8AA3C2">♫</text>')
    s.append(fillp(blob(525, 605, 112, 74, 14), C, line=False))
    red = eyes == "angry"
    blush_r = (62, 34) if red else (50, 28)
    s.append(fillp(blob(355, 625, *blush_r, 15), "#F2918C" if red else P, line=False, opacity=.8))
    s.append(fillp(blob(695, 625, *blush_r, 16), "#F2918C" if red else P, line=False, opacity=.8))
    s.append(eye_pair(eyes, p["eye_s"]))
    s.append(fillp(blob(525, 580, 15, 11, 17), "#3A2A20", line=False))
    s.append(f'<g transform="translate(525 600) scale(0.78) translate(-525 -600)">' + mouth_svg(mouth, p["mo"]) + '</g>')
    if "sunglasses" in extras:
        s.append(f'<path d="M350 505 H700 L690 525 Q680 600 600 598 Q545 596 540 540 H510 Q505 596 450 598 Q370 600 360 525 Z" fill="#22201C" stroke="{LINE}" stroke-width="6"/>')
        s.append('<path d="M395 525 L430 525 M590 525 L625 525" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" opacity=".6"/>')
    if "tear" in extras:
        s.append(f'<path d="M652 590 Q674 640 652 660 Q630 640 652 590 Z" fill="#9FD3F0" stroke="#4A90B8" stroke-width="5"/>')
    if "callphone" in extras:
        s.append(f'<rect x="770" y="420" width="70" height="140" rx="16" fill="#2E3047" stroke="{LINE}" stroke-width="7" transform="rotate(14 805 490)"/>')
    s.append("</g>")
    # 도토리
    if "noacorn" not in extras and "phone" not in extras and "mic" not in extras:
        s.append(fillp(blob(530, 785, 48, 56, 19), "#B9733A"))
        s.append(fillp(blob(530, 735, 62, 30, 20), "#7B4B2A"))
        s.append(stroke([(530, 707), (537, 688)], 21, w=10))
    if "phone" in extras:
        s.append(f'<rect x="470" y="700" width="120" height="180" rx="20" fill="#2E3047" stroke="{LINE}" stroke-width="7"/>'
                 f'<rect x="484" y="716" width="92" height="140" rx="10" fill="#BFE0F7"/>')
    # 손
    lx, ly = hand_pos(0, p["up_l"], p["arm_l"])
    if "mic" in extras:
        rx_, ry_ = 640, 700
        s.append(f'<rect x="{rx_ - 14}" y="{ry_ - 10}" width="28" height="120" rx="12" fill="#3A3F55" stroke="{LINE}" stroke-width="6"/>'
                 f'<circle cx="{rx_}" cy="{ry_ - 30}" r="34" fill="#B9C2CE" stroke="{LINE}" stroke-width="7"/>')
    else:
        rx_, ry_ = hand_pos(1, p["up_r"], p["arm_r"])
    s.append(hand(lx, ly, 22))
    s.append(hand(rx_, ry_, 23))
    if "angry_mark" in extras:
        for a, b in (((150, 230), (185, 255)), ((150, 300), (185, 275)), ((230, 230), (205, 255)), ((230, 300), (205, 275))):
            s.append(stroke([a, b], 101, w=12, color="#E2453C", wob=.3))
    if "sparkle" in extras:
        s += [star(150, 260, 44), star(905, 160, 36)]
    if "question" in extras:
        s.append(f'<text x="840" y="250" font-family="{FONT}" font-weight="900" font-size="150" fill="{INK}">?</text>')
    if caption:
        s.append(f'<text x="540" y="1040" font-family="{FONT}" font-weight="900" font-size="66" fill="{LINE}" text-anchor="middle">{caption}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="0 0 1080 1080"><rect width="1080" height="1080" fill="{bg}"/>' + "".join(s) + "</svg>"


def render(sv, path):
    cairosvg.svg2png(bytestring=sv.encode(), write_to=path)
    return Image.open(path)
