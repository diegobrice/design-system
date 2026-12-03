# @braispe/design-system

The design system behind [brais.pe](https://brais.pe): color and type tokens, ready-made CSS
components with light and dark mode, a Tailwind CSS v4 theme, the same tokens for JavaScript,
33 custom icons and the brand's graphic elements.

```sh
npm install @braispe/design-system
```

> The code is MIT licensed. The Brais name and logo are not: see [TRADEMARK.md](TRADEMARK.md).

## Quick start

### Plain CSS

```css
@import "@braispe/design-system/fonts.css"; /* self-hosted Bricolage Grotesque + DM Sans */
@import "@braispe/design-system/css";       /* tokens + base + components */
```

```html
<body class="brais-base">
  <p class="brais-eyebrow">Webs · Apps · Automations</p>
  <h1 class="brais-text-h1">Your business online, <span class="brais-highlight">no fuss</span></h1>
  <a class="brais-button" href="#">Write me on WhatsApp</a>
  <a class="brais-button brais-button--secondary" href="#">See prices</a>
</body>
```

Only need the variables? Import `@braispe/design-system/tokens.css` instead of `/css`.

From a CDN, without a build step:

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@braispe/design-system@0/dist/css/fonts.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@braispe/design-system@0/dist/css/brais.css">
```

### Tailwind CSS v4

```css
@import "tailwindcss";
@import "@braispe/design-system/fonts.css";
@import "@braispe/design-system/tailwind.css";
```

```html
<h1 class="font-heading text-h1 text-mist-950">…</h1>
<button class="rounded-full bg-blue-600 px-6 text-button text-white shadow-hard">…</button>
```

With Vite (`@tailwindcss/vite`) or PostCSS the font files are bundled automatically. The
standalone Tailwind CLI inlines `fonts.css` without rewriting its `url()`s, so with the CLI load
the fonts separately instead: a `<link>` to `fonts.css` (from your `node_modules` copy or the CDN
above) next to the CSS that Tailwind outputs.

The theme **replaces** Tailwind's default palette with the Brais scales (`blue`, `yellow`, `mist`,
`green`, `orange`, `red`, `white`) and adds the type scale (`text-display` … `text-button`),
radii, breakpoints, shadows (`shadow-soft`, `shadow-medium`, `shadow-hard`) and easing curves.

### JavaScript / TypeScript

```js
import { color, theme, textStyle, space } from "@braispe/design-system";

color.blue[600];          // "#1F3BFF"
theme.dark.text.primary;  // "#F3F5F9"
textStyle.h1;             // { fontFamily, fontSize, fontWeight, lineHeight, letterSpacing }
```

Every value is typed as a literal, so editors autocomplete and show the actual color.
The package is ESM only.

## Dark mode

Semantic tokens (`--brais-color-*`) switch automatically with the operating system.
To force a mode, set `data-theme` on `<html>` or on any container:

```html
<html data-theme="dark">        <!-- always dark -->
<section data-theme="light">    <!-- this block always light -->
```

Components only use semantic tokens, so they need no extra classes. Use `.brais-light-only`
and `.brais-dark-only` to show content in one mode only.

## What's inside

| Import | File | Contents |
|---|---|---|
| `@braispe/design-system` | `dist/js/index.js` | Tokens as an ES module with `.d.ts` types |
| `@braispe/design-system/css` | `dist/css/brais.css` | Tokens + base styles + components |
| `@braispe/design-system/tokens.css` | `dist/css/tokens.css` | CSS variables and text styles only |
| `@braispe/design-system/fonts.css` | `dist/css/fonts.css` | `@font-face` rules for the bundled fonts |
| `@braispe/design-system/tailwind.css` | `dist/css/tailwind.css` | Tailwind CSS v4 `@theme` |
| `@braispe/design-system/tokens/*` | `dist/tokens/*.json` | Figma / Tokens Studio files |
| `@braispe/design-system/icons/*` | `dist/icons/` | `sprite.svg` and single icons in `line/`, `duotone/`, `negative/` |
| `@braispe/design-system/elements/*` | `dist/elements/` | Spark, bubble, shapes, patterns, annotations, illustrations, objects |
| `@braispe/design-system/logos/*` | `dist/logos/` | Logo versions, avatar, app icon (trademark) |
| `@braispe/design-system/favicons/*` | `dist/favicons/` | `favicon.svg` and PNG favicons / app icons (trademark) |
| `@braispe/design-system/fonts/*` | `dist/fonts/` | Variable woff2 files + OFL licenses |

## Naming

Everything is namespaced with `brais`, category first:

- Variables: `--brais-color-blue-600`, `--brais-color-text-primary`, `--brais-font-size-h1`,
  `--brais-space-4`, `--brais-radius-lg`, `--brais-shadow-hard`, `--brais-duration-fast`.
- Classes: `.brais-button`, `.brais-button--secondary`, `.brais-card__icon` (BEM).
- Icons in the sprite: `#brais-icon-chat`.

## Documentation

- [Colors](docs/colors.md) · [Typography](docs/typography.md) · [Tokens](docs/tokens.md)
- [Components](docs/components.md) · [Theming and dark mode](docs/theming.md)
- [Icons](docs/icons.md) · [Graphic elements](docs/elements.md) · [Logo](docs/logo.md)
- [Contributing and building](CONTRIBUTING.md)

## License

- Code, tokens, icons and graphic elements: [MIT](LICENSE).
- Brais name, logos and favicons: all rights reserved, see [TRADEMARK.md](TRADEMARK.md).
- Fonts: SIL Open Font License 1.1 (`dist/fonts/OFL-*.txt`).
