"""Builds the whole of dist/ from the generators.

Usage:  python3 scripts/build.py      (requires: pip install -r scripts/requirements.txt)

Wipes and regenerates dist/ and docs/img/. The PNGs in dist/favicons/ are kept:
they are made separately with export_png.py (needs Chrome on macOS).
"""
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True

ROOT = HERE.parent
DIST = ROOT / "dist"
DOCS_IMG = ROOT / "docs" / "img"


def clean():
    keep = {p: p.read_bytes() for p in (DIST / "favicons").glob("*.png")} if DIST.exists() else {}
    shutil.rmtree(DIST, ignore_errors=True)
    shutil.rmtree(DOCS_IMG, ignore_errors=True)
    for p, data in keep.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)


def main():
    clean()
    import color
    import elements
    import logo
    import tokens
    import typography

    color.build(DIST)
    typography.build(DIST)
    elements.build(DIST)
    logo.build(DIST, DOCS_IMG)
    tokens.build(DIST)
    n = sum(1 for p in DIST.rglob("*") if p.is_file())
    print(f"✓ dist/ · {n} files")


if __name__ == "__main__":
    main()
