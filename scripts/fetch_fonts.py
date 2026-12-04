"""Downloads the brand fonts (variable woff2, latin + latin-ext) and their OFL licenses into src/fonts/.

Usage:  python3 scripts/fetch_fonts.py      (requires: pip install -r scripts/requirements.txt)

Run it once, or when a font needs updating; the files are committed. build.py copies
them to dist/fonts/ and writes dist/css/fonts.css from src/fonts/fonts.json.

Google Fonts serves each subset (latin, latin-ext) as its own file, already subset by
unicode-range, and keeps only the axes and ranges asked for in the CSS API URL. After
downloading, every file is opened with fontTools to check that its axes match AXES.
"""
import io
import json
import pathlib
import re
import urllib.request

from fontTools.ttLib import TTFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "fonts"
SUBSETS = ("latin", "latin-ext")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"

# family, file slug, axes {tag: (min, max)}, OFL license URL
# Bricolage keeps its three axes: optical size, width (the condensed headlines) and weight.
# DM Sans: the body weights in use, 400 to 700.
FAMILIES = [
    ("Bricolage Grotesque", "bricolage-grotesque", {"opsz": (12, 96), "wdth": (75, 100), "wght": (200, 800)},
     "https://raw.githubusercontent.com/google/fonts/main/ofl/bricolagegrotesque/OFL.txt"),
    ("DM Sans", "dm-sans", {"opsz": (9, 40), "wght": (400, 700)},
     "https://raw.githubusercontent.com/google/fonts/main/ofl/dmsans/OFL.txt"),
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def api_url(family, axes):
    tags = sorted(axes)  # the CSS API wants the axis tags in alphabetical order
    ranges = ",".join(f"{axes[t][0]}..{axes[t][1]}" for t in tags)
    return f"https://fonts.googleapis.com/css2?family={family.replace(' ', '+')}:{','.join(tags)}@{ranges}&display=swap"


def check_axes(data, axes, name):
    """The file must have exactly the axes asked for, and cover at least the requested ranges."""
    found = {a.axisTag: (a.minValue, a.maxValue) for a in TTFont(io.BytesIO(data))["fvar"].axes}
    if set(found) != set(axes):
        raise SystemExit(f"✕ {name}: axes {sorted(found)}, expected {sorted(axes)}")
    for tag, (lo, hi) in axes.items():
        if found[tag][0] > lo or found[tag][1] < hi:
            raise SystemExit(f"✕ {name}: {tag} covers {found[tag]}, expected {lo}..{hi}")
    return ", ".join(f"{t} {found[t][0]:g}–{found[t][1]:g}" for t in sorted(found))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = []
    for family, slug, axes, license_url in FAMILIES:
        css = get(api_url(family, axes)).decode()
        for subset, block in re.findall(r"/\* ([a-z-]+) \*/\s*@font-face \{(.*?)\}", css, flags=re.S):
            if subset not in SUBSETS:
                continue
            src = re.search(r"url\((https://[^)]+\.woff2)\)", block).group(1)
            weight = re.search(r"font-weight:\s*([^;]+);", block).group(1).strip()
            stretch = re.search(r"font-stretch:\s*([^;]+);", block)
            urange = re.search(r"unicode-range:\s*([^;]+);", block).group(1).strip()
            name = f"{slug}-{subset}.woff2"
            data = get(src)
            found = check_axes(data, axes, name)
            (OUT / name).write_bytes(data)
            entry = {"family": family, "file": name, "weight": weight, "style": "normal"}
            if stretch:
                entry["stretch"] = stretch.group(1).strip()
            manifest.append({**entry, "unicodeRange": urange})
            print(f"✓ {name} · {len(data) / 1024:.1f} KB · {found}")
        (OUT / f"OFL-{slug}.txt").write_bytes(get(license_url).replace(b"\r\n", b"\n"))
        print("✓", f"OFL-{slug}.txt")
    (OUT / "fonts.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
