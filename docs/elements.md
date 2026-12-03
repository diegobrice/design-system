# Graphic elements

The pieces that make something look like Brais even without the logo: round shapes, night-blue
outlines, flat colors and a yellow spark where the important thing is. All are SVG in
`dist/elements/`, and drag straight into Figma or Canva.

The brand has no illustrated character. The friendly "translator" role is played by the spark,
the bubble and the concept illustrations. The bot in `objects/` is an object, not a character.

## Spark · `elements/spark/`

The signature element: a four-point star with curved sides. It stands for the spark of a good idea
and for AI, without robots or glowing brains.

- Mark what has AI: a service, a feature, a fact.
- As an accent next to a title or button: at most 1 large + 2 small per piece.
- In the corner of cards, carousel covers and video thumbnails (`.brais-card__spark`).

Files: `spark-yellow.svg`, `spark-blue.svg`, `spark-night.svg`, `spark-white.svg`.

## Bubble · `elements/bubble/`

The same shape as the logo bubble, with the tail at the bottom left. It is the voice of Brais: a
frame for tags, questions, quotes and testimonials. Corners and tail always scale together.

- **Do:** short text inside (1 to 6 words), centered, in Bricolage. Tail at the bottom left; for a
  reply in a chat it can be mirrored to the right.
- **Don't:** long paragraphs inside, tail on top or elsewhere, a border in another color, shadows.

Files: `bubble-blue.svg`, `bubble-yellow.svg`, `bubble-white.svg`, `bubble-night.svg`.

## Shapes · `elements/shapes/`

Soft organic blobs (`shape-1.svg` … `shape-6.svg`). They go behind icons, illustrations or photos to
add warmth and separate them from the background. Never behind text.

## Patterns · `elements/patterns/`

Seamless 360 × 240 tiles of filled icon silhouettes: `pattern-blue.svg`, `pattern-mist.svg`,
`pattern-night.svg`. Used by `.brais-pattern-bg`. Always place a solid block with the text on top.

## Annotations · `elements/annotations/`

Hand-drawn marks to explain: `underline`, `squiggle`, `circle`, `arrow`, `sparkles`, each in
`-yellow`, `-blue` and `-night`. Use one per idea.

## Illustrations · `elements/illustrations/`

Concept illustrations (480 × 360, 6 px night-blue stroke, flat colors): `your-website.svg`,
`automate.svg`, `ai-made-simple.svg`.

## Objects · `elements/objects/`

Devices and scenes in the same style (480 × 360):

| Object | Use |
|---|---|
| `laptop` | Main mockup to show a website |
| `tablet` | Digital menu, catalog or order panel |
| `phone` | Messages that answer themselves |
| `browser` | Frame for screenshots and before/after |
| `bot` | Chatbots and automatic replies |
| `flow` | An automation in 3 steps |
| `business` | The client: the corner store, the café, the shop |
| `notifications` | Loose cards to place around devices |
| `calendar` | Automatic bookings and appointments |
| `results` | One click and the chart goes up |

- `objects/*.svg`: with the background blob.
- `objects/transparent/*.svg`: without it.
- `objects/mockups/{laptop,tablet,phone,browser}-empty.svg`: blank screen with `id="screen"`, to
  drop a screenshot into.
- `objects/notifications/{booking,order,payment,customers,appointment}.svg`: single notification cards.

The words drawn inside objects and notifications are in Spanish on purpose: they are sample
content for Brais's Spanish-speaking audience.
