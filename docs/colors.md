# Colors

## Brand colors

These five come from the logo. With them, Brais is recognizable; the rest of the palette supports them.

| Color | Hex | Token | Use |
|---|---|---|---|
| Electric blue | `#1F3BFF` | `blue-600` | The Brais color. Buttons, links, the logo bubble, cover backgrounds. |
| Lemon yellow | `#F5E100` | `yellow-400` | The spark. Highlight one word, stickers, post backgrounds. Never as text on white. |
| Night blue | `#0A1433` | `mist-950` | Text and dark backgrounds. Replaces black everywhere. |
| Mist gray | `#E6EAF2` | `mist-100` | Page and section backgrounds. Gives air without being pure white. |
| White | `#FFFFFF` | `white` | Cards, surfaces and text on blue or night. |

Print references (CMYK): electric blue C88 M74 Y0 K0 · lemon yellow C6 M0 Y95 K0 ·
night blue C100 M88 Y35 K55 · mist gray C9 M5 Y2 K0. Electric blue is more intense on screen than
on paper: always ask for a color proof before a large print run.

### How much of each

- **55 %** white and mist gray: backgrounds and space.
- **25 %** electric blue: the color people remember.
- **12 %** night blue: text and contrast.
- **8 %** lemon yellow: the spark, what you want people to look at.

Exception: on TikTok and Instagram posts, yellow can be the full background. Text on it is always night blue.

### Why these tones

- **Electric, not bank blue.** Corporate blues are navy and serious. This one is bright with a
  violet touch: it feels digital, like a lit screen.
- **Lemon, not egg yellow.** Commercial yellow is warm, almost orange. Lemon is cooler and fresher.
- **Night blue instead of black.** No text or background uses pure black.
- **Mist instead of flat white** for backgrounds, so white cards stand out.

## Scales

Each color has 11 steps. Brand colors are fixed anchors; every other step is computed in OKLCH so
the steps look evenly spaced. `green`, `orange` and `red` share one lightness curve and are only
for status messages.

| Scale | 50 | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 | 900 | 950 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `blue` | `#F1F5FF` | `#E0EAFF` | `#C3D6FF` | `#9BB9FF` | `#6C96FF` | `#3362FF` | `#1F3BFF` | `#1530D0` | `#10289E` | `#0C1E6F` | `#081547` |
| `yellow` | `#FEFDE2` | `#FCF9C3` | `#FCF492` | `#FBEC56` | `#F5E100` | `#E9CA0D` | `#CDA600` | `#A87F00` | `#835D02` | `#614209` | `#402804` |
| `mist` | `#F3F5F9` | `#E6EAF2` | `#D2D8E3` | `#B6BECD` | `#929BAF` | `#6E798F` | `#556079` | `#3B4762` | `#273350` | `#172240` | `#0A1433` |
| `green` | `#ECFAEF` | `#D5F3DC` | `#B2E9BF` | `#84D99C` | `#4DC477` | `#00AD58` | `#008E47` | `#007238` | `#00592A` | `#00431E` | `#022B12` |
| `orange` | `#FFF3EC` | `#FFE4D3` | `#FFCDAD` | `#FEAD75` | `#F28B3A` | `#D97000` | `#B25B00` | `#914900` | `#713700` | `#562900` | `#391900` |
| `red` | `#FFF2F1` | `#FFE3E0` | `#FFCAC5` | `#FFA8A0` | `#FC7E76` | `#E85C57` | `#C83E3D` | `#A52E2E` | `#7F2424` | `#5E1E1C` | `#3D1412` |

CSS: `--brais-color-{scale}-{step}`. Tailwind: `bg-blue-600`, `text-mist-950`. JS: `color.blue[600]`.

## Semantic colors

Use these in interfaces, not the scales: they switch between light and dark mode on their own
(see [theming](theming.md)).

| Variable | Light | Dark | Use |
|---|---|---|---|
| `--brais-color-bg-page` | mist-100 | mist-950 | Page background |
| `--brais-color-bg-surface` | white | mist-900 | Cards, modals, menus |
| `--brais-color-bg-surface-alt` | mist-50 | mist-800 | Secondary areas, inputs |
| `--brais-color-bg-brand` | blue-600 | blue-600 | Brand blocks (hero, banners) |
| `--brais-color-bg-accent` | yellow-400 | yellow-400 | Highlights, stickers, badges |
| `--brais-color-bg-brand-subtle` | blue-100 | blue-950 | Chips, icons, selection |
| `--brais-color-bg-accent-subtle` | yellow-100 | yellow-950 | Soft yellow panels: open FAQ items, tips |
| `--brais-color-bg-illustration` | transparent | mist-100 | Panel behind illustrations |
| `--brais-color-text-primary` | mist-950 | mist-50 | Headings and paragraphs |
| `--brais-color-text-secondary` | mist-700 | mist-300 | Descriptions, subtitles |
| `--brais-color-text-muted` | mist-600 | mist-400 | Hints, dates, notes |
| `--brais-color-text-link` | blue-600 | blue-300 | Links inside text |
| `--brais-color-text-on-brand` | white | white | Text on electric blue |
| `--brais-color-text-on-accent` | mist-950 | mist-950 | Text on yellow |
| `--brais-color-action-primary` | blue-600 | blue-500 | Primary button |
| `--brais-color-action-primary-hover` | blue-700 | blue-600 | Primary button on hover |
| `--brais-color-action-text` | white | white | Primary button text |
| `--brais-color-border-subtle` | mist-200 | mist-800 | Dividers, card borders |
| `--brais-color-border-strong` | mist-500 | mist-500 | Input borders |
| `--brais-color-border-brand` | blue-200 | blue-800 | Secondary button border |
| `--brais-color-border-focus` | blue-600 | yellow-400 | Focus ring (keyboard) |
| `--brais-color-status-{success,warning,error,info}` | green-700 · orange-700 · red-600 · blue-600 | green-400 · orange-400 · red-400 · blue-300 | Status text and icons |
| `--brais-color-status-{…}-bg` | the `50` step | the `950` step | Status backgrounds |
| `--brais-color-shadow-hard` | mist-950 | black | Color of the hard shadow |

## External colors

Other brands' colors that a Brais page sometimes needs next to its own. **They are not Brais
colors**: use them only for that brand (a WhatsApp button, a chat mockup), never as decoration,
backgrounds or accents. They do not change with dark mode.

| Color | Hex | CSS | Tailwind | JS | Use |
|---|---|---|---|---|---|
| WhatsApp green | `#25D366` | `--brais-color-external-whatsapp` | `bg-external-whatsapp` | `color.external.whatsapp` | WhatsApp buttons and icons. Night text on it, never white |
| WhatsApp bubble | `#D9FDD3` | `--brais-color-external-whatsapp-bubble` | `bg-external-whatsapp-bubble` | `color.external.whatsappBubble` | Outgoing message bubble in chat mockups |

In Figma they are in `primitives.json` under the `external` group.

## Contrast

The build fails if any of these pairs drops below its minimum, in either mode: text on page and
surface backgrounds, links, text on brand and accent, button text, each status color on its
background (all 4.5:1), and focus ring and input borders on surfaces (3:1).

The tightest pairs today are status error on its background in light mode (4.56:1) and the input
border on surfaces in dark mode (3.58:1).

Never put yellow text on white, or white text on yellow.
