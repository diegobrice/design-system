# @braispe/design-system

## 0.2.0

### Minor Changes

- cb8560d: Width axis for Bricolage Grotesque, the tokens brais.pe needs, public component properties and per-component CSS.
  
  **Fonts**
  
  - Bricolage Grotesque now keeps its width axis (`wdth` 75–100) besides optical size and weight.
    `fonts.css` declares `font-stretch: 75% 100%` and the real weight range, `200 800` (was `700 800`).
    Condensed headlines (`font-stretch: 78%`) now render condensed instead of at normal width.
    The files grow: latin 75.1 → 128.2 KB, latin-ext 29.9 → 52.4 KB. DM Sans is unchanged (400–700).
  - New width tokens: `--brais-font-width-condensed` (78%), `-compact` (85%), `-normal` (100%); JS `font.width`.
  
  **Tokens** (CSS, Tailwind, JS/TS and Figma JSON)
  
  - External colors, apart from the palette: `--brais-color-external-whatsapp` (#25D366) and
    `--brais-color-external-whatsapp-bubble` (#D9FDD3). Tailwind `bg-external-whatsapp`, JS `color.external`.
  - Hard shadow scale: `--brais-shadow-hard-xs` (3px), `-sm` (4px), `-md` (5px), `-lg` (6px), `-xl` (8px).
    `--brais-shadow-hard` is unchanged and is now an alias of `-lg`.
  - Border widths: `--brais-border-width-hairline` (1px), `-sm` (1.5px), `-md` (2px), `-lg` (2.5px), `-xl` (3px).
  - Text style `display-xl`: 52 → 128 px, condensed, line height 0.9 (`.brais-text-display-xl`, `text-display-xl`).
  - Semantic color `--brais-color-bg-accent-subtle` (yellow-100, dark: yellow-950).
  
  **Components**
  
  - Button, chip, card and FAQ read public custom properties (`--brais-button-shadow`,
    `--brais-button-lift`, `--brais-card-radius`, `--brais-faq-bg-open`…). Unset, everything looks as before.
  - New `--bold` modifiers for button, chip, card and FAQ: the brais.pe look (night border, deeper hard
    shadow, rises on hover). New button color `--white` (for brand blocks), chip colors `--surface` and `--brand`, and `.brais-floating--whatsapp`.
  - Each component is also published on its own: `@braispe/design-system/components/button.css`, etc.
    `brais.css` keeps the same rules.
  
  **JS / TS**
  
  - `iconNames` (the 33 sprite icons, readonly tuple) and the `IconName` type.
  
  **Fixes**
  
  - `icons/sprite.svg` has width, height and viewBox on its root, so Next.js can import it (the build failed).
  - New export `@braispe/design-system/brais.css`: TypeScript 6+ rejects `import "@braispe/design-system/css"`
    in Next.js because the subpath does not end in `.css`. `./css` still works.
  
  **Docs**: a Next.js section in the README, and a prominent note that a light-only site must set `<html data-theme="light">`.

## 0.1.0

First public release.

- CSS tokens (`--brais-*`) with automatic and forced dark mode, plus `.brais-text-*` text styles.
- CSS components: button, field, input, option, chip, eyebrow, alert, notification, card, price,
  checklist, testimonial, nav, hero, pattern backgrounds, FAQ, floating button, footer.
- Tailwind CSS v4 theme.
- Tokens as an ES module with TypeScript types.
- Figma / Tokens Studio JSON files.
- Self-hosted Bricolage Grotesque and DM Sans (variable woff2, latin + latin-ext).
- 33 icons in line, duotone and negative versions, plus a web sprite.
- Graphic elements: spark, bubble, shapes, patterns, annotations, illustrations, objects and mockups.
- Logo versions, avatar, app icon and favicons (trademark, all rights reserved).
