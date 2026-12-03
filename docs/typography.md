# Typography

Two families, both under the SIL Open Font License and bundled in the package:

| Role | Family | Weights | Variable |
|---|---|---|---|
| Headings, prices, the logo | **Bricolage Grotesque** | 700, 800 | `--brais-font-heading` |
| Body, buttons, forms | **DM Sans** | 400, 500, 700 | `--brais-font-body` |

## Loading the fonts

```css
@import "@braispe/design-system/fonts.css";
```

`fonts.css` declares variable woff2 files (latin and latin-ext subsets, `font-display: swap`) that
ship in `dist/fonts/`. Nothing is requested from Google. `brais.css` does **not** load fonts by
itself, so you can use your own `@font-face` rules or a font CDN instead.

With Tailwind's standalone CLI, load `fonts.css` with its own `<link>`: the CLI inlines it without
rewriting the font URLs (Vite and PostCSS do rewrite them).

The stacks fall back to `Arial Black` (headings) and the system UI font (body) while the fonts load.

## Web type scale

Sizes are fluid: they grow from the mobile size at 375 px wide to the desktop size at 1280 px.

| Style | Font | Weight | Mobile → desktop | Line height | Tracking | Use |
|---|---|---|---|---|---|---|
| `display` | Heading | 800 | 44 → 80 px | 1.0 | -0.045em | Website hero, the main line of a presentation |
| `h1` | Heading | 800 | 36 → 56 px | 1.05 | -0.035em | Page title |
| `h2` | Heading | 700 | 28 → 40 px | 1.1 | -0.025em | Section titles |
| `h3` | Heading | 700 | 22 → 28 px | 1.2 | -0.015em | Card and block titles |
| `h4` | Heading | 700 | 19 → 21 px | 1.3 | -0.01em | Small subtitles, FAQ questions |
| `stat` | Heading | 800 | 40 → 64 px | 1.0 | -0.03em | Prices and results (tabular numbers) |
| `lead` | Body | 400 | 19 → 22 px | 1.5 | 0 | First paragraph below a heading |
| `body` | Body | 400 | 16 → 17 px | 1.6 | 0 | Paragraphs and lists |
| `body-strong` | Body | 700 | 16 → 17 px | 1.6 | 0 | Key words inside body text |
| `small` | Body | 400 | 14 px | 1.5 | 0 | Notes, dates, captions, fine print |
| `label` | Body | 700 | 12 → 13 px | 1.2 | 0.08em, uppercase | Eyebrows, labels, chips |
| `button` | Body | 700 | 16 px | 1.0 | 0.005em | Buttons and action links |

How to use a style:

- **CSS class:** `.brais-text-h1` sets family, size, weight, line height and tracking.
- **Variable:** `--brais-font-size-h1` is the size only.
- **Tailwind:** `font-heading text-h1` (`text-*` carries line height, tracking and weight).
- **JS:** `textStyle.h1` is a complete style object; `font.size.h1` is the size only.

## Social media sizes

For 1080 px wide canvases (post 1080×1350, video 1080×1920). They are in the Figma file
`tokens/typography.json` (group "Social 1080"), not in the CSS.

| Style | Font | Weight | Size | Use |
|---|---|---|---|---|
| Post title | Heading | 800 | 120 px | Instagram carousel cover, 3 to 7 words |
| Video hook | Heading | 800 | 96 px | Line in the first 2 seconds of a TikTok |
| Video captions | Heading | 800 | 64 px | 4 to 6 words per line, max 2 lines |
| Post subtitle | Body | 700 | 48 px | Short explanation below the title |
| Post body | Body | 500 | 40 px | Steps and lists in carousels |
| Signature / handle | Body | 500 | 30 px | @handle, slide number, source |

## Figma

Import `dist/tokens/typography.json` with the Tokens Studio plugin to create every text style
(groups "Web Desktop", "Web Mobile" and "Social 1080").
