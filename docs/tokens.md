# Tokens

Tokens are the named values of the brand: colors, sizes, spacing, corners, shadows and motion.
They are generated from one source (`scripts/`), so CSS, Tailwind, JavaScript and Figma always agree.

## Naming

`--brais-` + category + name, category first:

```
--brais-color-blue-600          color primitive
--brais-color-text-primary      semantic color (switches with dark mode)
--brais-font-heading            font stack
--brais-font-size-h1            type size
--brais-space-4                 spacing
--brais-radius-lg               corner radius
--brais-border-width-xl         border width
--brais-control-height-md       button / field height
--brais-shadow-hard-md          shadow
--brais-duration-fast           motion duration
--brais-ease-out                easing curve
--brais-content-width           layout
```

Colors are in [colors](colors.md) and type in [typography](typography.md).

## Spacing

Everything is spaced in multiples of 4 px.

| Token | Value | | Token | Value |
|---|---|---|---|---|
| `--brais-space-1` | 0.25rem (4 px) | | `--brais-space-8` | 2rem (32 px) |
| `--brais-space-2` | 0.5rem (8 px) | | `--brais-space-10` | 2.5rem (40 px) |
| `--brais-space-3` | 0.75rem (12 px) | | `--brais-space-12` | 3rem (48 px) |
| `--brais-space-4` | 1rem (16 px) | | `--brais-space-16` | 4rem (64 px) |
| `--brais-space-5` | 1.25rem (20 px) | | `--brais-space-20` | 5rem (80 px) |
| `--brais-space-6` | 1.5rem (24 px) | | `--brais-space-24` | 6rem (96 px) |

In Tailwind the base unit is the same (`--spacing: 0.25rem`), so `p-4` = `--brais-space-4`.

## Radii

| Token | Value | Use |
|---|---|---|
| `--brais-radius-xs` | 6px | Checkboxes |
| `--brais-radius-sm` | 10px | Small elements, square tags |
| `--brais-radius-md` | 16px | Form fields, alerts, icon containers |
| `--brais-radius-lg` | 24px | Cards |
| `--brais-radius-xl` | 32px | Large blocks, hero, modals |
| `--brais-radius-pill` | 999px | Buttons, chips, tag bubbles |

There is no 28 px step: it would sit between `lg` and `xl` with no role of its own. Cards use
`lg`; a page that wants rounder cards can set `--brais-card-radius` (see [components](components.md)).

## Border widths

| Token | Value | Use |
|---|---|---|
| `--brais-border-width-hairline` | 1px | Dividers, card borders at rest |
| `--brais-border-width-sm` | 1.5px | Inputs and form controls |
| `--brais-border-width-md` | 2px | Outlined components: buttons, alerts, notifications, featured card |
| `--brais-border-width-lg` | 2.5px | Bold small elements: stickers, icon boxes, check marks |
| `--brais-border-width-xl` | 3px | Bold large elements: `--bold` buttons, cards and FAQ |

The border color of "bold" elements is `--brais-color-text-primary` (night blue; light in dark mode).
JS: `borderWidth.xl`. Tailwind: use the width directly (`border-3`, `border-[2.5px]`).

## Control heights

`--brais-control-height-sm` 40px · `-md` 48px (default) · `-lg` 56px. Buttons and fields share them.

## Shadows

| Token | Use |
|---|---|
| `--brais-shadow-soft` | Cards at rest |
| `--brais-shadow-medium` | Card hover, dropdown menus |
| `--brais-shadow-hard` | The Brais signature: a solid night-blue block under primary buttons. Alias of `--brais-shadow-hard-lg` |

Hard shadows are a solid block offset straight down, in `--brais-color-shadow-hard` (night blue;
black in dark mode). The scale follows the size of the element:

| Token | Value | Use |
|---|---|---|
| `--brais-shadow-hard-xs` | 0 3px 0 | Stickers and small badges |
| `--brais-shadow-hard-sm` | 0 4px 0 | Small buttons, alerts, notifications |
| `--brais-shadow-hard-md` | 0 5px 0 | Bold buttons at rest, open FAQ items |
| `--brais-shadow-hard-lg` | 0 6px 0 | Primary buttons (`--brais-shadow-hard`) |
| `--brais-shadow-hard-xl` | 0 8px 0 | Featured cards, bold buttons on hover |

When an element rises on hover, grow its shadow by the same amount (5 px + 3 px lift = 8 px), so
the shadow's bottom edge stays put. JS: `shadow.hardMd`. Tailwind: `shadow-hard-md`.

Soft shadows are built from `--brais-shadow-rgb`, so they turn black in dark mode.

## Motion

| Token | Value | Use |
|---|---|---|
| `--brais-duration-fast` | 120ms | Hover, press |
| `--brais-duration-medium` | 200ms | Open, expand |
| `--brais-duration-slow` | 320ms | Section entrances |
| `--brais-ease-out` | cubic-bezier(.2, .8, .2, 1) | Almost everything: starts fast, settles softly |
| `--brais-ease-bounce` | cubic-bezier(.34, 1.56, .64, 1) | Playful details (a badge appears, the spark) |

## Layout and breakpoints

| Token | Value |
|---|---|
| `--brais-content-width` | 1200px |
| `--brais-prose-width` | 65ch |
| `--brais-gutter` | clamp(16px, 4vw, 32px) |

Breakpoints (min-width): `sm` 640 px · `md` 768 px · `lg` 1024 px · `xl` 1280 px.
They are in Tailwind (`--breakpoint-*`) and JS (`breakpoint.md === 768`). CSS custom properties
cannot be used inside media queries, so there are no `--brais-breakpoint-*` variables.

## Formats

| Format | File | Notes |
|---|---|---|
| CSS | `dist/css/tokens.css` | All variables + `.brais-text-*` classes, light and dark |
| Tailwind v4 | `dist/css/tailwind.css` | `@theme` block; replaces the default color palette |
| JavaScript | `dist/js/index.js` | `color`, `theme`, `font`, `textStyle`, `space`, `radius`, `borderWidth`, `controlHeight`, `shadow`, `motion`, `layout`, `breakpoint`, `iconNames` (+ type `IconName`) |
| Figma | `dist/tokens/primitives.json`, `theme-light.json`, `theme-dark.json`, `dimensions.json` | W3C design tokens format (Figma Variables import). `dimensions.json` also has `border-width`, `shadow-hard-offset` and `font-width` |
| Tokens Studio | `dist/tokens/typography.json` | Text styles |
