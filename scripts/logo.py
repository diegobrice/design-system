"""
Brais logo generator.

Converts Bricolage Grotesque ExtraBold (800) letters into vector outlines and
assembles every version of the logo as Figma-ready SVG.

Used by build.py (requires fonttools). On import it builds every SVG in memory
(FILES); build() writes them to dist/logos, dist/favicons and docs/img.

All internal measurements are in font units (1000 = 1 em).
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

HERE = Path(__file__).parent
FILES = {}

# ---------- Brand colors ----------
BLUE, YELLOW, NAVY, WHITE, FOG = "#1F3BFF", "#F5E100", "#0A1433", "#FFFFFF", "#E6EAF2"

# ---------- Fonts ----------
BRIC = TTFont(HERE / "fonts/bricolage-800.ttf")
DMS = TTFont(HERE / "fonts/dmsans-500.ttf")

# ---------- Construction parameters ----------
TRACK = -18          # overall tracking
TRACK_AI = -8        # tracking between "a" and "i" inside the bubble
GAP = 46             # space between the outer letters and the bubble
PAD_X = 64           # horizontal inner padding of the bubble
B_TOP = 826          # top edge of the bubble (above the baseline)
B_BOTTOM = -118      # bottom edge of the bubble (below the baseline)
RADIUS = 210         # corner radius of the bubble
TAIL_W = 176         # width of the tail base
TAIL_H = 170         # height of the tail
X_UNIT = 660         # construction "X" = height of the B (cap height)

CANVAS_TOP = B_TOP   # the top edge of the SVG matches the bubble


def glyph(font, ch):
    gs = font.getGlyphSet()
    name = font.getBestCmap()[ord(ch)]
    return gs, gs[name]


def glyph_path(font, ch, x, baseline_svg, scale=1.0):
    """SVG outline of a letter with its origin at (x, baseline) in SVG coordinates."""
    gs, g = glyph(font, ch)
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    g.draw(TransformPen(pen, (scale, 0, 0, -scale, x, baseline_svg)))
    return pen.getCommands()


def bounds(font, ch):
    gs, g = glyph(font, ch)
    bp = BoundsPen(gs)
    g.draw(bp)
    return bp.bounds, g.width


def bubble_path(L, R, T, Bt, r=RADIUS, tw=TAIL_W, th=TAIL_H):
    """Chat bubble as a single outline (rounded rectangle + tail at the bottom left)."""
    tx = L + r
    return (f"M{L + r:.1f} {T:.1f}H{R - r:.1f}A{r} {r} 0 0 1 {R:.1f} {T + r:.1f}"
            f"V{Bt - r:.1f}A{r} {r} 0 0 1 {R - r:.1f} {Bt:.1f}"
            f"H{tx + tw:.1f}L{tx:.1f} {Bt + th:.1f}V{Bt:.1f}"
            f"H{L + r:.1f}A{r} {r} 0 0 1 {L:.1f} {Bt - r:.1f}"
            f"V{T + r:.1f}A{r} {r} 0 0 1 {L + r:.1f} {T:.1f}Z")


def layout():
    """Positions of each letter and of the bubble (SVG coordinates, y pointing down)."""
    base = CANVAS_TOP                     # baseline in SVG coordinates
    (bx0, _, _, _), bw = bounds(BRIC, "B")
    pen = -bx0                            # the B touches the left edge
    pos = {"B": pen}
    pen += bw + TRACK
    pos["r"] = pen
    (_, _, rx1, _), _ = bounds(BRIC, "r")
    L = pen + rx1 + GAP                   # left edge of the bubble
    (ax0, _, _, _), aw = bounds(BRIC, "a")
    pos["a"] = L + PAD_X - ax0
    pos["i"] = pos["a"] + aw + TRACK_AI
    (_, _, ix1, _), _ = bounds(BRIC, "i")
    R = pos["i"] + ix1 + PAD_X            # right edge of the bubble
    (sx0, _, sx1, _), _ = bounds(BRIC, "s")
    pos["s"] = R + GAP - sx0
    width = pos["s"] + sx1
    T, Bt = base - B_TOP, base - B_BOTTOM
    height = Bt + TAIL_H
    return dict(base=base, pos=pos, L=L, R=R, T=T, Bt=Bt, W=width, H=height)


LY = layout()


def wordmark_parts(letters, bubble, ai, knockout=False, dx=0.0, dy=0.0, s=1.0):
    """Returns the SVG elements of the logo (without the <svg> tag)."""
    p, b = LY["pos"], LY["base"]
    tf = f' transform="translate({dx:.1f} {dy:.1f}) scale({s})"' if (dx or dy or s != 1) else ""
    outer = "".join(glyph_path(BRIC, c, p[c], b) for c in "Brs")
    bub = bubble_path(LY["L"], LY["R"], LY["T"], LY["Bt"])
    inner = glyph_path(BRIC, "a", p["a"], b) + glyph_path(BRIC, "i", p["i"], b)
    if knockout:   # single ink: the "ai" is knocked out of the bubble
        return (f'<g{tf}><path fill="{letters}" d="{outer}"/>'
                f'<path fill="{bubble}" fill-rule="evenodd" d="{bub}{inner}"/></g>')
    return (f'<g{tf}><path fill="{letters}" d="{outer}"/>'
            f'<path fill="{bubble}" d="{bub}"/><path fill="{ai}" d="{inner}"/></g>')


def iso_parts(bubble, ai, knockout=False, dx=0.0, dy=0.0, s=1.0):
    """Isotype: just the bubble with the "ai" (unused, kept in case it returns)."""
    p, b = LY["pos"], LY["base"]
    ox = -LY["L"]
    bub = bubble_path(0, LY["R"] - LY["L"], LY["T"], LY["Bt"])
    inner = glyph_path(BRIC, "a", p["a"] + ox, b) + glyph_path(BRIC, "i", p["i"] + ox, b)
    tf = f' transform="translate({dx:.1f} {dy:.1f}) scale({s})"'
    if knockout:
        return f'<g{tf}><path fill="{bubble}" fill-rule="evenodd" d="{bub}{inner}"/></g>'
    return f'<g{tf}><path fill="{bubble}" d="{bub}"/><path fill="{ai}" d="{inner}"/></g>'


ISO_W, ISO_H = LY["R"] - LY["L"], LY["H"]


def text_path(font, text, x, baseline, size):
    """Plain text (no kerning) converted to outlines. size = size in SVG units."""
    k = size / font["head"].unitsPerEm
    gs = font.getGlyphSet()
    cmap = font.getBestCmap()
    d, pen_x = "", x
    for ch in text:
        g = gs[cmap[ord(ch)]]
        sp = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        g.draw(TransformPen(sp, (k, 0, 0, -k, pen_x, baseline)))
        d += sp.getCommands()
        pen_x += g.width * k
    return d, pen_x - x


def svg(w, h, body, title, bg=None, rx=0):
    rect = f'<rect width="{w:.0f}" height="{h:.0f}" rx="{rx:.0f}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" '
            f'width="{w / 4:.0f}" height="{h / 4:.0f}" role="img" aria-label="{title}">'
            f"<title>{title}</title>{rect}{body}</svg>\n")


def save(name, content):
    FILES[name] = content


W, H = LY["W"], LY["H"]

# ---------- 1. Main logo (horizontal) ----------
save("logo-color.svg", svg(W, H, wordmark_parts(NAVY, BLUE, WHITE), "Brais"))
save("logo-negative.svg", svg(W, H, wordmark_parts(WHITE, YELLOW, NAVY), "Brais"))
save("logo-mono-night.svg", svg(W, H, wordmark_parts(NAVY, NAVY, None, knockout=True), "Brais"))
save("logo-mono-white.svg", svg(W, H, wordmark_parts(WHITE, WHITE, None, knockout=True), "Brais"))

# ---------- 2. Logo with tagline (stacked, centered) ----------
# The tagline text is brand content and stays in Spanish.
# The slogan "Tecnología que se entiende." was retired on 2026-12-03; only the descriptor remains.
TAG = "Páginas webs y automatizaciones para tu negocio"
TAG_LINES = ["Páginas webs y automatizaciones", "para tu negocio"]   # two lines so it reads at small sizes
_widths = [text_path(DMS, ln, 0, 0, 1000)[1] for ln in TAG_LINES]
tag_size = 1000 * (W * 0.94) / max(_widths)
tag_gap = 150
tag_lead = tag_size * 1.22
tag_base = H + tag_gap + tag_size * 0.72


def with_tagline(letters, bubble, ai, tag_color):
    d = ""
    for i, (ln, w) in enumerate(zip(TAG_LINES, _widths)):
        d += text_path(DMS, ln, (W - w * tag_size / 1000) / 2, tag_base + i * tag_lead, tag_size)[0]
    return wordmark_parts(letters, bubble, ai) + f'<path fill="{tag_color}" d="{d}"/>'


HT = tag_base + (len(TAG_LINES) - 1) * tag_lead + tag_size * 0.24
save("logo-tagline-color.svg", svg(W, HT, with_tagline(NAVY, BLUE, WHITE, NAVY), f"Brais · {TAG}"))
save("logo-tagline-negative.svg", svg(W, HT, with_tagline(WHITE, YELLOW, NAVY, WHITE), f"Brais · {TAG}"))

# ---------- 3. No isotype (decision of 2026-12-03) ----------
# For now the brand has NO isotype: the negative logo is the main version and
# also the avatar, favicon and app icon. iso_parts() is kept only in case the
# isotype returns.

# The logo is centered on the bubble and letters; the tail hangs below.
BODY_H = LY["Bt"]


def centered_logo(canvas, ratio, bg, rx=0, letters=WHITE, bubble=YELLOW, ai=NAVY):
    """Logo (negative by default) centered on a square canvas. ratio = logo width / canvas."""
    s = canvas * ratio / W
    dx = (canvas - W * s) / 2
    dy = (canvas - BODY_H * s) / 2
    return svg(canvas, canvas, wordmark_parts(letters, bubble, ai, dx=dx, dy=dy, s=s), "Brais", bg=bg, rx=rx)


# ---------- 4. Avatar, favicon and app icon: negative logo on blue ----------
save("avatar.svg", centered_logo(1080, 0.74, BLUE))
save("favicon.svg", centered_logo(512, 0.90, BLUE, rx=512 * 0.22))
save("app-icon.svg", centered_logo(1024, 0.80, BLUE))

# Plate: the negative logo on a blue rectangle, for light surfaces
# (email signature, document headers) without switching to the color version.
PL = X_UNIT / 2                       # margin = clear space (½ X)
PW, PH = W + 2 * PL, BODY_H + TAIL_H + 2 * PL
save("logo-negative-plate.svg",
     svg(PW, PH, wordmark_parts(WHITE, YELLOW, NAVY, dx=PL, dy=PL), "Brais", bg=BLUE, rx=PH * 0.16))


# ---------- 5. Construction and clear space ----------
M = X_UNIT / 2               # clear space = ½ X
PAD = M + 260
CW, CH = W + PAD * 2, H + PAD * 2
grid = "".join(f'<line x1="{x:.0f}" y1="0" x2="{x:.0f}" y2="{CH:.0f}"/>' for x in range(0, int(CW), 110)) + \
       "".join(f'<line x1="0" y1="{y:.0f}" x2="{CW:.0f}" y2="{y:.0f}"/>' for y in range(0, int(CH), 110))
b = LY["base"] + PAD
body = (
    f'<rect width="{CW:.0f}" height="{CH:.0f}" fill="#fff"/>'
    f'<g stroke="#E6EAF2" stroke-width="3">{grid}</g>'
    f'<rect x="{PAD - M:.0f}" y="{PAD - M:.0f}" width="{W + 2 * M:.0f}" height="{H + 2 * M:.0f}" fill="#E3E8FF" opacity=".55"/>'
    f'<rect x="{PAD:.0f}" y="{PAD:.0f}" width="{W:.0f}" height="{H:.0f}" fill="#fff"/>'
    f'<rect x="{PAD - M:.0f}" y="{PAD - M:.0f}" width="{W + 2 * M:.0f}" height="{H + 2 * M:.0f}" fill="none" stroke="{BLUE}" stroke-width="6" stroke-dasharray="28 18"/>'
    + wordmark_parts(NAVY, BLUE, WHITE, dx=PAD, dy=PAD)
    # guides: baseline, cap height, x-height
    + f'<g stroke="#FF3B6B" stroke-width="4" stroke-dasharray="14 10" opacity=".8">'
      f'<line x1="{PAD - M:.0f}" y1="{b:.0f}" x2="{PAD + W + M:.0f}" y2="{b:.0f}"/>'
      f'<line x1="{PAD - M:.0f}" y1="{b - 660:.0f}" x2="{PAD + W + M:.0f}" y2="{b - 660:.0f}"/>'
      f'<line x1="{PAD - M:.0f}" y1="{b - 528:.0f}" x2="{PAD + W + M:.0f}" y2="{b - 528:.0f}"/></g>'
    # X dimension (height of the B)
    + f'<g stroke="{NAVY}" stroke-width="6"><line x1="{PAD - 120:.0f}" y1="{b - 660:.0f}" x2="{PAD - 120:.0f}" y2="{b:.0f}"/>'
      f'<line x1="{PAD - 150:.0f}" y1="{b - 660:.0f}" x2="{PAD - 90:.0f}" y2="{b - 660:.0f}"/>'
      f'<line x1="{PAD - 150:.0f}" y1="{b:.0f}" x2="{PAD - 90:.0f}" y2="{b:.0f}"/></g>'
    + f'<text x="{PAD - 175:.0f}" y="{b - 300:.0f}" font-family="DM Sans, sans-serif" font-weight="700" font-size="90" fill="{NAVY}" text-anchor="end">X</text>'
    # ½X squares in the corners
    + "".join(f'<rect x="{x:.0f}" y="{y:.0f}" width="{M:.0f}" height="{M:.0f}" fill="{YELLOW}" stroke="{NAVY}" stroke-width="4"/>'
              f'<text x="{x + M / 2:.0f}" y="{y + M / 2 + 30:.0f}" font-family="DM Sans, sans-serif" font-weight="700" font-size="80" fill="{NAVY}" text-anchor="middle">½X</text>'
              for x, y in [(PAD - M, PAD - M), (PAD + W, PAD - M), (PAD - M, PAD + H), (PAD + W, PAD + H)])
)
save("construction.svg", svg(CW, CH, body, "Brais logo construction and clear space"))

# ---------- 6. Incorrect-use examples (docs only) ----------
save("misuse-yellow-on-white.svg", svg(W, H, wordmark_parts(NAVY, YELLOW, NAVY), "Incorrect use"))
save("misuse-no-bubble.svg", svg(W, H, f'<path fill="{NAVY}" d="{"".join(glyph_path(BRIC, c, LY["pos"][c], LY["base"]) for c in "Brais")}"/>', "Incorrect use"))
save("misuse-colors.svg", svg(W, H, wordmark_parts("#E0442B", "#13A35B", "#FFFFFF"), "Incorrect use"))


FAVICONS = {"favicon.svg"}
DOCS = {"construction.svg", "misuse-yellow-on-white.svg", "misuse-no-bubble.svg", "misuse-colors.svg"}


def build(dist, docs):
    for name, content in FILES.items():
        folder = docs if name in DOCS else dist / ("favicons" if name in FAVICONS else "logos")
        folder.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(content, encoding="utf-8")
    print(f"✓ logo · {len(FILES)} SVG · {W:.0f} × {H:.0f} u · X = {X_UNIT} u")
