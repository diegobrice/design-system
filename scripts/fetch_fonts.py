"""Downloads the brand fonts (variable woff2, latin + latin-ext) and their OFL licenses into src/fonts/.

Usage:  python3 scripts/fetch_fonts.py

Run it once, or when a font needs updating; the files are committed. build.py copies
them to dist/fonts/ and writes dist/css/fonts.css from src/fonts/fonts.json.
"""
import json
import pathlib
import re
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "src" / "fonts"
SUBSETS = ("latin", "latin-ext")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"

# family, CSS API axes, file slug, OFL license URL
FAMILIES = [
    ("Bricolage Grotesque", "opsz,wght@12..96,700..800", "bricolage-grotesque",
     "https://raw.githubusercontent.com/google/fonts/main/ofl/bricolagegrotesque/OFL.txt"),
    ("DM Sans", "opsz,wght@9..40,400..700", "dm-sans",
     "https://raw.githubusercontent.com/google/fonts/main/ofl/dmsans/OFL.txt"),
]


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = []
    for family, axes, slug, license_url in FAMILIES:
        css = get(f"https://fonts.googleapis.com/css2?family={family.replace(' ', '+')}:{axes}&display=swap").decode()
        for subset, block in re.findall(r"/\* ([a-z-]+) \*/\s*@font-face \{(.*?)\}", css, flags=re.S):
            if subset not in SUBSETS:
                continue
            src = re.search(r"url\((https://[^)]+\.woff2)\)", block).group(1)
            weight = re.search(r"font-weight:\s*([^;]+);", block).group(1).strip()
            urange = re.search(r"unicode-range:\s*([^;]+);", block).group(1).strip()
            name = f"{slug}-{subset}.woff2"
            (OUT / name).write_bytes(get(src))
            manifest.append({"family": family, "file": name, "weight": weight, "style": "normal", "unicodeRange": urange})
            print("✓", name, weight)
        (OUT / f"OFL-{slug}.txt").write_bytes(get(license_url).replace(b"\r\n", b"\n"))
        print("✓", f"OFL-{slug}.txt")
    (OUT / "fonts.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
