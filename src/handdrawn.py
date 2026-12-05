"""SVG 캐릭터 → 핸드드로잉 질감 래스터 (선 흔들림 + 굵기 변화 + 채색 어긋남 + 종이 질감)"""
import re, io
import numpy as np, cv2, cairosvg
from PIL import Image

INK_KEEP = {"#2b201a", "#3a2a20", "#4e3a2e", "#fff", "#ffffff", "#6b2f33", "#f08a93", "#5a2e2e", "#e2453c"}
INK = (34, 26, 22)


def _outline_behind(svg):
    """cairosvg는 paint-order를 무시해 테두리가 글자를 덮는다 → 테두리 글자를 먼저, 채움 글자를 위에 따로 그린다"""
    def two(m):
        attrs, body = m.group(1), m.group(2)
        top = re.sub(r'\sstroke(-width)?="[^"]*"', "", attrs)
        return f"<text{attrs}>{body}</text><text{top}>{body}</text>"
    return re.sub(r'<text([^>]*\spaint-order="stroke"[^>]*)>(.*?)</text>', two, svg, flags=re.S)


def _png(svg, w, h):
    svg = _outline_behind(svg)
    return np.array(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=w, output_height=h))).convert("RGBA")).astype(np.float32) / 255


MASK = "#0000FF"   # 가림막 색: 선 레이어에서 털·옷 채움을 이 색으로 칠해 뒤쪽 선을 가린 뒤 투명하게 뺀다


def _opaque(tag):
    m = re.search(r'\sopacity="([\d.]+)"', tag)
    return not (m and float(m.group(1)) < 1) and "fill-opacity" not in tag


def split(svg):
    # 선 레이어: 잉크·흰색 채움은 그대로, 나머지 불투명 채움은 가림막 색(뒤쪽 선 가림), 반투명 채움은 제거. 선 1.35배
    def tag_fill(t):
        tag = t.group(0)
        def keep_fill(m):
            c = m.group(1).lower()
            if c in INK_KEEP or c == "none":
                return m.group(0)
            return f'fill="{MASK}"' if _opaque(tag) else 'fill="none"'
        return re.sub(r'fill="(#[0-9A-Fa-f]{3,6}|none)"', keep_fill, tag)
    lines = re.sub(r"<[^<>]+>", tag_fill, svg)
    lines = re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m.group(1))*1.35:.1f}"', lines)
    lines = re.sub(r'stroke="#4E3A2E"', 'stroke="#22201C"', lines)
    lines = lines.replace('fill="#4E3A2E"', 'fill="#22201C"')
    # 채색 레이어: 선 제거
    fills = re.sub(r'stroke-width="[\d.]+"', 'stroke-width="0"', svg)
    return lines, fills


def _unmask(L):
    # 가림막(파랑) 성분을 투명으로 바꾸고, 가장자리에 섞인 파란 기를 걷어낸다
    r, g, b, a = L[..., 0], L[..., 1], L[..., 2], L[..., 3]
    s = np.clip(b - np.maximum(r, g), 0, 1)          # 가림막 비율 (잉크·흰색·분홍·빨강은 0)
    keep = np.clip(1 - s, 1e-4, 1)
    out = L.copy()
    out[..., 2] = np.clip((b - s) / keep, 0, 1)
    out[..., :2] = np.clip(L[..., :2] / keep[..., None], 0, 1)
    out[..., 3] = a * (1 - s)
    return out


def noise_field(h, w, scale, amp, seed):
    rng = np.random.default_rng(seed)
    gh, gw = max(2, h // scale), max(2, w // scale)
    small = rng.standard_normal((gh, gw)).astype(np.float32)
    return cv2.resize(small, (w, h), interpolation=cv2.INTER_CUBIC) * amp


def warp(img, seed, amp=4.0, scale=70):
    h, w = img.shape[:2]
    dx = noise_field(h, w, scale, amp, seed)
    dy = noise_field(h, w, scale, amp, seed + 1)
    dx += noise_field(h, w, 9, amp * 0.18, seed + 2)   # 미세한 거친 가장자리
    dy += noise_field(h, w, 9, amp * 0.18, seed + 3)
    xx, yy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    return cv2.remap(img, xx + dx, yy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def vary_width(a, seed):
    # 선 굵기 들쭉날쭉: 노이즈가 큰 곳만 팽창
    thick = cv2.dilate(a, np.ones((5, 5), np.uint8))
    thin = cv2.erode(a, np.ones((2, 2), np.uint8))
    n = noise_field(*a.shape, 55, 1.0, seed + 7)
    return np.where(n > 0.45, thick, np.where(n < -0.6, thin, a))


_paper = {}


def paper(h, w):
    if (h, w) not in _paper:
        g = noise_field(h, w, 2, 1.0, 99) * 0.5 + noise_field(h, w, 25, 1.0, 98) * 0.5
        _paper[(h, w)] = 1 - 0.035 * (g - g.min()) / (g.max() - g.min())
    return _paper[(h, w)]


def render(svg, out, w=1080, h=1080, seed=0):
    lines_svg, fills_svg = split(svg)
    L = _unmask(_png(lines_svg, w, h))
    F = _png(fills_svg, w, h)
    F = warp(F, seed + 50, amp=3.0, scale=110)            # 채색이 선과 살짝 어긋남
    L = warp(L, seed, amp=4.2, scale=70)                   # 선 흔들림
    a = (L[..., 3] * 255).astype(np.uint8)
    a = vary_width(a, seed).astype(np.float32) / 255
    rgb = F[..., :3] * paper(h, w)[..., None]
    rgb = rgb * (1 - a[..., None]) + L[..., :3] * a[..., None]
    Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8)).save(out)
    return out


# ---- 레이어 렌더 (복원): 캐릭터만 손그림, 나머지 클린 ----
def render_layer(svg, w=1080, h=1920, seed=0):
    lines_svg, fills_svg = split(svg)
    L = _unmask(_png(lines_svg, w, h))
    F = _png(fills_svg, w, h)
    F = warp(F, seed + 50, amp=3.0, scale=110)
    L = warp(L, seed, amp=4.2, scale=70)
    a = (L[..., 3] * 255).astype(np.uint8)
    a = vary_width(a, seed).astype(np.float32) / 255
    fa = F[..., 3]
    rgb = F[..., :3] * fa[..., None] * (1 - a[..., None]) + L[..., :3] * a[..., None]   # premultiplied
    alpha = fa * (1 - a) + a
    return rgb, alpha


def clean(svg, w=1080, h=1920):
    P = _png(svg, w, h)
    return P[..., :3] * P[..., 3:4], P[..., 3]


def composite(layers, out):
    rgb = np.ones_like(layers[0][0])
    for c, a in layers:
        rgb = c + rgb * (1 - a[..., None])
    Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8)).save(out)
    return out
