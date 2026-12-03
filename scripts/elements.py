"""Brais graphic elements as SVG.

Used by tokens.py (icon sprite) and build.py; not meant to run on its own.

Everything is drawn in code so it stays vector, editable in Figma and consistent:
icons (48 px grid, 3 px stroke), spark, bubble, shapes, icon patterns,
annotations and concept illustrations. Colors come from the palette in color.py.

Text drawn inside the artwork (object mockups, notifications) stays in Spanish:
it is brand content for a Spanish-speaking audience, not code.
"""
import math
import random

BLUE, YELLOW, NIGHT, MIST, WHITE = "#1F3BFF", "#F5E100", "#0A1433", "#E6EAF2", "#FFFFFF"
BLUE_100, BLUE_200, BLUE_500, YELLOW_500 = "#E0EAFF", "#C3D6FF", "#3362FF", "#E9CA0D"


def fmt(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


# ---------------------------------------------------------------------------
# Base shapes
# ---------------------------------------------------------------------------
def spark_path(cx, cy, r, waist=0.17):
    """Four-point spark with concave sides (the brand signature)."""
    w = r * waist
    pts = [(0, -r), (w, -w), (r, 0), (w, w), (0, r), (-w, w), (-r, 0), (-w, -w)]
    p = [(cx + x, cy + y) for x, y in pts]
    d = f"M{fmt(p[0][0])} {fmt(p[0][1])}"
    for i in range(0, 8, 2):
        c, e = p[i + 1], p[(i + 2) % 8]
        d += f"Q{fmt(c[0])} {fmt(c[1])} {fmt(e[0])} {fmt(e[1])}"
    return d + "Z"


def bubble_path(x, y, w, h, r=None):
    """Logo bubble: rounded rectangle + tail at the bottom left.
    Proportions taken from the former isotype (radius ≈ 0.245 of the width; tail ≈ 0.84 r base, 0.81 r height)."""
    r = r if r is not None else min(w, h) * 0.245
    tb, th = 0.84 * r, 0.81 * r
    x1, y1 = x + w, y + h
    return (f"M{fmt(x + r)} {fmt(y)}H{fmt(x1 - r)}A{fmt(r)} {fmt(r)} 0 0 1 {fmt(x1)} {fmt(y + r)}"
            f"V{fmt(y1 - r)}A{fmt(r)} {fmt(r)} 0 0 1 {fmt(x1 - r)} {fmt(y1)}"
            f"H{fmt(x + r + tb)}L{fmt(x + r)} {fmt(y1 + th)}V{fmt(y1)}"
            f"A{fmt(r)} {fmt(r)} 0 0 1 {fmt(x)} {fmt(y1 - r)}V{fmt(y + r)}A{fmt(r)} {fmt(r)} 0 0 1 {fmt(x + r)} {fmt(y)}Z")


def blob_path(cx, cy, r, seed, n=8, var=0.15):
    """Soft organic shape (closed Catmull-Rom curve → Bézier)."""
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.12, 0.12)
        rr = r * (1 + rnd.uniform(-var, var))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d = f"M{fmt(pts[0][0])} {fmt(pts[0][1])}"
    for i in range(n):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f"C{fmt(c1[0])} {fmt(c1[1])} {fmt(c2[0])} {fmt(c2[1])} {fmt(p2[0])} {fmt(p2[1])}"
    return d + "Z"


def star_path(cx, cy, ro, ri, n=5):
    pts = []
    for i in range(2 * n):
        r = ro if i % 2 == 0 else ri
        a = -math.pi / 2 + i * math.pi / n
        pts.append(f"{fmt(cx + r * math.cos(a))} {fmt(cy + r * math.sin(a))}")
    return "M" + "L".join(pts) + "Z"


# ---------------------------------------------------------------------------
# Icons · 48×48 grid, live area 5–43, stroke 3, round caps
#  s  = stroke only · sa = stroke + accent fill (duotone)
#  a  = accent fill only (duotone) · f = fill in the stroke color
# ---------------------------------------------------------------------------
ICONS = {
    "web": ("Web page", [
        ("a", '<rect x="11" y="22" width="14" height="12" rx="3"/>'),
        ("s", '<rect x="6" y="9" width="36" height="30" rx="6"/>'),
        ("s", '<path d="M6 17h36M30 24h6M30 30h6"/>'),
        ("f", '<circle cx="11.5" cy="13" r="1.6"/><circle cx="16.5" cy="13" r="1.6"/>')]),
    "app": ("App / phone", [
        ("a", '<rect x="18" y="11" width="12" height="12" rx="3"/>'),
        ("s", '<rect x="13" y="5" width="22" height="38" rx="6"/>'),
        ("s", '<path d="M21 37h6M18 29h12"/>')]),
    "laptop": ("Laptop", [
        ("a", '<rect x="14" y="14" width="10" height="8.5" rx="2"/>'),
        ("s", '<rect x="9" y="9" width="30" height="22" rx="4"/>'),
        ("s", '<path d="M5 36h38l-2.5 4.5h-33z"/>')]),
    "tablet": ("Tablet", [
        ("a", '<rect x="14" y="11" width="20" height="12" rx="2.5"/>'),
        ("s", '<rect x="8" y="5" width="32" height="38" rx="6"/>'),
        ("s", '<path d="M14 29.5h20M14 35.5h12"/>')]),
    "code": ("Code", [
        ("s", '<path d="M15 14 6 24l9 10M33 14l9 10-9 10"/>'),
        ("sa", '<path d="M27.5 9 20.5 39"/>')]),
    "automation": ("Automation", [
        ("s", '<path d="M38 18A15 15 0 0 0 11.5 15M10 30A15 15 0 0 0 36.5 33"/>'),
        ("s", '<path d="M11 8v7.5h7.5M37 40v-7.5h-7.5"/>'),
        ("sa", '<path d="M26 15.5 18.5 26h6.5l-2 7.5 7.5-10.5H24z"/>')]),
    "flow": ("Flow / process", [
        ("sa", '<rect x="5" y="17.5" width="13" height="13" rx="4"/>'),
        ("s", '<rect x="30" y="5" width="13" height="13" rx="4"/><rect x="30" y="30" width="13" height="13" rx="4"/>'),
        ("s", '<path d="M18 24h6M24 11.5v25M24 11.5h6M24 36.5h6"/>')]),
    "ai": ("AI", [
        ("sa", f'<path d="{spark_path(21, 26, 16)}"/>'),
        ("s", f'<path d="{spark_path(38, 10, 5.5, 0.12)}"/>')]),
    "bot": ("Bot / chatbot", [
        ("s", '<path d="M24 9.5V14M5.5 23v8M42.5 23v8"/>'),
        ("f", '<circle cx="24" cy="7" r="2.8"/>'),
        ("sa", '<rect x="9.5" y="14" width="29" height="26" rx="8.5"/>'),
        ("s", '<rect x="15" y="21" width="18" height="11.5" rx="5.75"/>'),
        ("f", '<circle cx="20.5" cy="26.75" r="1.9"/><circle cx="27.5" cy="26.75" r="1.9"/>')]),
    "chat": ("Chat / WhatsApp", [
        ("sa", f'<path d="{bubble_path(6, 7, 36, 26, 9)}"/>'),
        ("f", '<circle cx="16" cy="20" r="2.2"/><circle cx="24" cy="20" r="2.2"/><circle cx="32" cy="20" r="2.2"/>')]),
    "reply": ("Automatic reply", [
        ("sa", f'<path d="{bubble_path(6, 7, 36, 26, 9)}"/>'),
        ("f", '<path d="M27 11.5 18 22.5h6.5l-2.5 7 9-11h-6.5z"/>')]),
    "notification": ("Notification", [
        ("s", '<path d="M24 6.5V10M12 33V22a12 12 0 0 1 24 0v11l3 4.5H9zM20 41.5a4 4 0 0 0 8 0"/>'),
        ("sa", '<circle cx="38" cy="8.5" r="4.5"/>')]),
    "search": ("Google search", [
        ("sa", '<circle cx="21" cy="21" r="13"/>'),
        ("s", '<path d="m31 31 11 11M15 21a6 6 0 0 1 6-6"/>')]),
    "store": ("Business / store", [
        ("s", '<path d="M10.5 23v17h27V23M20 40v-9h8v9"/>'),
        ("sa", '<path d="M8 18 12 8h24l4 10a5.33 5 0 0 1-10.67 0 5.33 5 0 0 1-10.66 0A5.33 5 0 0 1 8 18z"/>')]),
    "sales": ("More sales", [
        ("a", '<path d="M14 33.5 22 24.5l6 5 10-12V40H14z"/>'),
        ("s", '<path d="M8 7v33h33"/>'),
        ("s", '<path d="m14 33.5 8-9 6 5 10.5-12.5"/>'),
        ("s", '<path d="M32.5 16.5h6.5V23"/>')]),
    "reports": ("Reports", [
        ("s", '<rect x="9" y="25" width="7.5" height="14" rx="2"/><rect x="20.25" y="17" width="7.5" height="22" rx="2"/>'),
        ("sa", '<rect x="31.5" y="8" width="7.5" height="31" rx="2"/>'),
        ("s", '<path d="M5 43h38"/>')]),
    "customers": ("Customers", [
        ("sa", '<circle cx="18" cy="16" r="7"/>'),
        ("s", '<path d="M5.5 40c0-7.5 5.5-12 12.5-12s12.5 4.5 12.5 12"/>'),
        ("s", '<path d="M31 9.5a6.5 6.5 0 0 1 0 13M35 28c4.5 1.2 7.5 5.4 7.5 12"/>')]),
    "time": ("Time saved", [
        ("sa", '<circle cx="24" cy="24" r="18"/>'),
        ("s", '<path d="M24 13v11l7.5 5"/>')]),
    "money": ("Price / payments", [
        ("s", '<rect x="5" y="12" width="38" height="24" rx="5"/>'),
        ("sa", '<circle cx="24" cy="24" r="5.5"/>'),
        ("f", '<circle cx="11.5" cy="24" r="1.8"/><circle cx="36.5" cy="24" r="1.8"/>')]),
    "card": ("Card payment", [
        ("sa", '<rect x="5" y="10" width="38" height="28" rx="5"/>'),
        ("s", '<path d="M5 18.5h38M11 30h9"/>')]),
    "mail": ("Email", [
        ("sa", '<rect x="6" y="10" width="36" height="28" rx="5"/>'),
        ("s", '<path d="m8.5 14 15.5 12 15.5-12"/>')]),
    "calendar": ("Bookings / schedule", [
        ("a", '<rect x="15" y="25" width="9" height="9" rx="2"/>'),
        ("s", '<rect x="7" y="10" width="34" height="31" rx="6"/>'),
        ("s", '<path d="M7 18.5h34M16 6v8M32 6v8"/>')]),
    "appointment": ("Confirmed appointment", [
        ("a", '<path d="M7 18.5V16a6 6 0 0 1 6-6h22a6 6 0 0 1 6 6v2.5z"/>'),
        ("s", '<rect x="7" y="10" width="34" height="31" rx="6"/>'),
        ("s", '<path d="M7 18.5h34M16 6v8M32 6v8M17.5 29.5l4.5 4.5 9-9"/>')]),
    "location": ("Location / Maps", [
        ("sa", '<path d="M24 43s14-12.4 14-24a14 14 0 0 0-28 0c0 11.6 14 24 14 24z"/>'),
        ("s", '<circle cx="24" cy="19" r="5"/>')]),
    "document": ("Quote / document", [
        ("sa", '<path d="M12 5h16l10 10v24a4 4 0 0 1-4 4H12a4 4 0 0 1-4-4V9a4 4 0 0 1 4-4z"/>'),
        ("s", '<path d="M28 5v10h10M15 25h17M15 32h11"/>')]),
    "security": ("Security", [
        ("sa", '<path d="M24 5l16 6v11c0 10.5-7 17.5-16 21-9-3.5-16-10.5-16-21V11z"/>'),
        ("s", '<path d="m17 24 5 5 9-10"/>')]),
    "support": ("Support", [
        ("s", '<path d="M9 28v-4a15 15 0 0 1 30 0v4"/>'),
        ("sa", '<rect x="6" y="26" width="9" height="13" rx="3.5"/><rect x="33" y="26" width="9" height="13" rx="3.5"/>'),
        ("s", '<path d="M37.5 39c0 3.5-3.5 4.5-9.5 4.5"/>')]),
    "idea": ("Idea", [
        ("sa", '<path d="M24 5a13 13 0 0 0-7.6 23.6c1.3 1 2.1 2.5 2.1 4.1V34h11v-1.3c0-1.6.8-3.1 2.1-4.1A13 13 0 0 0 24 5z"/>'),
        ("s", '<path d="M19 39.5h10M21 44h6"/>')]),
    "review": ("Reviews", [
        ("sa", f'<path d="{star_path(24, 25.5, 19, 8.5)}"/>')]),
    "cart": ("Online store", [
        ("a", '<path d="M14.5 15H42l-5 15H17.5z"/>'),
        ("s", '<path d="M5 8h6l5.5 22H37l5-15H13"/>'),
        ("s", '<circle cx="19.5" cy="38.5" r="3"/><circle cx="34" cy="38.5" r="3"/>')]),
    "check": ("Done", [
        ("sa", '<circle cx="24" cy="24" r="18"/>'),
        ("s", '<path d="m15.5 24.5 6 6 11-12"/>')]),
    "click": ("Click", [
        ("sa", '<path d="M17 15v24l6.5-6 4.5 10 5-2.2-4.5-10H37z"/>'),
        ("s", '<path d="M11.5 9.5 8 6M10 17H5.5M18 9.5V5"/>')]),
    "arrow": ("Next", [
        ("s", '<path d="M8 24h30M28 14l10 10-10 10"/>')]),
}

ICON_ORDER = list(ICONS)


def icon_svg(key, variant="duotone", size=48, stroke=None, accent=None, standalone=True):
    stroke = stroke or (WHITE if variant == "negative" else NIGHT)
    accent = accent or YELLOW
    duo = variant in ("duotone", "negative")
    sa = f'fill="none" stroke="{stroke}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"'
    out = []
    for kind, el in ICONS[key][1]:
        if kind == "a":
            if duo:
                out.append(el.replace("/>", f' fill="{accent}"/>'))
        elif kind == "sa":
            fill = accent if duo else "none"
            out.append(el.replace("/>", f' fill="{fill}" stroke="{stroke}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'))
        elif kind == "s":
            out.append(el.replace("/>", f" {sa}/>"))
        elif kind == "f":
            out.append(el.replace("/>", f' fill="{stroke}"/>'))
    body = "".join(out)
    if not standalone:
        return body
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 48 48">'
            f'<title>{ICONS[key][0]}</title>{body}</svg>')


# ---------------------------------------------------------------------------
# Spark, bubble, shapes
# ---------------------------------------------------------------------------
def spark_svg(color=YELLOW, size=200):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 200 200">'
            f'<path d="{spark_path(100, 100, 92)}" fill="{color}" stroke="{color}" stroke-width="10" stroke-linejoin="round"/></svg>')


def bubble_svg(fill=BLUE, w=600, h=360):
    r = min(w, h) * 0.245
    H = h + 0.81 * r + 4
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{fmt(H)}" viewBox="0 0 {w} {fmt(H)}">'
            f'<path d="{bubble_path(0, 0, w, h)}" fill="{fill}"/></svg>')


BLOB_SEEDS = [3, 11, 21, 34, 58, 91]


def blob_svg(seed, color, size=300):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 300 300">'
            f'<path d="{blob_path(150, 150, 118, seed)}" fill="{color}"/></svg>')


# ---------------------------------------------------------------------------
# Icon patterns (minimal): filled silhouettes only, no strokes,
# no spark or waves. 48 grid per icon; holes drawn in the background color.
# 360×240 tile on an offset grid: each of the 6 icons appears once.
# ---------------------------------------------------------------------------
def _rr(x, y, w, h, r):
    return (f"M{fmt(x + r)} {fmt(y)}H{fmt(x + w - r)}A{fmt(r)} {fmt(r)} 0 0 1 {fmt(x + w)} {fmt(y + r)}"
            f"V{fmt(y + h - r)}A{fmt(r)} {fmt(r)} 0 0 1 {fmt(x + w - r)} {fmt(y + h)}H{fmt(x + r)}"
            f"A{fmt(r)} {fmt(r)} 0 0 1 {fmt(x)} {fmt(y + h - r)}V{fmt(y + r)}A{fmt(r)} {fmt(r)} 0 0 1 {fmt(x + r)} {fmt(y)}Z")


def _dot(cx, cy, r):
    return f"M{fmt(cx - r)} {fmt(cy)}a{fmt(r)} {fmt(r)} 0 1 0 {fmt(2 * r)} 0a{fmt(r)} {fmt(r)} 0 1 0 {fmt(-2 * r)} 0Z"


GLYPHS = {  # layers: "f" = icon color, "h" = hole (background color)
    "bot": [("f", _rr(4, 22, 5, 11, 2.5) + _rr(39, 22, 5, 11, 2.5) + _rr(22.5, 8, 3, 8, 1.5) + _dot(24, 7, 3.5)
             + _rr(8, 14, 32, 27, 9)), ("h", _rr(13, 21, 22, 13, 6.5)),
            ("f", _dot(19.5, 27.5, 2.6) + _dot(28.5, 27.5, 2.6))],
    "chat": [("f", bubble_path(6, 8, 36, 26, 9)), ("h", _dot(16, 21, 2.6) + _dot(24, 21, 2.6) + _dot(32, 21, 2.6))],
    "laptop": [("f", _rr(9, 9, 30, 22, 4) + _rr(4, 33, 40, 6, 3)), ("h", _rr(12.5, 12.5, 23, 15, 1.5))],
    "phone": [("f", _rr(14, 4, 20, 40, 6)), ("h", _rr(17, 10, 14, 26, 2))],
    "browser": [("f", _rr(5, 9, 38, 31, 6)), ("h", _rr(8.5, 17, 31, 19.5, 2) + _dot(11.5, 13, 1.6) + _dot(16.5, 13, 1.6))],
    "calendar": [("f", _rr(14, 5, 4, 9, 2) + _rr(30, 5, 4, 9, 2) + _rr(7, 10, 34, 32, 6)),
                   ("h", _rr(10.5, 18, 27, 20.5, 2)), ("f", _rr(15, 23, 7, 7, 2))],
}
GLYPH_SLOTS = [  # (x, y) center of each icon in the 360×240 tile
    ("bot", 60, 60), ("laptop", 180, 60), ("chat", 300, 60),
    ("phone", 0, 180), ("calendar", 120, 180), ("browser", 240, 180),
]
ICON_PATTERNS = {
    "blue": {"bg": BLUE, "fg": BLUE_500},
    "mist": {"bg": MIST, "fg": "#D2D8E3"},
    "night": {"bg": NIGHT, "fg": "#1A2966"},
}
GW, GH, GSIZE = 360, 240, 50


def icon_pattern_tile(c):
    els = []
    s = GSIZE / 48
    for key, x, y in GLYPH_SLOTS:
        for dx in (-GW, 0, GW):
            for dy in (-GH, 0, GH):
                xx, yy = x + dx, y + dy
                if -GSIZE < xx < GW + GSIZE and -GSIZE < yy < GH + GSIZE:
                    body = "".join(f'<path d="{d}" fill="{c["fg"] if k == "f" else c["bg"]}"/>' for k, d in GLYPHS[key])
                    els.append(f'<g transform="translate({fmt(xx - GSIZE / 2)} {fmt(yy - GSIZE / 2)}) scale({fmt(s)})">{body}</g>')
    return "".join(els)


def icon_pattern_svg(key, scale=1.0):
    c = ICON_PATTERNS[key]
    w, h = GW * scale, GH * scale
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{fmt(w)}" height="{fmt(h)}" viewBox="0 0 {fmt(w)} {fmt(h)}">'
            f'<rect width="{fmt(w)}" height="{fmt(h)}" fill="{c["bg"]}"/>'
            f'<svg width="{fmt(w)}" height="{fmt(h)}" viewBox="0 0 {GW} {GH}" overflow="hidden">{icon_pattern_tile(c)}</svg></svg>')


# ---------------------------------------------------------------------------
# Hand-drawn annotations (to explain: underline, point at, circle)
# ---------------------------------------------------------------------------
ANNOTATIONS = {
    "underline": ("Underline", 320, 40, '<path d="M8 26c60-10 130-14 200-12 38 1 72 4 104 9" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/>'),
    "squiggle": ("Squiggle", 320, 40, '<path d="M10 22q18-14 36 0t36 0 36 0 36 0 36 0 36 0 36 0 36 0" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'),
    "circle": ("Circle", 320, 140, '<path d="M150 14C76 12 14 34 14 72c0 36 62 56 140 54 82-2 152-22 152-58 0-34-64-56-150-56-34 0-66 4-92 12" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round"/>'),
    "arrow": ("Arrow", 200, 160, '<path d="M18 22c30 70 80 110 150 116" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round"/><path d="M140 112l32 26-36 18" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'),
    "sparkles": ("Sparkles", 120, 120, '<path d="M60 14v26M24 34l16 14M96 34 80 48" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round"/>'),
}


def annotation_svg(key, color=YELLOW):
    name, w, h, body = ANNOTATIONS[key]
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{body.replace("{c}", color)}</svg>'


# ---------------------------------------------------------------------------
# Concept illustrations (480×360, 6 px night-blue stroke, flat colors)
# ---------------------------------------------------------------------------
ST = f'stroke="{NIGHT}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"'


def ill_web():
    return "".join([
        f'<path d="{blob_path(240, 180, 150, 5)}" fill="{BLUE_100}"/>',
        f'<rect x="90" y="80" width="300" height="210" rx="28" fill="{WHITE}" {ST}/>',
        f'<path d="M90 128h300" {ST} fill="none"/>',
        f'<circle cx="122" cy="104" r="7" fill="{NIGHT}"/><circle cx="146" cy="104" r="7" fill="{NIGHT}"/>',
        f'<rect x="120" y="152" width="110" height="100" rx="18" fill="{YELLOW}" {ST}/>',
        f'<path d="M260 166h96M260 196h70M260 226h84" {ST} fill="none"/>',
        f'<rect x="258" y="248" width="80" height="26" rx="13" fill="{BLUE}" {ST}/>',
        f'<path d="{spark_path(392, 78, 34)}" fill="{YELLOW}" {ST}/>',
        f'<path d="{spark_path(74, 262, 18)}" fill="{BLUE}" {ST}/>',
    ])


def ill_automate():
    return "".join([
        f'<path d="{blob_path(240, 185, 162, 17)}" fill="{MIST}"/>',
        f'<path d="{bubble_path(70, 70, 230, 110, 34)}" fill="{WHITE}" {ST}/>',
        f'<path d="M110 112h130M110 142h86" {ST} fill="none"/>',
        f'<g transform="translate(480 0) scale(-1 1)"><path d="{bubble_path(70, 195, 210, 96, 32)}" fill="{BLUE}" {ST}/></g>',
        f'<path d="M232 236h120M232 262h70" stroke="{WHITE}" stroke-width="6" stroke-linecap="round" fill="none"/>',
        f'<path d="M398 92 370 132h26l-8 30 30-42h-26z" fill="{YELLOW}" {ST}/>',
        f'<path d="{spark_path(96, 262, 22)}" fill="{YELLOW}" {ST}/>',
    ])


def ill_ia():
    return "".join([
        f'<path d="{blob_path(240, 180, 158, 29)}" fill="{YELLOW}"/>',
        f'<path d="{bubble_path(120, 60, 240, 190, 50)}" fill="{BLUE}" {ST}/>',
        f'<path d="{spark_path(240, 155, 62)}" fill="{YELLOW}" {ST}/>',
        f'<path d="{spark_path(318, 98, 18)}" fill="{WHITE}" {ST}/>',
        f'<path d="M64 120q14-10 28 0t28 0" {ST} fill="none"/>',
        f'<path d="M372 300q14-10 28 0t28 0" {ST} fill="none"/>',
        f'<circle cx="400" cy="96" r="10" fill="{NIGHT}"/><circle cx="84" cy="276" r="12" fill="{BLUE}" {ST}/>',
    ])


ILLUSTRATIONS = {
    "your-website": ("Your website", ill_web),
    "automate": ("Automate", ill_automate),
    "ai-made-simple": ("AI made simple", ill_ia),
}


def illustration_svg(key):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360" viewBox="0 0 480 360">'
            f'<title>{ILLUSTRATIONS[key][0]}</title>{ILLUSTRATIONS[key][1]()}</svg>')


# ---------------------------------------------------------------------------
# Objects and devices (480×360, same style as the illustrations)
# Each object = optional background shape + body. Devices have an
# "empty" version (plain screen with id="screen") to drop screenshots into.
# ---------------------------------------------------------------------------
FONT = 'font-family="DM Sans, Arial, sans-serif" font-weight="700"'
ST4 = f'stroke="{NIGHT}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"'
ST5 = f'stroke="{NIGHT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'


def txt(x, y, s, size=18, fill=NIGHT, anchor="start"):
    return f'<text x="{fmt(x)}" y="{fmt(y)}" font-size="{size}" {FONT} fill="{fill}" text-anchor="{anchor}">{s}</text>'


def bubble_flip(x, y, w, h, r, attrs):
    """Bubble with the tail on the right (horizontal mirror)."""
    return (f'<g transform="translate({fmt(2 * x + w)} 0) scale(-1 1)">'
            f'<path d="{bubble_path(x, y, w, h, r)}" {attrs}/></g>')


def icon_at(key, x, y, size, variant="duotone", accent=None):
    return (f'<g transform="translate({fmt(x)} {fmt(y)}) scale({fmt(size / 48)})">'
            f'{icon_svg(key, variant, accent=accent, standalone=False)}</g>')


def spark(cx, cy, r, color=YELLOW):
    return f'<path d="{spark_path(cx, cy, r)}" fill="{color}" {ST}/>'


def blob_wide(cx, cy, r, seed, color, sx=1.0, sy=1.0):
    return (f'<g transform="translate({cx} {cy}) scale({sx} {sy}) translate({-cx} {-cy})">'
            f'<path d="{blob_path(cx, cy, r, seed)}" fill="{color}"/></g>')


def obj_bot(screen=True):
    return "".join([
        f'<path d="M240 122V88" {ST} fill="none"/>',
        spark(240, 70, 22),
        f'<rect x="128" y="160" width="26" height="58" rx="12" fill="{YELLOW}" {ST}/>',
        f'<rect x="326" y="160" width="26" height="58" rx="12" fill="{YELLOW}" {ST}/>',
        f'<path d="{bubble_path(146, 120, 188, 144, 42)}" fill="{BLUE}" {ST}/>',
        f'<rect x="174" y="152" width="132" height="74" rx="37" fill="{NIGHT}" {ST}/>',
        f'<path d="{spark_path(212, 189, 17)}" fill="{YELLOW}"/>',
        f'<path d="{spark_path(268, 189, 17)}" fill="{YELLOW}"/>',
        bubble_flip(352, 56, 92, 58, 20, f'fill="{WHITE}" {ST}'),
        f'<circle cx="378" cy="85" r="5.5" fill="{NIGHT}"/><circle cx="398" cy="85" r="5.5" fill="{NIGHT}"/><circle cx="418" cy="85" r="5.5" fill="{NIGHT}"/>',
        spark(86, 268, 16, BLUE),
    ])


def obj_laptop(screen=True):
    s = [
        f'<rect x="104" y="62" width="272" height="182" rx="20" fill="{NIGHT}" {ST}/>',
        f'<rect x="120" y="78" width="240" height="150" rx="8" fill="{WHITE}"' + (' id="screen"/>' if not screen else "/>"),
    ]
    if screen:
        s += [
            f'<circle cx="138" cy="94" r="5" fill="{NIGHT}"/><circle cx="154" cy="94" r="5" fill="{NIGHT}"/>',
            f'<path d="M120 110h240" {ST4} fill="none"/>',
            f'<rect x="138" y="126" width="88" height="84" rx="14" fill="{YELLOW}" {ST4}/>',
            f'<path d="{spark_path(182, 168, 20)}" fill="{BLUE}"/>',
            f'<path d="M244 136h92M244 156h66M244 176h80" {ST5} fill="none"/>',
            f'<rect x="244" y="190" width="66" height="22" rx="11" fill="{BLUE}" {ST4}/>',
        ]
    s += [
        f'<path d="M58 244h364v12a22 22 0 0 1-22 22H80a22 22 0 0 1-22-22z" fill="{BLUE_200}" {ST}/>',
        f'<path d="M206 244v4a8 8 0 0 0 8 8h52a8 8 0 0 0 8-8v-4" {ST} fill="none"/>',
        spark(404, 70, 30),
    ]
    return "".join(s)


def obj_tablet(screen=True):
    s = [
        f'<rect x="146" y="30" width="188" height="290" rx="28" fill="{NIGHT}" {ST}/>',
        f'<rect x="161" y="50" width="158" height="250" rx="12" fill="{WHITE}"' + (' id="screen"/>' if not screen else "/>"),
        f'<circle cx="240" cy="40" r="3.5" fill="{BLUE_500}"/>',
    ]
    if screen:
        s += [
            f'<rect x="173" y="62" width="134" height="40" rx="10" fill="{BLUE}"/>',
            txt(240, 89, "Carta", 18, WHITE, "middle"),
        ]
        for i, (col, w) in enumerate([(YELLOW, 70), (BLUE_100, 54), (YELLOW, 62)]):
            y = 116 + i * 52
            s += [
                f'<rect x="175" y="{y}" width="38" height="38" rx="10" fill="{col}" {ST4}/>',
                f'<path d="M224 {y + 12}h{w}M224 {y + 28}h{w - 26}" {ST4} fill="none"/>',
                f'<circle cx="296" cy="{y + 28}" r="8" fill="{BLUE}"/>',
                f'<path d="M296 {y + 24}v8M292 {y + 28}h8" stroke="{WHITE}" stroke-width="2.5" stroke-linecap="round"/>',
            ]
        s += [f'<rect x="175" y="268" width="130" height="22" rx="11" fill="{YELLOW}" {ST4}/>',
              txt(240, 284, "Pedir ahora", 12, NIGHT, "middle")]
    s += [spark(374, 92, 26, BLUE), spark(104, 262, 18)]
    return "".join(s)


def obj_phone(screen=True):
    s = [
        f'<rect x="166" y="20" width="148" height="316" rx="30" fill="{NIGHT}" {ST}/>',
        f'<rect x="178" y="34" width="124" height="288" rx="20" fill="{MIST}"' + (' id="screen"/>' if not screen else "/>"),
        f'<rect x="220" y="42" width="40" height="9" rx="4.5" fill="{NIGHT}"/>',
    ]
    if screen:
        s += [
            f'<path d="M192 300h70" stroke="{BLUE_200}" stroke-width="5" stroke-linecap="round"/>',
            f'<path d="{bubble_path(52, 84, 216, 58, 20)}" fill="{WHITE}" {ST}/>',
            txt(76, 120, "¿Tienen delivery?", 19),
            f'<rect x="230" y="166" width="196" height="30" rx="15" fill="{YELLOW}" {ST4}/>',
            f'<path d="M253 171 245 182h7l-3 9 9-12h-7z" fill="{NIGHT}"/>',
            txt(268, 187, "Respuesta automática", 13),
            bubble_flip(196, 206, 238, 84, 26, f'fill="{BLUE}" {ST}'),
            txt(220, 241, "¡Hola! Sí, te lo llevo", 19, WHITE),
            txt(220, 267, "hoy mismo.", 19, WHITE),
        ]
    s += [spark(78, 238, 22), spark(404, 70, 16, BLUE)]
    return "".join(s)


def obj_browser(screen=True):
    s = [
        f'<rect x="56" y="52" width="368" height="252" rx="24" fill="{WHITE}" {ST}/>',
        f'<path d="M56 102h368" {ST} fill="none"/>',
        f'<circle cx="86" cy="77" r="7" fill="{YELLOW}" {ST4}/><circle cx="110" cy="77" r="7" fill="{BLUE}" {ST4}/><circle cx="134" cy="77" r="7" fill="{WHITE}" {ST4}/>',
        f'<rect x="162" y="63" width="236" height="28" rx="14" fill="{MIST}"/>',
        f'<rect x="178" y="74" width="10" height="9" rx="2" fill="{NIGHT}"/><path d="M180 74v-3a3 3 0 0 1 6 0v3" stroke="{NIGHT}" stroke-width="2" fill="none"/>',
        txt(196, 83, "brais.pe", 15),
    ]
    if screen:
        s += [
            f'<path d="M84 140h132M84 168h104" stroke="{NIGHT}" stroke-width="12" stroke-linecap="round"/>',
            f'<path d="M84 200h120M84 220h92" {ST4} fill="none"/>',
            f'<rect x="84" y="242" width="104" height="34" rx="17" fill="{YELLOW}" {ST4}/>',
            f'<rect x="248" y="124" width="148" height="152" rx="18" fill="{BLUE_100}" {ST4}/>',
            f'<path d="M248 248l40-42 30 30 22-20 56 56v4a18 18 0 0 1-18 18H266a18 18 0 0 1-18-18z" fill="{BLUE}" {ST4}/>',
            f'<circle cx="360" cy="160" r="14" fill="{YELLOW}" {ST4}/>',
        ]
    else:
        s.insert(1, f'<path d="M59 104h362v174a23 23 0 0 1-23 23H82a23 23 0 0 1-23-23z" fill="{WHITE}" id="screen"/>')
    s += [spark(424, 52, 26)]
    return "".join(s)


def obj_flow(screen=True):
    nodes = [(54, "cart", WHITE, "duotone", "Llega un pedido"),
             (194, "document", BLUE, "negative", "Se guarda solo"),
             (334, "chat", YELLOW, "duotone", "Te avisa")]
    s = []
    for x0, x1 in [(150, 192), (290, 332)]:
        s.append(f'<path d="M{x0 + 4} 150h{x1 - x0 - 26}" stroke="{NIGHT}" stroke-width="6" stroke-linecap="round" stroke-dasharray="1 12" fill="none"/>')
        s.append(f'<path d="M{x1 - 18} 140l10 10-10 10" {ST} fill="none"/>')
    for i, (x, ic, col, var, label) in enumerate(nodes):
        accent = BLUE_100 if col == YELLOW else None
        s += [
            f'<path d="{bubble_path(x, 102, 92, 92, 24)}" fill="{col}" {ST}/>',
            icon_at(ic, x + 18, 120, 56, var, accent),
            f'<circle cx="{x + 86}" cy="106" r="15" fill="{NIGHT}"/>',
            txt(x + 86, 112, str(i + 1), 16, WHITE, "middle"),
            txt(x + 46, 250, label, 17, NIGHT, "middle"),
        ]
    s += [spark(240, 60, 22), spark(424, 266, 14, BLUE)]
    return "".join(s)


def obj_business(screen=True):
    s = [
        f'<path d="M60 300h360" {ST} fill="none"/>',
        f'<rect x="124" y="120" width="232" height="180" fill="{WHITE}" {ST}/>',
        f'<rect x="148" y="178" width="96" height="78" rx="12" fill="{BLUE_100}" {ST}/>',
        f'<path d="M196 178v78M148 217h96" {ST4} fill="none"/>',
        f'<path d="M264 300v-98a12 12 0 0 1 12-12h44a12 12 0 0 1 12 12v98" fill="{BLUE_200}" {ST}/>',
        f'<circle cx="320" cy="250" r="4.5" fill="{NIGHT}"/>',
        f'<rect x="276" y="208" width="44" height="20" rx="6" fill="{YELLOW}" {ST4}/>',
        f'<rect x="152" y="40" width="176" height="46" rx="16" fill="{BLUE}" {ST}/>',
        txt(240, 70, "Mi negocio", 20, WHITE, "middle"),
        f'<path d="M196 86v16M284 86v16" {ST} fill="none"/>',
    ]
    for i in range(6):
        x = 108 + i * 44
        col = YELLOW if i % 2 == 0 else WHITE
        s.append(f'<path d="M{x} 102h44v28a22 22 0 0 1-44 0z" fill="{col}" {ST}/>')
    s += [spark(404, 110, 26), spark(84, 150, 16, BLUE)]
    return "".join(s)


# key: (visible title, visible subtitle, icon, accent). Visible text is brand content (Spanish).
NOTIFS = {
    "booking": ("Nueva reserva", "Hoy, 4:00 p. m.", "calendar", BLUE_100),
    "order": ("Pedido #24", "Delivery · S/ 58.00", "cart", YELLOW),
    "payment": ("Pago recibido", "S/ 120.00", "money", YELLOW),
    "customers": ("+12 clientes", "Esta semana", "customers", BLUE_100),
    "appointment": ("Cita confirmada", "Mañana, 10:00 a. m.", "check", YELLOW),
}


def notif_chip(key, x=0, y=0, w=300):
    title, sub, ic, accent = NOTIFS[key]
    return "".join([
        f'<rect x="{x}" y="{y + 7}" width="{w}" height="84" rx="22" fill="{NIGHT}"/>',
        f'<rect x="{x}" y="{y}" width="{w}" height="84" rx="22" fill="{WHITE}" {ST5}/>',
        f'<rect x="{x + 14}" y="{y + 14}" width="56" height="56" rx="16" fill="{BLUE}"/>',
        icon_at(ic, x + 22, y + 22, 40, "negative", accent),
        txt(x + 86, y + 39, title, 20),
        f'<text x="{x + 86}" y="{y + 63}" font-size="15" font-family="DM Sans, Arial, sans-serif" font-weight="500" fill="#556079">{sub}</text>',
    ])


def notif_svg(key):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="316" height="100" viewBox="-3 -3 316 100">'
            f'<title>Notification: {NOTIFS[key][0]}</title>{notif_chip(key)}</svg>')


def obj_notifications(screen=True):
    return "".join([
        notif_chip("booking", 52, 44, 290),
        notif_chip("order", 140, 140, 290),
        notif_chip("payment", 70, 236, 290),
        spark(410, 70, 26), spark(56, 186, 16, BLUE),
    ])


def obj_calendar(screen=True):
    s = [
        f'<rect x="100" y="58" width="264" height="246" rx="28" fill="{WHITE}" {ST}/>',
        f'<path d="M100 86a28 28 0 0 1 28-28h208a28 28 0 0 1 28 28v34H100z" fill="{BLUE}" {ST}/>',
        txt(232, 98, "Diciembre", 22, WHITE, "middle"),
        f'<path d="M164 40v34M300 40v34" stroke="{NIGHT}" stroke-width="12" stroke-linecap="round"/>',
    ]
    for j in range(4):
        for i in range(6):
            if (i, j) == (3, 1):
                continue
            s.append(f'<rect x="{124 + i * 36}" y="{138 + j * 38}" width="24" height="24" rx="7" fill="{MIST}"/>')
    s += [
        f'<circle cx="244" cy="188" r="25" fill="{YELLOW}" {ST}/>',
        f'<path d="m233 188 8 8 14-15" {ST} fill="none"/>',
        f'<circle cx="358" cy="266" r="52" fill="{BLUE_100}" {ST}/>',
        f'<path d="M358 236v30l20 12" {ST} fill="none"/>',
        f'<circle cx="358" cy="266" r="5" fill="{NIGHT}"/>',
        spark(80, 82, 22),
    ]
    return "".join(s)


def obj_results(screen=True):
    s = [
        f'<rect x="56" y="50" width="282" height="210" rx="26" fill="{WHITE}" {ST}/>',
        txt(84, 92, "Ventas del mes", 17),
        f'<rect x="242" y="68" width="74" height="34" rx="17" fill="{YELLOW}" {ST4}/>',
        txt(279, 91, "+38%", 16, NIGHT, "middle"),
    ]
    for i, h in enumerate([42, 64, 82, 118]):
        col = BLUE if i == 3 else BLUE_200
        s.append(f'<rect x="{88 + i * 56}" y="{234 - h}" width="34" height="{h}" rx="8" fill="{col}" {ST4}/>')
    s += [
        f'<path d="M84 234h224" {ST4} fill="none"/>',
        f'<rect x="214" y="236" width="186" height="58" rx="29" fill="{BLUE}" {ST}/>',
        txt(288, 272, "Reservar", 20, WHITE, "middle"),
        f'<g transform="translate(372 266)"><path d="M0 0v58l14-13 10 22 12-5-10-22h19z" fill="{WHITE}" {ST}/>'
        f'<path d="M14-14l10-10M20 2h14M2-20v-14" {ST} fill="none"/></g>',
        spark(410, 64, 26),
    ]
    return "".join(s)


# key: (name, description, background, drawing, has a screen for a mockup?)
OBJECTS = {
    "bot": ("Assistant bot", "Chatbots and automatic replies. An object, not a character.",
            lambda: blob_wide(240, 186, 150, 41, MIST, 1.1), obj_bot, False),
    "laptop": ("Laptop", "Main mockup to show a website.",
               lambda: blob_wide(240, 176, 156, 5, BLUE_100, 1.15, 0.95), obj_laptop, True),
    "tablet": ("Tablet", "Digital menu, catalog or order panel.",
               lambda: blob_wide(240, 180, 150, 29, YELLOW, 1.05), obj_tablet, True),
    "phone": ("Phone with chat", "Messages that answer themselves.",
              lambda: blob_wide(240, 184, 150, 17, BLUE_100, 1.1), obj_phone, True),
    "browser": ("Browser window", "Frame for screenshots and before/after.",
                lambda: blob_wide(244, 192, 150, 11, MIST, 1.2, 0.95), obj_browser, True),
    "flow": ("Automation flow", "Explains an automation in 3 steps.",
             lambda: blob_wide(240, 176, 150, 58, MIST, 1.35, 0.85), obj_flow, False),
    "business": ("Shop front", "Your client: the corner store, the café, the shop.",
                 lambda: blob_wide(240, 186, 150, 34, BLUE_100, 1.1), obj_business, False),
    "notifications": ("Notifications", "Loose cards to place around the devices.",
                      lambda: blob_wide(240, 180, 150, 21, YELLOW, 1.15, 0.95), obj_notifications, False),
    "calendar": ("Calendar and clock", "Automatic bookings and appointments.",
                 lambda: blob_wide(236, 184, 150, 91, MIST, 1.1), obj_calendar, False),
    "results": ("Click and results", "One click and the chart goes up.",
                lambda: blob_wide(240, 180, 152, 3, BLUE_100, 1.1), obj_results, False),
}


def object_svg(key, bg=True, screen=True):
    name, _, blob, body, _ = OBJECTS[key]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360" viewBox="0 0 480 360">'
            f'<title>{name}</title>{blob() if bg else ""}{body(screen)}</svg>')


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------
def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def build(dist):
    icons, elem = dist / "icons", dist / "elements"
    for k in ICON_ORDER:
        for v in ("line", "duotone", "negative"):
            write(icons / v / f"{k}.svg", icon_svg(k, v))

    for name, color in [("yellow", YELLOW), ("blue", BLUE), ("night", NIGHT), ("white", WHITE)]:
        write(elem / "spark" / f"spark-{name}.svg", spark_svg(color))

    for name, color in [("blue", BLUE), ("yellow", YELLOW), ("white", WHITE), ("night", NIGHT)]:
        write(elem / "bubble" / f"bubble-{name}.svg", bubble_svg(color))

    for i, seed in enumerate(BLOB_SEEDS, 1):
        write(elem / "shapes" / f"shape-{i}.svg", blob_svg(seed, BLUE))

    for k in ICON_PATTERNS:
        write(elem / "patterns" / f"pattern-{k}.svg", icon_pattern_svg(k))

    for k in ANNOTATIONS:
        for cname, col in [("yellow", YELLOW), ("blue", BLUE), ("night", NIGHT)]:
            write(elem / "annotations" / f"{k}-{cname}.svg", annotation_svg(k, col))

    for k in ILLUSTRATIONS:
        write(elem / "illustrations" / f"{k}.svg", illustration_svg(k))

    for k, (_name, _desc, _blob, _fn, mock) in OBJECTS.items():
        write(elem / "objects" / f"{k}.svg", object_svg(k))
        write(elem / "objects" / "transparent" / f"{k}.svg", object_svg(k, bg=False))
        if mock:
            write(elem / "objects" / "mockups" / f"{k}-empty.svg", object_svg(k, bg=False, screen=False))
    for k in NOTIFS:
        write(elem / "objects" / "notifications" / f"{k}.svg", notif_svg(k))

    n = sum(1 for _ in icons.rglob("*.svg")) + sum(1 for _ in elem.rglob("*.svg"))
    print(f"✓ elements · {len(ICONS)} icons · {n} SVG")
