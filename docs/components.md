# Components

Load `@braispe/design-system/brais.css` (plus `fonts.css`). Every component is a set of CSS classes
prefixed `brais-` with BEM elements (`__`) and modifiers (`--`). They only use semantic tokens,
so they work in light and dark mode without extra classes.

Wrap the page (or a section) in `.brais-base` to get the page background, body font and
`box-sizing: border-box`.

## Loading only some components

`brais.css` has every component. To load fewer, import the tokens and then the components you use
from `components/` (each file is the same CSS as in `brais.css`):

```css
@import "@braispe/design-system/fonts.css";
@import "@braispe/design-system/tokens.css";              /* always first */
@import "@braispe/design-system/components/base.css";     /* .brais-base, .brais-icon, utilities */
@import "@braispe/design-system/components/button.css";
@import "@braispe/design-system/components/faq.css";
```

Files: `base`, `button`, `form`, `chip`, `eyebrow`, `alert`, `notification`, `pattern`, `card`
(with `.brais-price`), `checklist`, `testimonial` (with `.brais-avatar`), `nav`, `hero`, `faq`,
`floating`, `footer`. Don't load `brais.css` and component files together: the rules would be duplicated.

## Customizing: public custom properties

Button, chip, card and FAQ read public custom properties (`--brais-{component}-*`). They are unset
by default, so nothing changes until you set one. Set them on `:root`, on a section or on your own
class; they are inherited. Properties whose names start with `--_` are private: don't set them.

```css
/* every button on the page: thicker night border, rises 3 px on hover */
:root {
  --brais-button-border-width: var(--brais-border-width-xl);
  --brais-button-border-color: var(--brais-color-text-primary);
  --brais-button-shadow: var(--brais-shadow-hard-md);
  --brais-button-shadow-hover: var(--brais-shadow-hard-xl);
  --brais-button-lift: 3px;
}
```

The `--bold` modifiers are presets of these properties: the look of brais.pe (night borders,
deeper hard shadows, elements that rise on hover).

## Buttons

Always pill-shaped, DM Sans Bold. The primary button carries the hard shadow and "sinks" when pressed.

```html
<a class="brais-button" href="#">Get my website</a>
<a class="brais-button brais-button--secondary" href="#">See examples</a>
<a class="brais-button brais-button--accent" href="#">New! Automate</a>
<a class="brais-button brais-button--text" href="#">Read more</a>

<a class="brais-button" href="#"><svg class="brais-icon"><use href="/icons/sprite.svg#brais-icon-chat"/></svg>Write me on WhatsApp</a>
<button class="brais-button brais-button--secondary brais-button--icon" type="button" aria-label="Next">…</button>
```

| Modifier | Effect |
|---|---|
| `--secondary` | Outline, no shadow |
| `--accent` | Yellow background |
| `--white` | White background, night text, in both modes: for blue, yellow or night blocks |
| `--text` | Text link with a hover background |
| `--sm` / `--lg` | 40 px / 56 px high (default 48 px) |
| `--block` | Full width |
| `--icon` | Square, icon only (add `aria-label`) |
| `--bold` | 3 px night border, 5 px hard shadow; rises 3 px with an 8 px shadow on hover. Combine with any color and size |

| Public property | Default | |
|---|---|---|
| `--brais-button-border-width` | 2px | |
| `--brais-button-border-color` | per variant (transparent, blue-200 on `--secondary`) | |
| `--brais-button-shadow` | `--brais-shadow-hard` (`hard-sm` on `--sm`, none on `--secondary`) | At rest |
| `--brais-button-shadow-hover` | the rest shadow | |
| `--brais-button-lift` | 0px | How far it rises on hover |
| `--brais-button-shadow-active` | 0 2px 0 | While pressed |
| `--brais-button-press` | 4px | How far it sinks when pressed |

They reach every variant, `--secondary` included, except `--text` and disabled buttons, which never
get a border, a shadow or movement. To change one variant only, set the property on it:
`.brais-button--secondary { --brais-button-shadow: none; }`.

States: `disabled` or `aria-disabled="true"` for disabled, `aria-busy="true"` shows a spinner.

**Do:** one primary button per screen; labels that say what happens ("Get my website", "See prices").
**Don't:** two primary buttons side by side, generic labels ("Submit", "Click here"), all-caps text.

## Forms

Tall fields (48 px, easy to tap), label always visible above, hints in plain words.

```html
<div class="brais-field">
  <label class="brais-label" for="name">Your name</label>
  <input class="brais-input" id="name" autocomplete="name">
</div>

<div class="brais-field">
  <label class="brais-label" for="phone">Your WhatsApp</label>
  <div class="brais-prefix"><span>+51</span><input class="brais-input" id="phone" inputmode="tel"></div>
  <p class="brais-hint">I'll write to you here, no surprise calls.</p>
</div>

<div class="brais-field">
  <label class="brais-label" for="msg">Tell me more <span class="brais-optional">(optional)</span></label>
  <textarea class="brais-input" id="msg"></textarea>
</div>

<label class="brais-option"><input type="radio" name="contact" checked> WhatsApp</label>
<label class="brais-option"><input type="checkbox"> I agree to be contacted</label>
```

- `.brais-input` also styles `<select>` and `<textarea>`.
- Validation: add `.brais-field--error` or `.brais-field--success` to the field; the hint takes the
  status color. Pair it with `aria-invalid` and `aria-describedby`.
- Error messages say what happened and how to fix it, without blame: "Missing digits: your WhatsApp has 9."

## Chips, eyebrows and alerts

```html
<span class="brais-chip">Website</span>
<span class="brais-chip brais-chip--accent">New</span>
<span class="brais-chip brais-chip--night">Plain words</span>
<span class="brais-chip brais-chip--success">Paid</span>
<span class="brais-chip brais-chip--warning">Pending</span>
<span class="brais-chip brais-chip--error">Overdue</span>

<p class="brais-eyebrow">Webs · Apps · Automations</p>

<div class="brais-alert brais-alert--success" role="status">
  <svg class="brais-icon"><use href="/icons/sprite.svg#brais-icon-check"/></svg>
  <div><strong>Done!</strong>Your message arrived. I'll reply today on WhatsApp.</div>
</div>
```

Chip modifiers: `--accent`, `--night`, `--surface` (white), `--brand` (electric blue), the status
colors, and `--bold`: the "sticker" look, a 2.5 px night border with a 3 px hard shadow, slightly
larger. Combine it with a color: `brais-chip brais-chip--surface brais-chip--bold`.
Public properties: `--brais-chip-border-width` (0px), `--brais-chip-border-color` (transparent),
`--brais-chip-shadow` (none).

Alert modifiers: `--success`, `--warning`, `--error`, `--info` (default). Use `role="alert"` for errors.

### Notification

A floating card with a hard shadow, to place over photos, mockups or the hero. Two or three at most.

```html
<div class="brais-notification">
  <svg class="brais-icon"><use href="/icons/sprite.svg#brais-icon-calendar"/></svg>
  <div><strong>New booking</strong><small>Today, 4:00 p.m.</small></div>
</div>
```

## Cards

White surface (night blue in dark mode), 24 px corners and a soft shadow. Cards use container
queries, so titles scale with the card, not the viewport.

```html
<a class="brais-card" href="#">
  <span class="brais-card__icon"><svg>…</svg></span>
  <h3>Your website</h3>
  <p>Get found on Google and get messages straight to WhatsApp.</p>
  <span class="brais-card__footer"><span class="brais-chip">From 7 days</span></span>
</a>
```

| Class | Use |
|---|---|
| `.brais-card--featured` | Dark border + hard shadow (the plan you want people to pick) |
| `.brais-card--brand` | Electric blue background, white text |
| `.brais-card--bold` | 3 px night border, 8 px hard shadow; as a link it rises 6 px with a 14 px shadow |
| `.brais-card__spark` | A spark SVG pinned to the top-right corner |
| `.brais-price` | Big price figure; put the unit in `<small>` |
| `.brais-checklist` | List with yellow check bullets |

Public properties (they override `--featured` and `--brand` too): `--brais-card-border-width`,
`--brais-card-border-color`, `--brais-card-radius` (24px), `--brais-card-shadow`,
`--brais-card-shadow-hover` and `--brais-card-lift` (4px; the last two only on link cards).

### Testimonial

```html
<figure class="brais-testimonial">
  <blockquote class="brais-testimonial__bubble">"Now my WhatsApp answers itself and I get to bake."</blockquote>
  <figcaption class="brais-testimonial__author">
    <span class="brais-avatar" aria-hidden="true">R</span>
    <span><b>Sample client</b><span>Bakery · Tacna</span></span>
  </figcaption>
</figure>
```

## Navigation

Logo on the left, four links at most and the WhatsApp button on the right. It adapts to the
width of its container (`.brais-nav-zone`): under 760 px the links hide behind a menu button.

```html
<div class="brais-nav-zone">
  <nav class="brais-nav" aria-label="Main">
    <a class="brais-nav__logo" href="/">
      <img class="brais-light-only" src="…/logos/logo-color.svg" alt="Brais, home">
      <img class="brais-dark-only" src="…/logos/logo-negative.svg" alt="Brais, home">
    </a>
    <ul class="brais-nav__links" id="menu">
      <li><a href="/" aria-current="page">Home</a></li>
      <li><a href="/services">Services</a></li>
      <li class="brais-nav__cta-mobile"><a class="brais-button brais-button--block" href="#">Write me on WhatsApp</a></li>
    </ul>
    <a class="brais-button brais-button--sm brais-nav__cta" href="#">Write me</a>
    <button class="brais-nav__menu" type="button" aria-expanded="false" aria-controls="menu" aria-label="Open menu">…</button>
  </nav>
</div>
```

The package ships no JavaScript for the menu. Toggle it yourself:

```js
menuButton.addEventListener("click", () => {
  const open = nav.dataset.open !== "true";
  nav.dataset.open = open;
  menuButton.setAttribute("aria-expanded", open);
});
```

## Hero

Eyebrow, a title with one highlighted word, a supporting line, up to two buttons and an object
or illustration. Two versions: on mist (default) and on blue (`--brand`).

```html
<div class="brais-hero-zone">
  <header class="brais-hero">
    <div class="brais-hero__text">
      <p class="brais-eyebrow">Webs · Apps · Automations</p>
      <h1 class="brais-hero__title">Your business online, <span class="brais-highlight">no fuss</span></h1>
      <p class="brais-hero__subtitle">I build your website and teach you to update your prices yourself.</p>
      <div class="brais-hero__actions">
        <a class="brais-button brais-button--lg" href="#">Write me on WhatsApp</a>
        <a class="brais-button brais-button--lg brais-button--secondary" href="#">See prices</a>
      </div>
      <p class="brais-hero__note">Reply in less than 24 hours</p>
    </div>
    <div class="brais-hero__visual"><img src="…/elements/objects/laptop.svg" alt=""></div>
  </header>
</div>
```

In dark mode the visual sits on a light panel, because illustrations have night-blue outlines.

## Pattern backgrounds

For closing blocks, section covers and banners. Always put a solid block with the text on top.

```html
<div class="brais-pattern-bg">…</div>          <!-- blue -->
<div class="brais-pattern-bg--mist">…</div>    <!-- mist -->
<div class="brais-pattern-bg--night">…</div>   <!-- night -->
```

The pattern SVGs are referenced relative to the CSS (`../elements/patterns/`), so bundlers and
CDNs resolve them as long as you load `brais.css` from the package.

## FAQ, floating button and footer

```html
<div class="brais-faq">
  <details><summary>How long does a website take?</summary><div>About 7 days…</div></details>
</div>

<a class="brais-floating" href="https://wa.me/…" aria-label="Write me on WhatsApp">…</a>
<a class="brais-floating brais-floating--whatsapp" href="https://wa.me/…">…Write me</a>

<footer class="brais-footer">
  <div class="brais-footer__top">
    <div class="brais-footer__brand"><img src="…/logos/logo-tagline-negative.svg" alt="Brais"><p>…</p></div>
    <div><h4>Services</h4><ul><li><a href="#">Websites</a></li></ul></div>
  </div>
  <div class="brais-footer__bottom"><span>© 2026 Brais</span><span>@brais.pe</span></div>
</footer>
```

FAQ modifier `--bold`: 3 px night border, 24 px corners, soft yellow background and a 5 px hard
shadow when open, yellow toggle. Public properties: `--brais-faq-border-width`,
`--brais-faq-border-color`, `--brais-faq-radius`, `--brais-faq-bg`, `--brais-faq-bg-open` and
`--brais-faq-shadow-open`.

`.brais-floating--whatsapp` paints the floating button WhatsApp green (an [external color](colors.md#external-colors))
with night text and border. Use it only for links that open WhatsApp.

## Utilities

| Class | Use |
|---|---|
| `.brais-base` | Page background, body font, border-box |
| `.brais-container` | Centered content up to `--brais-content-width` with side gutters |
| `.brais-highlight` | One word on a yellow marker (the brand highlight) |
| `.brais-icon` | Sizes an inline SVG icon to the text (1.5em) |
| `.brais-text-{display-xl,display,h1,h2,h3,h4,stat,lead,body,body-strong,small,label,button}` | Text styles |
| `.brais-light-only` / `.brais-dark-only` | Show only in one mode |

`prefers-reduced-motion` is respected inside `.brais-base`.
