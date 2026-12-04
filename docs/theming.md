# Theming and dark mode

> **A light-only brand site must set `<html data-theme="light">`.** Without it, the semantic
> tokens (`--brais-color-bg-page`, `--brais-color-text-primary`, the components…) switch to dark
> on any visitor whose operating system is in dark mode, while your own fixed colors (the blue
> hero, yellow blocks) stay as they are. brais.pe is such a site.

## How it works

`tokens.css` (also inside `brais.css`) defines the semantic colors three times:

1. `:root, [data-theme="light"]`: light values (the default).
2. `[data-theme="dark"]`: dark values, forced.
3. `@media (prefers-color-scheme: dark)` on `:root:not([data-theme="light"])`: dark values when the
   operating system asks for them and nothing forces light.

Each block also sets `color-scheme`, so native form controls and scrollbars follow the mode.

## Choosing a mode

| Goal | Markup |
|---|---|
| Follow the system (default) | nothing |
| Always light | `<html data-theme="light">` |
| Always dark | `<html data-theme="dark">` |
| One dark section on a light page | `<section data-theme="dark">` |

Both attributes work on any element: a dark band inside a light page, or a light card inside a
dark page, only needs the attribute on that block. The values are redeclared on the element, so
its children inherit them.

A minimal toggle:

```js
const root = document.documentElement;
toggle.addEventListener("click", () => {
  const dark = root.dataset.theme === "dark" ||
    (!root.dataset.theme && matchMedia("(prefers-color-scheme: dark)").matches);
  root.dataset.theme = dark ? "light" : "dark";
});
```

## Mode-specific content

```html
<img class="brais-light-only" src="…/logos/logo-color.svg" alt="Brais">
<img class="brais-dark-only" src="…/logos/logo-negative.svg" alt="Brais">
```

## Rules

- Build interfaces with semantic tokens (`--brais-color-bg-surface`, `--brais-color-text-primary`).
  Use the scales (`--brais-color-blue-600`) only for things that must not change with the mode,
  such as the brand blue of a hero.
- Illustrations and objects have night-blue outlines. In dark mode put them on
  `--brais-color-bg-illustration` (a light panel) with `--brais-illustration-padding`, as
  `.brais-hero__visual` does.
- The hard shadow turns black in dark mode (`--brais-color-shadow-hard`).
- External colors (`--brais-color-external-whatsapp`…) never change with the mode.

## Tailwind

The Tailwind theme only contains the scales, which do not change with the mode. For mode-aware
colors in Tailwind, use the CSS variables: `bg-(--brais-color-bg-surface)`, or import
`tokens.css` and map them in your own `@theme`.

## JavaScript

`theme.light` and `theme.dark` hold the same semantic colors resolved to hex, for canvases,
charts, emails or native apps that cannot read CSS variables.
