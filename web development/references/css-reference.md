# CSS Reference — At-Rules, Selectors, Functions, Properties

> CSS is a stylesheet language — it has no "functions" in the programming sense.
> What it does have: **at-rules**, **selectors**, **functions inside values**, **properties**, and **units**.
> This is a working map of the language, grouped by purpose.

---

## 1. At-Rules

| At-rule | What it does |
|---|---|
| `@charset "utf-8";` | Declares stylesheet encoding (must be first). |
| `@import url(...)` | Imports another stylesheet (with optional media/supports/layer). |
| `@namespace` | Binds XML namespaces for selectors. |
| `@media` | Conditional styles by viewport, media type, features. |
| `@supports` | Feature detection: apply only if a property/value is supported. |
| `@font-face` | Defines a custom font family. |
| `@keyframes` | Defines animation steps. |
| `@page` | Page settings for print (`size`, `margin`, `@top-center`). |
| `@layer` | Declares cascade layers to control specificity order. |
| `@container` | Styles based on a container's size (container queries). |
| `@property` | Registers a custom property with syntax, inheritance, initial value. |
| `@scope` | Scopes selectors to part of the DOM. |
| `@starting-style` | Defines the "before" state for entry transitions. |
| `@counter-style` | Defines custom list counter styles. |
| `@font-feature-values` | Defines named sets of OpenType features. |
| `@view-transition` | Opts into cross-document view transitions. |

## 2. Selectors

| Selector | Meaning |
|---|---|
| `*` | Every element. |
| `div` | Type / tag selector. |
| `.card` | Class selector. |
| `#nav` | ID selector. |
| `[attr]`, `[attr="x"]`, `[attr^="x"]`, `[attr$="x"]`, `[attr*="x"]`, `[attr~="x"]`, `[attr\|="x"]` | Attribute selectors (exists, exact, prefix, suffix, contains, word, lang/dash). |
| `[attr i]` / `[attr s]` | Case-insensitive / case-sensitive attribute match. |

### Combinators
| Combinator | Meaning |
|---|---|
| `A B` | Descendant. |
| `A > B` | Direct child. |
| `A + B` | Next sibling. |
| `A ~ B` | Any following sibling. |
| `A \|\| B` | Column combinator (tables). |
| `&` | Nesting selector. |

### Pseudo-classes
**Structural:** `:root`, `:empty`, `:first-child`, `:last-child`, `:only-child`,
`:first-of-type`, `:last-of-type`, `:only-of-type`, `:nth-child()`, `:nth-last-child()`,
`:nth-of-type()`, `:nth-last-of-type()`.
**Logical:** `:is()`, `:where()`, `:not()`, `:has()`.
**State:** `:hover`, `:active`, `:focus`, `:focus-visible`, `:focus-within`, `:visited`,
`:link`, `:target`, `:target-within`, `:checked`, `:indeterminate`, `:default`,
`:disabled`, `:enabled`, `:required`, `:optional`, `:valid`, `:invalid`, `:in-range`,
`:out-of-range`, `:placeholder-shown`, `:read-only`, `:read-write`, `:user-invalid`,
`:user-valid`, `:autofill`, `:open`, `:closed`, `:popover-open`, `:modal`,
`:fullscreen`, `:picture-in-picture`, `:defined`, `:playing`, `:paused`, `:muted`,
`:seeking`, `:buffering`, `:stalled`, `:volume-locked`.
**Language/direction:** `:lang()`, `:dir()`.
**Other:** `:scope`, `:host`, `:host()`, `:host-context()`, `:state()`.

### Pseudo-elements
`::before`, `::after`, `::first-line`, `::first-letter`, `::marker`, `::selection`,
`::placeholder`, `::backdrop`, `::file-selector-button`, `::part()`, `::slotted()`,
`::cue`, `::cue-region`, `::target-text`, `::spelling-error`, `::grammar-error`,
`::details-content`, `::view-transition`, `::view-transition-group()`,
`::view-transition-image-pair()`, `::view-transition-old()`, `::view-transition-new()`.

## 3. Functions (used as values)

### Math
`calc()`, `min()`, `max()`, `clamp()`, `calc-size()`, `round()`, `mod()`, `rem()`,
`abs()`, `sign()`, `pow()`, `sqrt()`, `hypot()`, `log()`, `exp()`,
`sin()`, `cos()`, `tan()`, `asin()`, `acos()`, `atan()`, `atan2()`.

### Variables & environment
`var(--x, fallback)`, `env(safe-area-inset-top)`, `attr(data-x type, fallback)`.

### Colors
`rgb()`, `rgba()`, `hsl()`, `hsla()`, `hwb()`, `lab()`, `lch()`, `oklab()`, `oklch()`,
`color()`, `color-mix()`, `light-dark()`, `device-cmyk()`, `contrast-color()`.

### Gradients & images
`linear-gradient()`, `radial-gradient()`, `conic-gradient()`,
`repeating-linear-gradient()`, `repeating-radial-gradient()`, `repeating-conic-gradient()`,
`image()`, `image-set()`, `cross-fade()`, `element()`, `paint()`, `url()`, `src()`,
`format()`, `local()`.

### Filters & transforms
`blur()`, `brightness()`, `contrast()`, `drop-shadow()`, `grayscale()`, `hue-rotate()`,
`invert()`, `opacity()`, `saturate()`, `sepia()`,
`matrix()`, `matrix3d()`, `translate()`, `translateX()`, `translateY()`, `translateZ()`,
`translate3d()`, `rotate()`, `rotateX()`, `rotateY()`, `rotateZ()`, `rotate3d()`,
`scale()`, `scaleX()`, `scaleY()`, `scaleZ()`, `scale3d()`, `skew()`, `skewX()`,
`skewY()`, `perspective()`.

### Shapes & clipping
`inset()`, `circle()`, `ellipse()`, `polygon()`, `path()`, `rect()`, `xywh()`,
`ray()`, `shape()`.

### Timing (animations/transitions)
`cubic-bezier()`, `steps()`, `linear()`.

### Grid & sizing
`repeat()`, `minmax()`, `fit-content()`, `anchor()`, `anchor-size()`.

### Counters
`counter()`, `counters()`, `symbols()`.

### Other
`toggle()`, `sibling-index()`, `sibling-count()`, `progress()`, `media()`, `supports()`,
`scroll()`, `view()`, `type()`.

## 4. Properties by Category

### Layout & Box Model
`display`, `position`, `top`, `right`, `bottom`, `left`, `inset`, `inset-block`,
`inset-inline`, `z-index`, `float`, `clear`, `width`, `height`, `min-width`,
`min-height`, `max-width`, `max-height`, `inline-size`, `block-size`, `margin`,
`margin-block`, `margin-inline`, `padding`, `padding-block`, `padding-inline`,
`box-sizing`, `overflow`, `overflow-x`, `overflow-y`, `overflow-clip-margin`,
`overscroll-behavior`, `object-fit`, `object-position`, `aspect-ratio`, `contain`,
`contain-intrinsic-size`, `content-visibility`, `visibility`, `isolation`.

### Flexbox
`flex`, `flex-direction`, `flex-wrap`, `flex-flow`, `flex-grow`, `flex-shrink`,
`flex-basis`, `justify-content`, `align-items`, `align-content`, `align-self`,
`order`, `gap`, `row-gap`, `column-gap`, `place-content`, `place-items`, `place-self`.

### Grid
`grid`, `grid-template`, `grid-template-rows`, `grid-template-columns`,
`grid-template-areas`, `grid-auto-rows`, `grid-auto-columns`, `grid-auto-flow`,
`grid-row`, `grid-column`, `grid-area`, `grid-row-start/end`, `grid-column-start/end`,
`justify-items`, `justify-self`, `justify-content`.

### Typography
`font`, `font-family`, `font-size`, `font-weight`, `font-style`, `font-stretch`,
`font-variant`, `font-variant-ligatures`, `font-variant-caps`, `font-variant-numeric`,
`font-feature-settings`, `font-variation-settings`, `font-size-adjust`,
`font-optical-sizing`, `line-height`, `letter-spacing`, `word-spacing`, `text-align`,
`text-align-last`, `text-indent`, `text-transform`, `text-decoration`,
`text-decoration-line/color/style/thickness`, `text-underline-offset`,
`text-underline-position`, `text-shadow`, `text-overflow`, `text-wrap`, `text-balance`,
`text-box-trim`, `white-space`, `word-break`, `overflow-wrap`, `hyphens`, `tab-size`,
`vertical-align`, `color`, `caret-color`, `quotes`, `direction`, `unicode-bidi`,
`writing-mode`, `text-orientation`, `list-style`, `list-style-type/position/image`,
`line-break`, `word-spacing`, `text-emphasis`.

### Backgrounds & Borders
`background`, `background-color`, `background-image`, `background-position`,
`background-size`, `background-repeat`, `background-attachment`, `background-origin`,
`background-clip`, `background-blend-mode`, `border`, `border-width/style/color`,
`border-radius`, `border-image`, `border-collapse`, `border-spacing`, `box-shadow`,
`outline`, `outline-offset`, `outline-style/width/color`, `accent-color`.

### Effects, Filters & Blending
`opacity`, `filter`, `backdrop-filter`, `mix-blend-mode`, `background-blend-mode`,
`clip-path`, `clip-rule`, `mask`, `mask-image`, `mask-mode`, `mask-position`,
`mask-size`, `mask-repeat`, `mask-clip`, `mask-origin`, `mask-composite`,
`shape-outside`, `shape-margin`, `shape-image-threshold`.

### Transforms & Animation
`transform`, `transform-origin`, `transform-box`, `transform-style`, `perspective`,
`perspective-origin`, `backface-visibility`, `translate`, `rotate`, `scale`,
`transition`, `transition-property/duration/timing-function/delay/behavior`,
`animation`, `animation-name/duration/timing-function/delay/iteration-count/
direction/fill-mode/play-state`, `will-change`, `offset-path`, `offset-distance`,
`offset-rotate`, `offset-anchor`, `view-transition-name`.

### Scrolling & Snapping
`scroll-behavior`, `scroll-snap-type`, `scroll-snap-align`, `scroll-snap-stop`,
`scroll-padding`, `scroll-margin`, `scrollbar-width`, `scrollbar-color`,
`scrollbar-gutter`, `scroll-timeline`, `view-timeline`, `animation-timeline`,
`scroll-marker-group`.

### Columns
`columns`, `column-count`, `column-width`, `column-gap`, `column-rule`,
`column-rule-width/style/color`, `column-span`, `column-fill`.

### Tables
`table-layout`, `caption-side`, `empty-cells`, `border-collapse`, `border-spacing`,
`vertical-align`.

### UI & Interaction
`cursor`, `pointer-events`, `user-select`, `resize`, `appearance`, `touch-action`,
`color-scheme`, `forced-color-adjust`, `zoom`, `anchor-name`, `position-anchor`,
`position-area`, `position-try`, `position-visibility`.

### Paged Media / Print
`size`, `page`, `break-before`, `break-after`, `break-inside`, `orphans`, `widows`,
`page-break-before/after/inside` (legacy).

### Counters & Generated Content
`content`, `counter-reset`, `counter-increment`, `counter-set`, `quotes`.

### Reset & Custom
`all`, `--custom-property`.

## 5. Units

| Type | Units |
|---|---|
| Absolute length | `px`, `cm`, `mm`, `in`, `pt`, `pc`, `Q` |
| Font-relative | `em`, `rem`, `ex`, `ch`, `cap`, `ic`, `lh`, `rlh` |
| Viewport | `vw`, `vh`, `vmin`, `vmax`, `svw/svh`, `lvw/lvh`, `dvw/dvh`, `dvmin/dvmax` |
| Container | `cqw`, `cqh`, `cqi`, `cqb`, `cqmin`, `cqmax` |
| Grid | `fr` |
| Angle | `deg`, `rad`, `grad`, `turn` |
| Time | `s`, `ms` |
| Resolution | `dpi`, `dpcm`, `dppx`, `x` |
| Frequency | `Hz`, `kHz` |
| Flex | `fr` |

## 6. Global Keywords & Values

`inherit`, `initial`, `unset`, `revert`, `revert-layer`, `all`,
`currentColor`, `transparent`, `none`, `auto`, `normal`, `min-content`,
`max-content`, `fit-content`, `stretch`, `contain-floats`, math constants
`e`, `pi`, `infinity`, `-infinity`, `NaN`.

## 7. Modern CSS You Should Know

- **Nesting** — write child rules inside a parent, using `&`.
- **`:has()`** — parent selection ("a card that contains an image").
- **Container queries** — `container-type: inline-size` + `@container (min-width: 400px)`.
- **Cascade layers** — `@layer reset, base, components, utilities;`
- **Custom properties** — `--brand: #0af;` + `var(--brand)`.
- **`color-mix()` / `oklch()`** — perceptually uniform colour work.
- **Logical properties** — `margin-inline`, `padding-block` for RTL/i18n.
- **Subgrid** — `grid-template-columns: subgrid`.
- **View transitions** — smooth cross-page/DOM animations.
- **Scroll-driven animations** — `animation-timeline: scroll()` / `view()`.
- **Anchor positioning** — tooltips/menus positioned relative to triggers.
- **`@property`** — type-safe, animatable custom properties.

## 8. Cascade & Specificity Cheat Sheet

1. `!important` (author)
2. Inline `style=""`
3. IDs `#id`
4. Classes `.class`, attributes `[attr]`, pseudo-classes `:hover`
5. Elements `div`, pseudo-elements `::before`
6. Universal `*` (zero)

Then: later rules win if specificity ties; `@layer` order overrides specificity between layers.
