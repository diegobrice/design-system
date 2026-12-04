# Contributing

Everything in `dist/` is generated. Never edit it by hand: change the source and rebuild.

## Where things live

| Path | What |
|---|---|
| `scripts/color.py` | Color scales (OKLCH), semantic tokens, contrast checks |
| `scripts/typography.py` | Font families, type scale, `fonts.css` |
| `scripts/elements.py` | Icons, spark, bubble, shapes, patterns, annotations, illustrations, objects |
| `scripts/logo.py` | Every logo version, favicon SVG and the docs drawings |
| `scripts/tokens.py` | `brais.css`, `tokens.css`, Tailwind theme, JS/TS, Figma dimensions, icon sprite |
| `scripts/build.py` | Runs all of the above in order |
| `scripts/export_png.py` | Favicon and app icon PNGs (macOS + Chrome only) |
| `scripts/fetch_fonts.py` | Downloads the woff2 files into `src/fonts/` and checks their axes with fontTools |
| `src/components/*.css` | Hand-written components, one file each. `order.txt` sets their order in `brais.css`; each is also published alone in `dist/css/components/` |
| `src/fonts/` | Font files, OFL licenses and `fonts.json` |
| `docs/` | Documentation (not published to npm) |

## Setup

Requirements: Python 3.10+ and Node 20+.

```sh
python3 -m venv .venv && source .venv/bin/activate
pip install -r scripts/requirements.txt
npm install
```

## Build

```sh
npm run build        # regenerates dist/ and docs/img/
npm run check        # publint + type resolution checks
npm pack --dry-run   # what would be published
```

The build fails if a semantic color pair drops below its contrast minimum.

Commit `dist/` together with the source change. CI rebuilds and fails if `dist/` differs from what
is committed (PNGs excluded), so the published files always match the source.

### PNGs

Favicon and app-icon PNGs are rendered with headless Chrome and `sips`, which only exist on macOS.
Run `npm run build:png` after changing the logo, and commit the PNGs. `npm run build` keeps the
existing PNGs.

## Releasing

1. Run `npx changeset` and describe the change. While on 0.x, use **minor** for anything that
   renames or removes a token, class or file, and **patch** for everything else.
2. Merge to `main`. The release workflow opens a "Version packages" pull request.
3. Merging that pull request publishes to npm with provenance.

Publishing uses npm trusted publishing (OIDC), so no npm token is stored in GitHub. The release
job only runs when the repository variable `NPM_RELEASE` is `on`.
