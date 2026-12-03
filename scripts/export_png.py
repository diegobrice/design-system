"""Exports the favicons and app icons as PNG (transparent background).

Usage:  python3 scripts/export_png.py      (after build.py)

macOS only: rasterizes with headless Chrome and downsizes with `sips`.
It does not run in CI; the PNGs are committed and build.py keeps them.
"""
import pathlib
import re
import subprocess
import tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
OUT = DIST / "favicons"

# source svg, render width, outputs (size, name)
JOBS = [
    (DIST / "favicons" / "favicon.svg", 512,
     [(512, "favicon-512.png"), (192, "favicon-192.png"), (48, "favicon-48.png"), (32, "favicon-32.png"), (16, "favicon-16.png")]),
    # App icons: full square, iOS and Android apply their own mask
    (DIST / "logos" / "app-icon.svg", 1024,
     [(512, "icon-512.png"), (192, "icon-192.png"), (180, "apple-touch-icon-180.png"), (180, "apple-touch-icon.png")]),
]


def render(svg, width, out, tmp):
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', svg.read_text()).group(1).split()]
    height = round(width * vb[3] / vb[2])
    html = tmp / f"{svg.stem}.html"
    html.write_text(f'<!doctype html><html><body style="margin:0;background:transparent">'
                    f'<img src="file://{svg}" style="display:block;width:{width}px;height:{height}px"></body></html>')
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--default-background-color=00000000",
                    "--force-device-scale-factor=1", f"--window-size={width},{height}", "--allow-file-access-from-files",
                    "--virtual-time-budget=2000", f"--screenshot={out}", f"file://{html}"], capture_output=True, check=True)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as t:
        tmp = pathlib.Path(t)
        for svg, width, sizes in JOBS:
            master = tmp / f"{svg.stem}-{width}.png"
            render(svg, width, master, tmp)
            for size, name in sizes:
                subprocess.run(["sips", "-z", str(size), str(size), str(master), "--out", str(OUT / name)],
                               capture_output=True, check=True)
                print("✓", name)


if __name__ == "__main__":
    main()
