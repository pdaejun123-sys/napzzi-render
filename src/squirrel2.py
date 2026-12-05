import os, sys, math
sys.argv = ["x", os.path.dirname(os.path.abspath(__file__))]
from draw import blob, fluffy, stroke, fillp, LINE, SW
import cairosvg
from PIL import Image

B, T, C, P = "#E9A867", "#DE9550", "#FCEBD3", "#F4A6A0"
INK = "#2B201A"
FONT = "Noto Sans CJK KR"


def star(cx, cy, r, color="#FFD25A"):
    pts = []
    for i in range(8):
        a = math.pi / 4 * i - math.pi / 2
        rr = r if i % 2 == 0 else r * 0.35
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{color}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>'


def heart(cx, cy, s, color="#F27C8D"):
    d = f"M{cx},{cy+s*0.9} C{cx-s*1.6},{cy-s*0.2} {cx-s*0.7},{cy-s*1.3} {cx},{cy-s*0.45} C{cx+s*0.7},{cy-s*1.3} {cx+s*1.6},{cy-s*0.2} {cx},{cy+s*0.9} Z"
    return f'<path d="{d}" fill="{color}" stroke="{LINE}" stroke-width="5" stroke-linejoin="round"/>'


def squirrel(eyes="shine", mouth="omega", extras=(), caption=None):
    s = []
    tail = [(600, 815), (770, 830), (895, 730), (935, 560), (890, 390), (790, 290), (680, 280), (615, 345), (640, 430), (720, 445), (775, 510), (780, 620), (720, 700), (630, 725)]
    if "speed" in extras:
        for i, y in enumerate((420, 520, 620)):
            s.append(stroke([(70, y), (230, y + 4)], 90 + i, w=12, color="#E0B98A", wob=1))
    s.append(fillp(fluffy(tail, 3, bump=16, k=11), T))
    s.append(stroke([(700, 340), (800, 380), (855, 500), (840, 640), (770, 740)], 4, w=13, color="#F6CC98"))
    s.append(fillp(blob(445, 885, 62, 34, 5), B))
    s.append(fillp(blob(615, 885, 62, 34, 6), B))
    s.append(fillp(blob(530, 735, 185, 165, 7), B))
    s.append(fillp(blob(530, 770, 115, 105, 8), C, line=False))
    # 사원증: 삐뚤게 걸린 신입 명찰
    if "badge" in extras:
        s.append(stroke([(470, 700), (420, 790)], 60, w=7, color="#4C7BD0", wob=.5))
        s.append(stroke([(560, 700), (452, 800)], 61, w=7, color="#4C7BD0", wob=.5))
        s.append(f'<g transform="rotate(-18 425 840)"><rect x="370" y="800" width="112" height="80" rx="10" fill="#fff" stroke="{LINE}" stroke-width="6"/>'
                 f'<rect x="384" y="814" width="30" height="36" rx="4" fill="#BFD3F2"/>'
                 f'<text x="452" y="852" font-family="{FONT}" font-weight="900" font-size="30" fill="{LINE}" text-anchor="middle">신입</text></g>')
    s.append(fillp(blob(345, 300, 58, 62, 9), B))
    s.append(fillp(blob(705, 300, 58, 62, 10), B))
    s.append(fillp(blob(347, 306, 28, 32, 11), P, line=False))
    s.append(fillp(blob(703, 306, 28, 32, 12), P, line=False))
    s.append(fillp(blob(525, 500, 260, 222, 13, wob=0.02), B))
    for i, x in enumerate([485, 525, 565]):
        s.append(stroke([(x, 300 if x == 525 else 312), (x + 2, 360 if x == 525 else 350)], 20 + i, w=16, color="#C47A3A", wob=1))
    # 이어폰: 말 안 듣는 신입의 시그니처
    if "earbuds" in extras:
        for ex, ey, sg in ((300, 360, -1), (750, 360, 1)):
            s.append(f'<ellipse cx="{ex}" cy="{ey}" rx="26" ry="22" fill="#fff" stroke="{LINE}" stroke-width="6"/>')
            s.append(f'<rect x="{ex - 9 + sg*4}" y="{ey + 10}" width="18" height="48" rx="9" fill="#fff" stroke="{LINE}" stroke-width="6"/>')
        for i, (nx, ny) in enumerate(((200, 290), (845, 270))):
            s.append(f'<text x="{nx}" y="{ny}" font-family="{FONT}" font-weight="900" font-size="64" fill="#8AA3C2">♪</text>')
    s.append(fillp(blob(525, 600, 105, 70, 14), C, line=False))
    s.append(fillp(blob(355, 612, 50, 28, 15), P, line=False, opacity=.8))
    s.append(fillp(blob(695, 612, 50, 28, 16), P, line=False, opacity=.8))
    # eyes
    for ex in (425, 625):
        if eyes == "shine":
            s.append(f'<ellipse cx="{ex}" cy="540" rx="26" ry="31" fill="{INK}"/>')
            s.append(f'<circle cx="{ex+8}" cy="527" r="10" fill="#fff"/><circle cx="{ex-9}" cy="553" r="5" fill="#fff"/>')
        elif eyes == "blank":
            s.append(f'<circle cx="{ex}" cy="545" r="11" fill="{INK}"/>')
        elif eyes == "happy":
            s.append(stroke([(ex - 26, 552), (ex, 524), (ex + 26, 552)], 70 + ex, w=11, color=INK, wob=.5))
        elif eyes == "side":
            s.append(f'<ellipse cx="{ex+14}" cy="538" rx="22" ry="28" fill="{INK}"/>')
            s.append(f'<circle cx="{ex+22}" cy="526" r="8" fill="#fff"/>')
    if eyes == "blank":
        s.append(stroke([(395, 498), (450, 492)], 81, w=9, wob=.5))
        s.append(stroke([(600, 492), (655, 498)], 82, w=9, wob=.5))
    s.append(fillp(blob(525, 578, 14, 10, 17), "#3A2A20", line=False))
    # mouth
    if mouth == "omega":
        s.append(f'<rect x="512" y="603" width="26" height="22" rx="5" fill="#fff" stroke="{LINE}" stroke-width="5"/>')
        s.append(stroke([(490, 595), (507, 610), (525, 597), (543, 610), (560, 595)], 18, w=8, wob=.8))
    elif mouth == "o":
        s.append(f'<ellipse cx="525" cy="615" rx="15" ry="19" fill="#5A2E2E" stroke="{LINE}" stroke-width="6"/>')
    elif mouth == "grin":
        s.append(f'<path d="M472 596 Q525 600 578 596 Q572 665 525 668 Q478 665 472 596 Z" fill="#6B2F33" stroke="{LINE}" stroke-width="7" stroke-linejoin="round"/>')
        s.append('<ellipse cx="525" cy="648" rx="30" ry="15" fill="#F08A93"/>')
        s.append(f'<rect x="510" y="598" width="30" height="22" rx="4" fill="#fff" stroke="{LINE}" stroke-width="4"/>')
    elif mouth == "flat":
        s.append(stroke([(500, 612), (550, 606)], 19, w=8, wob=.5))
    # acorn + arms
    s.append(fillp(blob(530, 775, 48, 56, 19), "#B9733A"))
    s.append(fillp(blob(530, 725, 62, 30, 20), "#7B4B2A"))
    s.append(stroke([(530, 697), (537, 676)], 21, w=10))
    s.append(fillp(blob(462, 785, 34, 44, 22, rot=-15), B))
    s.append(fillp(blob(598, 785, 34, 44, 23, rot=15), B))
    # extras
    if "question" in extras:
        s.append(f'<text x="800" y="250" font-family="{FONT}" font-weight="900" font-size="190" fill="{LINE}">?</text>')
    if "sparkle" in extras:
        s += [star(215, 330, 46), star(860, 250, 38), star(905, 420, 26)]
    if "hearts" in extras:
        s += [heart(640, 650, 30), heart(705, 590, 22), heart(745, 530, 16)]
    if "sweat" in extras:
        s.append(f'<path d="M745 420 Q770 465 745 485 Q720 465 745 420 Z" fill="#9FD3F0" stroke="#4A90B8" stroke-width="5"/>')
    if caption:
        s.append(f'<text x="540" y="1030" font-family="{FONT}" font-weight="900" font-size="64" fill="{LINE}" text-anchor="middle">{caption}</text>')
    vb = "0 0 1080 1080" if not caption else "0 0 1080 1080"
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="1080" viewBox="{vb}"><rect width="1080" height="1080" fill="#FFF6EA"/>' + "".join(s) + "</svg>"


def render(sv, path):
    open(path.replace(".png", ".svg"), "w").write(sv)
    cairosvg.svg2png(bytestring=sv.encode(), write_to=path)


O = os.path.dirname(os.path.abspath(__file__))
render(squirrel("shine", "omega", ("earbuds", "badge")), f"{O}/sq_main.png")
exprs = [
    ("blank", "o", ("earbuds", "question"), "네? 뭐라구요?"),
    ("happy", "grin", ("sparkle",), "넵! 알겠습니다! (모름)"),
    ("side", "omega", ("hearts",), "월급날 언제지…"),
    ("happy", "grin", ("speed",), "6시 땡! 칼퇴"),
]
tiles = []
for i, (e, m, x, c) in enumerate(exprs):
    p = f"{O}/sq_expr{i+1}.png"
    render(squirrel(e, m, x, c), p)
    tiles.append(Image.open(p).resize((540, 540)))
main = Image.open(f"{O}/sq_main.png")
sheet = Image.new("RGB", (2160, 1080), "#FFF6EA")
sheet.paste(main, (0, 0))
for i, t in enumerate(tiles):
    sheet.paste(t, (1080 + (i % 2) * 540, (i // 2) * 540))
sheet.save(f"{O}/sq_sheet.png")
sheet.resize((1080, 540)).save(f"{O}/sq_sheet_preview.png")
print("ok")
