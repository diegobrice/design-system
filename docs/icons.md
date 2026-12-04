# Icons

33 custom icons, drawn for the services and topics Brais explains. Same stroke, same round caps
and the same yellow accent as the rest of the system.

## Construction

- **Grid:** 48 × 48 px with a 5 px margin; the drawing lives between 5 and 43.
- **Stroke:** 3 px, round caps and joins. It scales with the icon.
- **Colors:** night-blue outline + lemon-yellow fill (duotone). In the negative version, a white outline.
- **Minimum sizes:** 24 px for line icons, 32 px or more for duotone, 64 px inside a container.
- **Container:** rounded square in `blue-100`, radius = ¼ of the side.

## Variants

| Folder | Look | Use |
|---|---|---|
| `icons/duotone/` | Night outline + yellow fill | Default, on light backgrounds |
| `icons/line/` | Night outline only | Small sizes, dense UI |
| `icons/negative/` | White outline + yellow fill | On blue or night backgrounds |
| `icons/sprite.svg` | Duotone, color from CSS | Web (see below) |

## Names

web · app · laptop · tablet · code · automation · flow · ai · bot · chat · reply · notification ·
search · store · sales · reports · customers · time · money · card · mail · calendar · appointment ·
location · document · security · support · idea · review · cart · check · click · arrow

In JS/TS the same list is exported as `iconNames` (a readonly tuple), and `IconName` is the
union of its values:

```ts
import { iconNames, type IconName } from "@braispe/design-system";
iconNames.length; // 33
const name: IconName = "chat"; // "chta" is a type error
```

## On the web: the sprite

`sprite.svg` holds every icon as a `<symbol id="brais-icon-{name}">`. The outline takes the text
color (`currentColor`) and the fill takes `--brais-icon-accent` (yellow by default).

Serve the file (copy it to your public folder or let your bundler emit it) and reference it:

```html
<svg class="brais-icon" aria-hidden="true"><use href="/icons/sprite.svg#brais-icon-chat"></use></svg>
```

### Colors: `currentColor` and `--brais-icon-accent`

Each symbol draws its outline with `currentColor` and its fill with
`var(--brais-icon-accent, #F5E100)`. Both are inherited, so you color an icon from its parent or
from the `<svg>` itself; a `<use>` reference cannot be styled from inside.

```css
.my-card  { color: var(--brais-color-text-primary); --brais-icon-accent: var(--brais-color-bg-accent); }
.on-brand { color: #fff; --brais-icon-accent: var(--brais-color-yellow-400); }  /* on electric blue */
.on-yellow { --brais-icon-accent: #fff; }                                         /* on a yellow block */
```

```html
<svg class="brais-icon" style="--brais-icon-accent: var(--brais-color-external-whatsapp)" aria-hidden="true">
  <use href="/icons/sprite.svg#brais-icon-chat"></use>
</svg>
```

Without the variable the accent is lemon yellow. Decorative icons get `aria-hidden="true"`; an icon
that carries meaning on its own gets `role="img"` and `aria-label`.

### A typed `<Icon>` component (React / Next.js)

```tsx
import sprite from "@braispe/design-system/icons/sprite.svg"; // Next.js emits it, same origin
import type { IconName } from "@braispe/design-system";

export function Icon({ name, label }: { name: IconName; label?: string }) {
  return (
    <svg className="brais-icon" role={label ? "img" : undefined} aria-label={label} aria-hidden={label ? undefined : true}>
      <use href={`${sprite.src}#brais-icon-${name}`} />
    </svg>
  );
}
```

Without a bundler that imports SVGs, copy `sprite.svg` to `public/` and use `/sprite.svg#brais-icon-${name}`.

`<use>` only loads external files from the same origin. To use the sprite cross-origin, inline it
once in the page (`<body>` start) and reference `#brais-icon-chat` without a file name.

## Single files

Each icon is also a standalone SVG with fixed colors, for Figma, Canva, `<img>` tags or imports:

```js
import chatUrl from "@braispe/design-system/icons/duotone/chat.svg";
```

## Missing an icon?

For interface glyphs (menus, arrows, close) use [Lucide](https://lucide.dev): same round-line style,
2 px stroke at 24 px. Any service or content icon should be drawn with the rules above and added
to `scripts/elements.py`.
