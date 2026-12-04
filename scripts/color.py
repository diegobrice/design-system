"""Brais color palette: scales, semantic tokens and Figma JSON.

Used by tokens.py and build.py; not meant to run on its own.

Brand colors (anchors) stay exact; every other step of each scale is computed in
OKLCH so the steps look evenly spaced. Change an anchor or a step and rebuild.
"""
import json

from color_math import contrast, hex_to_rgb, oklch_to_hex

STEPS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]

WHITE = "#FFFFFF"

# ---------------------------------------------------------------------------
# Scales: step -> (L, C, H) in OKLCH, or a fixed HEX (brand anchor)
# ---------------------------------------------------------------------------
SCALES = {
    "blue": {
        "name": "Electric blue", "role": "Primary color: buttons, links, brand backgrounds",
        "anchor": 600,
        "steps": {
            50: (.970, .018, 266), 100: (.935, .040, 266), 200: (.875, .085, 266),
            300: (.790, .140, 266), 400: (.690, .200, 266), 500: (.565, .255, 266),
            600: "#1F3BFF",
            700: (.430, .240, 266), 800: (.360, .190, 266), 900: (.290, .140, 266.5),
            950: (.225, .095, 267),
        },
    },
    "yellow": {
        "name": "Lemon yellow", "role": "Accent: the spark, the \"ai\", highlights and backgrounds",
        "anchor": 400,
        "steps": {
            50: (.988, .035, 106), 100: (.972, .070, 105), 200: (.952, .120, 104),
            300: (.928, .165, 103.5),
            400: "#F5E100",
            500: (.840, .172, 98), 600: (.740, .152, 92), 700: (.620, .128, 86),
            800: (.505, .104, 80), 900: (.405, .080, 76), 950: (.300, .060, 72),
        },
    },
    "mist": {
        "name": "Mist → Night", "role": "Neutrals: backgrounds, text, borders. From mist gray to night blue",
        "anchor": None,
        "steps": {
            50: (.970, .005, 265),
            100: "#E6EAF2",
            200: (.880, .017, 265), 300: (.800, .023, 265), 400: (.690, .030, 265),
            500: (.575, .036, 265), 600: (.490, .042, 266), 700: (.400, .048, 266),
            800: (.325, .054, 266), 900: (.260, .058, 267),
            950: "#0A1433",
        },
    },
}

# Status colors: same lightness curve, different hue
STATE_L = {50: .972, 100: .937, 200: .885, 300: .815, 400: .735, 500: .655,
           600: .565, 700: .485, 800: .405, 900: .335, 950: .255}
STATE_C = {50: .020, 100: .045, 200: .080, 300: .120, 400: .155, 500: .175,
           600: .175, 700: .155, 800: .125, 900: .095, 950: .065}
STATES = {
    "green": {"name": "Success green", "hue": 152, "role": "Success: sent, paid, done"},
    "orange": {"name": "Warning orange", "hue": 55, "role": "Warning: pending, check this"},
    "red": {"name": "Error red", "hue": 25, "role": "Error: something failed, required field"},
}
for key, s in STATES.items():
    SCALES[key] = {
        "name": s["name"], "role": s["role"], "anchor": None,
        "steps": {st: (STATE_L[st], STATE_C[st], s["hue"]) for st in STEPS},
    }


def resolve(scale):
    out = {}
    for st, v in scale["steps"].items():
        out[st] = v.upper() if isinstance(v, str) else oklch_to_hex(*v)
    return out


PAL = {k: resolve(v) for k, v in SCALES.items()}

# ---------------------------------------------------------------------------
# External colors: other brands' colors the site needs next to the palette.
# They are NOT Brais colors: use them only for that brand (a WhatsApp button,
# a chat mockup), never as decoration. Kept apart under "external".
# ---------------------------------------------------------------------------
EXTERNAL = [
    # name,              hex,       usage
    ("whatsapp",         "#25D366", "WhatsApp green: WhatsApp buttons and icons. Not a Brais color."),
    ("whatsapp-bubble",  "#D9FDD3", "WhatsApp outgoing chat bubble, for chat mockups. Not a Brais color."),
]
P = lambda ref: PAL[ref.split("-")[0]][int(ref.split("-")[1])]  # noqa: E731

# ---------------------------------------------------------------------------
# Semantic tokens (light / dark) -> primitive reference
# ---------------------------------------------------------------------------
SEMANTIC = [
    # token,                    light,         dark,          description
    ("bg/page",                 "mist-100",    "mist-950",    "Page background"),
    ("bg/surface",              "white",       "mist-900",    "Cards, modals, menus"),
    ("bg/surface-alt",          "mist-50",     "mist-800",    "Secondary areas, inputs"),
    ("bg/brand",                "blue-600",    "blue-600",    "Brand blocks (hero, banners)"),
    ("bg/accent",               "yellow-400",  "yellow-400",  "Highlights, stickers, badges"),
    ("bg/brand-subtle",         "blue-100",    "blue-950",    "Chips, icons, selection"),
    ("bg/accent-subtle",        "yellow-100",  "yellow-950",  "Soft yellow panels: open FAQ items, tips"),
    ("text/primary",            "mist-950",    "mist-50",     "Headings and paragraphs"),
    ("text/secondary",          "mist-700",    "mist-300",    "Descriptions, subtitles"),
    ("text/muted",              "mist-600",    "mist-400",    "Hints, dates, notes"),
    ("text/link",               "blue-600",    "blue-300",    "Links inside text"),
    ("text/on-brand",           "white",       "white",       "Text on electric blue"),
    ("text/on-accent",          "mist-950",    "mist-950",    "Text on yellow"),
    ("action/primary",          "blue-600",    "blue-500",    "Primary button"),
    ("action/primary-hover",    "blue-700",    "blue-600",    "Primary button on hover"),
    ("action/text",             "white",       "white",       "Primary button text"),
    ("border/subtle",           "mist-200",    "mist-800",    "Dividers, card borders"),
    ("border/strong",           "mist-500",    "mist-500",    "Input borders"),
    ("border/focus",            "blue-600",    "yellow-400",  "Focus ring (keyboard)"),
    ("status/success",          "green-700",   "green-400",   "Success text and icons"),
    ("status/success-bg",       "green-50",    "green-950",   "Success alert background"),
    ("status/warning",          "orange-700",  "orange-400",  "Warning text and icons"),
    ("status/warning-bg",       "orange-50",   "orange-950",  "Warning alert background"),
    ("status/error",            "red-600",     "red-400",     "Error text and icons"),
    ("status/error-bg",         "red-50",      "red-950",     "Error alert background"),
    ("status/info",             "blue-600",    "blue-300",    "Info text and icons"),
    ("status/info-bg",          "blue-50",     "blue-950",    "Info alert background"),
]


def ref_hex(ref):
    return WHITE if ref == "white" else P(ref)


# Pairs that must meet a minimum contrast (foreground, background, minimum)
CHECKS = [
    ("text/primary", "bg/page", 4.5), ("text/primary", "bg/surface", 4.5),
    ("text/secondary", "bg/surface", 4.5), ("text/muted", "bg/surface", 4.5),
    ("text/muted", "bg/page", 4.5),
    ("text/link", "bg/surface", 4.5), ("text/link", "bg/page", 4.5),
    ("text/on-brand", "bg/brand", 4.5), ("text/on-accent", "bg/accent", 4.5),
    ("text/primary", "bg/accent-subtle", 4.5), ("text/secondary", "bg/accent-subtle", 4.5),
    ("action/text", "action/primary", 4.5), ("action/text", "action/primary-hover", 4.5),
    ("status/success", "status/success-bg", 4.5), ("status/warning", "status/warning-bg", 4.5),
    ("status/error", "status/error-bg", 4.5), ("status/info", "status/info-bg", 4.5),
    ("border/focus", "bg/surface", 3.0), ("border/strong", "bg/surface", 3.0),
]


def semantic_checks():
    res = []
    by = {t: (light, dark) for t, light, dark, _ in SEMANTIC}
    for fg, bg, need in CHECKS:
        for mode, idx in (("light", 0), ("dark", 1)):
            a, b = ref_hex(by[fg][idx]), ref_hex(by[bg][idx])
            ratio = contrast(a, b)
            res.append({"fg": fg, "bg": bg, "mode": mode, "ratio": round(ratio, 2), "need": need, "ok": ratio >= need})
    return res


# ---------------------------------------------------------------------------
# Outputs
# ---------------------------------------------------------------------------
def dtcg_color(h, desc=None):
    r, g, b = hex_to_rgb(h)
    tok = {"$type": "color", "$value": {"colorSpace": "srgb", "components": [round(r, 4), round(g, 4), round(b, 4)],
                                        "hex": h}}
    if desc:
        tok["$description"] = desc
    return tok


def figma_primitives():
    out = {"white": dtcg_color(WHITE)}
    for key, sc in SCALES.items():
        out[key] = {str(st): dtcg_color(PAL[key][st]) for st in STEPS}
        out[key]["$description"] = sc["role"]
    out["external"] = {n: dtcg_color(h, d) for n, h, d in EXTERNAL}
    out["external"]["$description"] = "Other brands' colors (WhatsApp). Not part of the Brais palette."
    return out


def figma_theme(idx):
    out = {}
    for row in SEMANTIC:
        t, ref, desc = row[0], row[1 + idx], row[3]
        group, name = t.split("/")
        alias = "{white}" if ref == "white" else "{" + ref.replace("-", ".") + "}"
        out.setdefault(group, {})[name] = {"$type": "color", "$value": alias, "$description": desc}
    return out


def build(dist):
    out = dist / "tokens"
    out.mkdir(parents=True, exist_ok=True)
    dump = lambda o: json.dumps(o, ensure_ascii=False, indent=2) + "\n"  # noqa: E731
    (out / "primitives.json").write_text(dump(figma_primitives()))
    (out / "theme-light.json").write_text(dump(figma_theme(0)))
    (out / "theme-dark.json").write_text(dump(figma_theme(1)))

    fails = [c for c in semantic_checks() if not c["ok"]]
    for c in fails:
        print(f"  ✕ contrast {c['mode']}: {c['fg']} on {c['bg']} = {c['ratio']} (min {c['need']})")
    if fails:
        raise SystemExit("Semantic contrast check failed")
    print("✓ color · semantic contrast OK")
