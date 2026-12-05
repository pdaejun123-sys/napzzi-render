"""넵쮜 예능 자막 v2 — Remotion captions 아이디어를 파이썬 엔진으로 이식
1) 단어별 팝인  2) 키워드 색·크기 강조  3) 충격 대사 흔들림  4) 읽기 속도 기반 노출 시간
"""
import math, os
from PIL import ImageFont

FONT = "Jua"
DARK = "#22201C"
_fonts = {}


def _font(size):
    if size not in _fonts:
        _fonts[size] = ImageFont.truetype(os.path.expanduser("~/.fonts/Jua-Regular.ttf"), size)
    return _fonts[size]


def width(text, size):
    return _font(int(size)).getlength(text)


def pop(t, t0, dur=0.28):
    p = (t - t0) / dur
    if p < 0:
        return 0.0
    if p >= 1:
        return 1.0
    return (p / 0.35) * 1.2 if p < 0.35 else 1 + 0.2 * math.cos((p - 0.35) / 0.65 * math.pi / 2) ** 2


def hold(text):
    """읽기 속도 기반 노출 시간(초): 한글 약 13자/초 + 여유 0.6초, 1.0~3.2초"""
    n = len(text.replace(" ", ""))
    return max(1.0, min(3.2, 0.6 + n / 13))


def _layers(text, size, color, anchor="middle", x=0):
    c = f'x="{x:.0f}" font-family="{FONT}" font-size="{size:.0f}" text-anchor="{anchor}" stroke-linejoin="round"'
    return (f'<text {c} fill="{DARK}" stroke="{DARK}" stroke-width="{size*0.28:.0f}">{text}</text>'
            f'<text {c} fill="{color}" stroke="#FFFFFF" stroke-width="{size*0.09:.0f}">{text}</text>'
            f'<text {c} fill="{color}">{text}</text>')


def _out(t, t0, text, until):
    """until=None 이면 계속 표시, 'auto' 면 hold() 후 쏙 사라짐"""
    if until is None:
        return 1.0
    end = t0 + hold(text) if until == "auto" else until
    p = (t - end) / 0.15
    return 1.0 if p <= 0 else max(0.0, 1 - p)


def sub(t, t0, text, x, y, size=80, color="#FFFFFF", rot=0.0, until=None, shake=0.0):
    """기본 자막 (팝인). shake>0 이면 충격 흔들림"""
    s = pop(t, t0) * _out(t, t0, text, until)
    if s <= 0:
        return ""
    dx = dy = dr = 0.0
    if shake:
        k = t * 47
        dx, dy = math.sin(k) * shake, math.cos(k * 1.3) * shake * 0.6
        dr = math.sin(k * 0.7) * shake * 0.25
    return (f'<g transform="translate({x+dx:.1f} {y+dy:.1f}) rotate({rot+dr:.2f}) scale({s:.3f})">'
            + _layers(text, size, color) + '</g>')


def words(t, t0, text, x, y, size=80, color="#FFFFFF", rot=0.0, step=0.11, hl=None, until=None, gap=0.28):
    """단어별 팝인. hl={단어: (색, 배율)} 키워드는 크게·다른 색 + 살짝 늦게 강조 펀치"""
    hl = hl or {}
    ws = text.split(" ")
    sizes = [size * hl[w][1] if w in hl else size for w in ws]
    widths = [width(w, sz) for w, sz in zip(ws, sizes)]
    total = sum(widths) + gap * size * (len(ws) - 1)
    out_s = _out(t, t0, text, until)
    if out_s <= 0:
        return ""
    cx = -total / 2
    parts = []
    for i, (w, sz, wd) in enumerate(zip(ws, sizes, widths)):
        ti = t0 + i * step + (0.06 if w in hl else 0)
        s = pop(t, ti, 0.32 if w in hl else 0.24)
        if s > 0:
            col = hl[w][0] if w in hl else color
            mx = cx + wd / 2
            tilt = (-4 if i % 2 else 3) if w in hl else 0
            parts.append(f'<g transform="translate({mx:.1f} {(sz - size) * 0.3:.1f}) rotate({tilt}) scale({s:.3f})">'
                         + _layers(w, sz, col) + '</g>')
        cx += wd + gap * size
    if not parts:
        return ""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({out_s:.3f})">' + "".join(parts) + '</g>'
