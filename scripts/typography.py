"""Brais typography: font families, fluid web type scale and Tokens Studio JSON.

Used by tokens.py and build.py; not meant to run on its own.
The font files live in src/fonts/ (downloaded with fetch_fonts.py).
"""
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
FONT_SRC = ROOT / "src" / "fonts"

FONTS = {
    "heading": {"family": "Bricolage Grotesque", "fallback": '"Arial Black", "Helvetica Neue", Arial, sans-serif',
                "weights": [700, 800]},  # the file covers 200–800; the brand uses 700–800
    "body": {"family": "DM Sans", "fallback": 'system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif',
             "weights": [400, 500, 700]},
}

# Widths of Bricolage Grotesque (wdth axis, 75–100 %). Use them with font-stretch (or its new
# name, font-width): the browser maps the percentage onto the axis because fonts.css declares
# font-stretch: 75% 100%. name, percent, usage
WIDTHS = [
    ("condensed", 78, "Big headlines: display-xl, section titles on brand pages"),
    ("compact", 85, "Card titles and ribbons set in Bricolage"),
    ("normal", 100, "Default width"),
]

# Viewport widths between which sizes grow fluidly
VW_MIN, VW_MAX = 375, 1280

# id, name, font, weight, mobile px, desktop px, line height, letter spacing (em), uppercase, usage
WEB = [
    ("display-xl", "Display XL", "heading", 800, 52, 128, 0.9, -0.035, False, "Home page hero and closing call to action, a few words"),
    ("display", "Display", "heading", 800, 44, 80, 1.0, -0.045, False, "Website hero, the main line of a presentation"),
    ("h1", "Heading 1", "heading", 800, 36, 56, 1.05, -0.035, False, "Page title"),
    ("h2", "Heading 2", "heading", 700, 28, 40, 1.1, -0.025, False, "Section titles"),
    ("h3", "Heading 3", "heading", 700, 22, 28, 1.2, -0.015, False, "Card and block titles"),
    ("h4", "Heading 4", "heading", 700, 19, 21, 1.3, -0.01, False, "Small subtitles, FAQ questions"),
    ("stat", "Stat", "heading", 800, 40, 64, 1.0, -0.03, False, "Prices and results: S/ 890, +32 %, 24/7"),
    ("lead", "Lead", "body", 400, 19, 22, 1.5, 0, False, "First paragraph below a heading"),
    ("body", "Body", "body", 400, 16, 17, 1.6, 0, False, "Paragraphs and lists"),
    ("body-strong", "Body strong", "body", 700, 16, 17, 1.6, 0, False, "Key words inside body text"),
    ("small", "Small", "body", 400, 14, 14, 1.5, 0, False, "Notes, dates, captions, fine print"),
    ("label", "Label", "body", 700, 12, 13, 1.2, 0.08, True, "Eyebrows, labels, chips"),
    ("button", "Button", "body", 700, 16, 16, 1.0, 0.005, False, "Buttons and action links"),
]

# Text styles with a narrower width than normal (id -> WIDTHS name)
WEB_WIDTH = {"display-xl": "condensed"}

# Social: sizes for 1080 px wide canvases (post 1080×1350, video 1080×1920)
SOCIAL = [
    ("post-title", "Post title", "heading", 800, 120, 1.0, -0.04, "Instagram carousel cover. 3 to 7 words."),
    ("video-hook", "Video hook", "heading", 800, 96, 1.02, -0.035, "Line shown in the first 2 seconds of a TikTok"),
    ("video-caption", "Video captions", "heading", 800, 64, 1.1, -0.01, "Spoken words, 4 to 6 per line, max 2 lines"),
    ("post-subtitle", "Post subtitle", "body", 700, 48, 1.2, 0, "Short explanation below the title"),
    ("post-body", "Post body", "body", 500, 40, 1.35, 0, "Steps, lists and explanations in carousels"),
    ("post-signature", "Signature / handle", "body", 500, 30, 1.2, 0.01, "@handle, slide number, source of a fact"),
]


def fluid(px_min, px_max):
    if px_min == px_max:
        return f"{px_min / 16:.4g}rem"
    slope = (px_max - px_min) / (VW_MAX - VW_MIN)
    base = px_min - slope * VW_MIN
    return f"clamp({px_min / 16:.4g}rem, {base / 16:.4g}rem + {slope * 100:.4g}vw, {px_max / 16:.4g}rem)"


def width(name):
    return dict((n, pct) for n, pct, _ in WIDTHS)[name]


def stack(font):
    return f'"{FONTS[font]["family"]}", {FONTS[font]["fallback"]}'


def tokens_studio():
    """Tokens Studio format for Figma: creates every text style in one click."""
    fam = lambda f: FONTS[f]["family"]  # noqa: E731
    wname = {400: "Regular", 500: "Medium", 700: "Bold", 800: "ExtraBold"}
    out = {"fontFamilies": {k: {"value": fam(k), "type": "fontFamilies"} for k in FONTS}}

    def typo(f, w, size, lh, ls, up=False):
        return {"type": "typography", "value": {
            "fontFamily": "{fontFamilies." + f + "}", "fontWeight": wname[w], "fontSize": str(size),
            "lineHeight": f"{round(lh * 100)}%", "letterSpacing": f"{round(ls * 100, 1)}%",
            "textCase": "uppercase" if up else "none"}}

    out["Web Desktop"] = {n: typo(f, w, b, lh, ls, up) for i, n, f, w, a, b, lh, ls, up, _u in WEB}
    out["Web Mobile"] = {n: typo(f, w, a, lh, ls, up) for i, n, f, w, a, b, lh, ls, up, _u in WEB}
    out["Social 1080"] = {n: typo(f, w, s, lh, ls) for i, n, f, w, s, lh, ls, _u in SOCIAL}
    return out


def fonts_css():
    """Self-hosted @font-face rules. Paths are relative to dist/css/."""
    out = ["/* Brais · Fonts (self-hosted, SIL Open Font License 1.1). Generated by scripts/typography.py.",
           "   Variable, latin + latin-ext. Bricolage Grotesque: weight 200–800, width 75–100 % (font-stretch),",
           "   optical size automatic. DM Sans: weight 400–700, optical size automatic. */", ""]
    for f in json.loads((FONT_SRC / "fonts.json").read_text()):
        out += ["@font-face {", f'  font-family: "{f["family"]}";', f"  font-style: {f['style']};",
                f"  font-weight: {f['weight']};"] + ([f"  font-stretch: {f['stretch']};"] if "stretch" in f else []) + [
                "  font-display: swap;",
                f'  src: url("../fonts/{f["file"]}") format("woff2");', f"  unicode-range: {f['unicodeRange']};", "}"]
    return "\n".join(out) + "\n"


def build(dist):
    out = dist / "tokens"
    out.mkdir(parents=True, exist_ok=True)
    (out / "typography.json").write_text(json.dumps(tokens_studio(), ensure_ascii=False, indent=2) + "\n")
    fonts = dist / "fonts"
    fonts.mkdir(parents=True, exist_ok=True)
    for f in sorted(FONT_SRC.glob("*.woff2")) + sorted(FONT_SRC.glob("OFL-*.txt")):
        shutil.copy(f, fonts / f.name)
    (dist / "css").mkdir(parents=True, exist_ok=True)
    (dist / "css" / "fonts.css").write_text(fonts_css())
    print("✓ typography · fonts")
