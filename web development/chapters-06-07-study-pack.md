# Chapters 6–7 Study Pack — deeper explanations

Chapter 6: CSS box model, spacing and positioning (guide pp. 18–20).
Chapter 7: CSS states, layout and animations (guide pp. 21–22).

Read the explanations, then do the exercises, then the quiz. Answers are hidden.

---

# CHAPTER 6 — BOX MODEL, SPACING, POSITIONING

## 6.1 Lists, borders and outlines

**Lists**
- `list-style-type`: `disc`, `circle`, `square`, `decimal`, `lower-alpha`, `upper-roman`, etc.
- `list-style-position`: `inside` or `outside`. **`none` belongs to `list-style-type`**, not to position.
- `list-style-image` takes a URL; `list-style` is the shorthand.
- `marker-offset` from the source slides is not a usable modern technique. Change `padding`/`margin`, or style `::marker`.

```css
ul { list-style: square inside; }
li::marker { color: crimson; }
```

**Borders**
A border needs **width, style AND colour**. Setting only `border-width` gives no visible line because the default style is `none`.
```css
.box { border: 2px solid navy; }   /* width | style | colour */
```
Styles: `solid`, `dotted`, `dashed`, `double`, `groove`, `ridge`, `inset`, `outset`, `none`, `hidden`.
Per side: `border-top-width`, `border-left-color`, etc. `border-radius` rounds corners.

**Outlines**
An outline is painted **outside the border** but takes **no layout space** — it can overlap neighbours. Properties: `outline-width`, `outline-style`, `outline-color`, `outline`.
Never remove focus outlines without providing a replacement (`:focus-visible` is the usual fix).

---

## 6.2 The box model — the most important diagram in CSS

From inside to outside:

```
┌─────────────────────────────────────┐
│ MARGIN (transparent, outside)       │
│  ┌───────────────────────────────┐  │
│  │ BORDER                        │  │
│  │  ┌─────────────────────────┐  │  │
│  │  │ PADDING                 │  │  │
│  │  │  ┌───────────────────┐  │  │  │
│  │  │  │ CONTENT (text)    │  │  │  │
│  │  │  └───────────────────┘  │  │  │
│  │  └─────────────────────────┘  │  │
│  └───────────────────────────────┘  │
└─────────────────────────────────────┘
```

- **Padding** separates content from the border. The element's background paints into the padding area.
- **Margin** separates this border from neighbouring boxes. It is transparent and outside the background.

### Worked calculation

```css
.card {
  width: 200px;
  padding: 10px;          /* left 10 + right 10 = 20 */
  border: 2px solid #333; /* left 2 + right 2 = 4 */
  margin: 15px;           /* left 15 + right 15 = 30 */
}
```

**Default `box-sizing: content-box`:**
- `width:200px` means **content only**.
- Border-box width = 200 + 20 + 4 = **224px**.
- Total horizontal space consumed = 224 + 30 = **254px**.

**With `box-sizing: border-box`:**
- `width:200px` now **includes padding and border**.
- Content width = 200 − 20 − 4 = **176px**.
- Total consumed = 200 + 30 = **230px**.

That's why `* { box-sizing: border-box; }` is so common — the number you write is the number you see.

### Shorthand order: top, right, bottom, left

```css
margin: 10px;              /* all four */
margin: 10px 20px;         /* top/bottom 10, left/right 20 */
margin: 10px 20px 30px;    /* top 10, left/right 20, bottom 30 */
margin: 10px 20px 30px 40px; /* top, right, bottom, left */
```
Clockwise from the top. Padding can **never** be negative; margins **can** be negative.
For a block narrower than its container, `margin: 0 auto` centres it horizontally.
Vertical margins in normal block flow can **collapse** (the larger wins instead of adding) — don't assume every pair sums.

---

## 6.3 Dimensions, overflow, hiding

- `width`/`height` set size; `min-*`/`max-*` impose limits.
- `line-height` controls each **line box**, not the element's total height.
- A fixed `height` can clip long text — prefer `min-height` or natural height.

`overflow`:
| Value | Effect |
|---|---|
| `visible` | extra content spills outside (default) |
| `hidden` | clipped |
| `scroll` | scrolling mechanism always provided |
| `auto` | scrolling only when needed |

`overflow-x` and `overflow-y` control each direction separately.

Three ways to "hide" — very different:
| CSS | Layout box? | Interactive? |
|---|---|---|
| `visibility: hidden` | **kept** | no |
| `display: none` | **removed** | no |
| `opacity: 0` | kept | **yes** — still clickable unless handled |

`visibility: collapse` has special table behaviour; use `hidden`/`none` for ordinary content.

---

## 6.4 Positioning — what `top/left` actually refer to

`top`, `right`, `bottom`, `left` **do nothing on `position:static`** (the default).

| Value | In normal flow? | Reference | Notes |
|---|---|---|---|
| `static` | yes | — | default; offsets ignored |
| `relative` | yes, space kept | its own normal position | `left:20px` moves **right**; `top:-10px` moves **up** |
| `absolute` | **removed** | nearest ancestor with `position` ≠ static | else the initial containing block |
| `fixed` | removed | the viewport | stays while scrolling |
| `sticky` | kept until threshold | scroll container | e.g. `top:0` sticks when scrolled past |

```html
<div class="panel"><span class="badge">New</span></div>
```
```css
.panel { position: relative; width: 300px; height: 150px; }
.badge { position: absolute; top: 10px; right: 10px; }
```
The badge sits 10px from the panel's top-right corner. **Without `position:relative` on the panel**, the badge would be positioned against the page instead.
Transformed ancestors (and some other properties) can change these containing-block rules.

---

## 6.5 Layers and `z-index`

`z-index` orders **positioned** boxes (and flex/grid items in some cases) inside a **stacking context**. Higher = in front.
But a child with `z-index:9999` **cannot escape** an ancestor's lower stacking context — the ancestor limits the whole subtree.
Position + z-index, transforms, and opacity can all create stacking contexts. Learn the simple comparison first, then the exceptions.

---

# CHAPTER 7 — STATES, LAYOUT, ANIMATIONS

## 7.1 Pseudo-classes vs pseudo-elements

**Pseudo-class = a state or position of an element.** One colon.
- `button:hover` — the button itself is hovered.
- `button :hover` — a **descendant** of the button is hovered (the space changes everything).
- `:focus`, `:checked`, `:disabled`, `:enabled`, `:not(.intro)`.
- `:first-child` / `:last-child` check position among **element siblings**. If an `<h2>` comes before a `<p>`, then `p:first-child` does **not** match.
- `:nth-child(2)` = 2nd element child; `:nth-child(even)` = 2,4,6; `odd` = 1,3,5. These are **1-based**, unlike JavaScript arrays.

**Pseudo-element = a part of an element.** Two colons.
- `::first-letter`, `::first-line`, `::selection`, `::marker`, `::placeholder`.
- `::before` / `::after` generate content and **need a `content` property**, even `content:""`.

```css
.note::before { content: "Tip: "; font-weight: bold; }
li::marker { color: crimson; }
input:focus { outline: 2px solid #06c; }
tbody tr:nth-child(even) { background: #eef; }
```
Never put essential information only in generated CSS content — it won't appear in the document text for assistive tech or copy/paste.

---

## 7.2 At-rules and image effects

- `@import` includes another CSS file.
- `@charset "UTF-8";` must be the **very first** thing in an external stylesheet.
- `@font-face` declares `font-family` and `src: url("MyFont.woff2")`.
- `@media` applies rules conditionally.
- `@keyframes` defines animation steps.
- **`!important` is a declaration annotation, not an at-rule.**

`filter` effects can be chained in order: `filter: grayscale(100%) blur(2px);`
| Function | Meaning |
|---|---|
| `brightness(0%)` | black; `100%` = unchanged |
| `contrast(0%)` | uniform grey |
| `grayscale(0→100%)` | none → full grey |
| `invert(0→100%)` | none → full inversion |
| `hue-rotate(90deg)` | rotates hue; can exceed 360° and wraps around |
| `blur(2px)` | nonnegative length |

---

## 7.3 Float and display

- `float:left/right` lets inline content wrap around a box (classic: an image inside an article).
- `clear:both` stops following content from sitting beside floats.
- `display: flow-root` on the parent contains its floats.
- For multi-column interfaces, prefer **flex or grid**.

`display` values:
| Value | Behaviour |
|---|---|
| `block` | new line, auto width fills container |
| `inline` | stays on the line; **ignores width/height** |
| `inline-block` | inline, but accepts block-like sizing |
| `none` | no box generated at all |
| `flex` / `grid` | controls direct children; container itself is block-level |
| `inline-flex` / `inline-grid` | same, but container is inline-level |
| `table` | imitates table layout |
| `list-item` | behaves like a list item |

---

## 7.4 Flexbox and grid

**Flexbox = one axis at a time** (a row or a column).
- Main axis: row by default; `flex-direction: column` changes it.
- `justify-content` distributes along the **main** axis.
- `align-items` aligns on the **cross** axis.
- `gap` adds spacing; `flex-wrap: wrap` allows more lines.
- `flex: 1` on a child means "share the remaining space".

```css
.cards { display: flex; gap: 16px; flex-wrap: wrap;
         justify-content: center; align-items: stretch; }
.cards > section { flex: 1; min-width: 180px; }
```

**Grid = rows and columns together.**
```css
.layout { display: grid; grid-template-columns: 160px 1fr 180px; gap: 12px; }
@media (max-width: 650px) { .layout { grid-template-columns: 1fr; } }
```
- `repeat(2, 1fr)` = two equal fractional tracks.
- `grid-template-rows: 200px 100px` = two fixed-height rows.
- Named areas: define with `grid-template-areas`, place children with `grid-area`.
- `minmax(0, 1fr)` lets a track shrink instead of overflowing because of long content.
- Flex for a row/column of controls; grid for a whole page or a gallery.

---

## 7.5 CSS animation

`@keyframes` describes values at percentages of time.
```css
.box {
  width: 80px; height: 80px; background: blue;
  animation: move 4s linear 1s 3 alternate forwards;
}
@keyframes move {
  0%   { transform: translate(0, 0);     background: blue; }
  50%  { transform: translate(200px, 0); background: red; }
  100% { transform: translate(200px, 200px); background: green; }
}
```

| Part | Meaning |
|---|---|
| `move` | animation name |
| `4s` | **duration** of one iteration |
| `linear` | timing function (speed progression) |
| `1s` | **delay** before starting |
| `3` | iteration count |
| `alternate` | direction: forward, back, forward |
| `forwards` | fill mode: keep the final appearance after finishing |

In the shorthand, the **first time is duration, the second is delay**.
`backwards` applies the starting values during the delay; `both` = forwards + backwards.
`animation-play-state: paused` pauses it.
The example path has **two segments** (right, then down) — it is not one single diagonal.

**Transition vs animation:** a transition interpolates when a property **changes** (often on hover); an animation follows a defined multi-step keyframe sequence by itself.

---

# EXERCISES (answers hidden below)

**E1.** With `content-box`, `width:200px; padding:10px; border:2px solid; margin:15px`, compute (a) border-box width, (b) total horizontal space. Then recompute with `box-sizing:border-box`.

**E2.** Write CSS for `margin: 10px 20px 30px 40px` and explain which side gets which. Then write a 2-value version and say which sides it sets.

**E3.** `visibility:hidden`, `display:none`, `opacity:0` — for each, say whether the box stays in layout and whether it can still be clicked.

**E4.** You have `<div class="panel"><span class="badge">New</span></div>`. Make the badge sit 10px from the panel's top-right corner. Explain why the panel needs `position:relative`.

**E5.** In a list, an `<h2>` comes before the first `<p>`. Does `p:first-child` match? What about `p:nth-child(2)`? Explain the 1-based counting.

**E6.** What is wrong with `border-width:2px` if you want a visible line? Write a correct declaration. Why does `::before { color:red; }` show nothing?

**E7.** Write CSS for a flex row of three cards with 16px gaps, wrapping, centred on the main axis, each card sharing space with a minimum width of 180px. Then write a 3-column grid with `160px 1fr 180px` that stacks on screens under 650px.

**E8.** For `animation: move 4s linear 1s 3 alternate forwards;`, state the duration, delay, number of iterations, direction and what happens after it ends. Is the movement one diagonal or two segments?

<details>
<summary>Exercise answers</summary>

**E1** content-box: border-box = 200+20+4 = 224px; total = 224+30 = 254px. border-box: width 200 includes padding+border → content 176px; total = 200+30 = 230px.

**E2** top 10, right 20, bottom 30, left 40 (clockwise from top). `margin: 10px 20px` = top/bottom 10, left/right 20.

**E3** `visibility:hidden` → box kept, not interactive. `display:none` → box removed, not interactive. `opacity:0` → box kept and still interactive unless separately disabled.

**E4** `.panel{position:relative} .badge{position:absolute;top:10px;right:10px}`. Without a positioned ancestor, `absolute` positions against the initial containing block (the page), not the panel.

**E5** `p:first-child` does **not** match — the `h2` is the first element child. `p:nth-child(2)` **does** match because the p is the second element child. CSS positional pseudo-classes count from 1, unlike JS array indexes (0-based).

**E6** Default `border-style` is `none`, so width alone draws nothing. Use `border: 2px solid navy;`. `::before` needs `content`, e.g. `content:""` or `content:"Tip: "`, otherwise nothing is generated.

**E7**
```css
.cards { display:flex; gap:16px; flex-wrap:wrap;
         justify-content:center; align-items:stretch; }
.cards > section { flex:1; min-width:180px; }

.layout { display:grid; grid-template-columns:160px 1fr 180px; gap:12px; }
@media (max-width:650px) { .layout { grid-template-columns:1fr; } }
```

**E8** duration 4s, delay 1s, 3 iterations, alternate (forward → back → forward), `forwards` keeps the final green/offset state. Two segments: right along the top, then down — not a single diagonal.

</details>

---

# QUIZ (answers hidden)

1. What are the four layers of a box, from inside out? Where does the background paint?
2. Why is `* { box-sizing:border-box; }` popular? Give the content width when `width:200px; padding:10px; border:2px` with border-box.
3. Which shorthand is clockwise from the top? What does `margin:10px 20px 30px` set?
4. `overflow:scroll` vs `overflow:auto`?
5. What do `top`/`left` do on `position:static`? What is the reference for `absolute`?
6. Why can't a child with `z-index:9999` appear above an element outside its ancestor's stacking context?
7. What's the difference between `button:hover` and `button :hover`?
8. Why doesn't `p:first-child` match when an `h2` precedes the `p`? Are `:nth-child()` indexes 0- or 1-based?
9. In flexbox, which property controls the main axis and which the cross axis? What does `flex:1` do?
10. For `animation: move 4s linear 1s 3 alternate forwards`, identify duration, delay, iterations and fill mode. Transition vs animation?

<details>
<summary>Quiz answers</summary>

1. Content, padding, border, margin. The background paints into the content and padding areas (and under the border depending on `background-clip`), never into the margin.
2. The declared width includes padding and border, so it matches the space you see. Content = 200 − 20 − 4 = 176px.
3. `margin: top right bottom left`. `10px 20px 30px` = top 10, left/right 20, bottom 30.
4. `scroll` always shows a scrolling mechanism; `auto` only when content overflows.
5. Nothing. `absolute` uses the nearest ancestor with `position` other than static; otherwise the initial containing block.
6. The ancestor forms a stacking context with a lower order; the child's z-index is only compared inside that context.
7. `button:hover` = the button itself; `button :hover` = a hovered descendant (the space is a descendant combinator).
8. `:first-child` checks whether the element is the parent's first **element** child; the h2 is first. `:nth-child()` is 1-based.
9. `justify-content` = main axis; `align-items` = cross axis. `flex:1` lets the item share the remaining space.
10. Duration 4s, delay 1s, 3 iterations, `forwards` keeps the final state. A transition interpolates a property change (often on hover); an animation runs a keyframe sequence on its own.

</details>
