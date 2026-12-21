# Chapter 5 — CSS syntax, selectors, cascade and visual properties

Guide pages 15–17. Three parts: **summary → quiz → extra exercises**. Answers are hidden — try before you open them.

---

## PART 1 — Summary

### 1.1 Anatomy of a rule
```css
p { color: red; font-size: 18px; }
```
`p` = selector. Inside braces = declarations. Each declaration = `property: value;` A semicolon separates declarations. CSS comments are `/* ... */` (not `<!-- -->`). An invalid declaration is ignored; it usually doesn't kill the rest of the sheet.

**Four ways to add CSS**
| Way | Where |
|---|---|
| Inline | `style="..."` attribute on one element |
| Internal | `<style>` inside `<head>` |
| External | `<link rel="stylesheet" href="style.css">` |
| Imported | `@import url("extra.css");` at the top of a CSS file or `<style>` — never raw in `<head>` |

`type="text/css"` is unnecessary in HTML. A `.css` file contains CSS only — no `<style>` tags.

### 1.2 Selectors
| Selector | Matches |
|---|---|
| `p` | all `<p>` elements |
| `*` | every element |
| `.intro` | any element with `class="intro"` |
| `p.intro` | only paragraphs with that class |
| `#title` | the one element with `id="title"` |
| `section p` | paragraphs **anywhere inside** a section (descendant) |
| `section > p` | only **direct child** paragraphs (child) |
| `input[type="text"]` | attribute value match |
| `[required]` | attribute presence |
| `h1, h2, h3` | all three — grouping, not nesting |

A **space**, a **comma** and **`>`** mean completely different things.

Worked example:
```html
<section>
  <p class="intro">A</p>
  <div><p>B</p></div>
</section>
<p>C</p>
```
| Rule | Matches |
|---|---|
| `section p` | A and B |
| `section > p` | A only |
| `.intro` | A |
| `p` | A, B, C |
| `section, p` | the section + A, B, C |

### 1.3 Cascade and specificity
The source's shortcut "inline > internal > external" is **incomplete**. Within ordinary author styles in the same layer:

1. Compare **specificity**: ID > class / attribute / pseudo-class > type / pseudo-element. `*` and combinators add nothing.
2. If specificity ties, **later declaration wins**.
3. An ordinary **inline style** beats ordinary stylesheet declarations.
4. An author **`!important`** declaration beats an ordinary inline declaration.

`!important` is a declaration annotation, not an at-rule. Don't use it to patch every conflict.

**Inheritance**: `color` and `font-family` pass to descendants; borders, margins and padding do not. A rule that directly targets an element beats an inherited value — even if the inherited value came from a parent with an ID selector. Keywords: `inherit`, `initial`.

```css
p       { color: black; }  /* 0 IDs, 0 classes, 1 type  */
.note   { color: blue;  }  /* 0 IDs, 1 class, 0 types  */
#special{ color: red;   }  /* 1 ID,  0 classes, 0 types */
```
For `<p id="special" class="note">Hello</p>` → **red**.

### 1.4 Units and colours
- `px` = CSS pixel, **not** necessarily one physical screen pixel.
- Absolute: `1in = 96px`, `1pt = 1/72in`, `1pc = 12pt`; `cm`, `mm` are physical-style.
- `rem` = relative to the **root** font size.
- `em` = parent font size for `font-size`; own computed font size in many other properties.
- `%` depends on the property and its reference size.
- `vw`, `vh` = 1% of viewport width/height; `vmin` smaller dimension, `vmax` larger.
- `ch` ≈ width of the font's `0`; `ex` ≈ x-height.
- Unitless `0` is allowed; nonzero lengths need units. Write `20px`, never `20 px`.
- `line-height: 1.6` (unitless) scales nicely with font size.

Colours: named (`navy`), hex (`#ff0000`, `#f00`), `rgb(255,0,0)`, `hsl(0,100%,50%)`.
Alpha: `rgba(255,0,0,0.5)`. `opacity:0.5` fades the **whole element and its contents**; a translucent background affects only the painted background.

### 1.5 Backgrounds
`background-color`, `background-image: url(...)`, `background-repeat` (`repeat`, `repeat-x`, `repeat-y`, `no-repeat`), `background-position`, `background-attachment` (`scroll`/`fixed`), `background-size`.

- `cover` → fill the area, possible cropping.
- `contain` → keep the whole image visible, possible spare space.

```css
.banner {
  background: #eef url("banner.jpg") no-repeat center / cover;
  min-height: 180px;
}
```
The slash separates **position** from **size** in the shorthand. A missing background image gives no visible alternative — put meaningful content in the HTML.

### 1.6 Fonts and text
`font-family` = list of fallbacks; quote names containing spaces; finish with a generic family (`sans-serif`, `serif`). `font-style`, `font-weight`, `font-size`, `font-variant: small-caps`, `font-stretch`.

The `font` shorthand **requires size and family**, and may include style, variant, weight and line-height:
```css
body { font: 16px/1.6 Arial, sans-serif; }
h1   { font: italic small-caps bold 28px Georgia, serif; }
```

Text: `color`, `direction`, `letter-spacing`, `word-spacing`, `text-indent`, `text-align`, `text-decoration`, `text-transform`, `white-space`.
- `text-transform` changes displayed case, not the source string.
- `text-align:center` centers **inline content inside** the container, not the container itself.
- `white-space: pre` preserves spaces/breaks; `pre-wrap` also wraps; `normal` collapses.
- `text-shadow: 1px 2px 3px #999` = horizontal, vertical, optional blur, colour. `text-shadow:20px` alone is **invalid**.

### 1.7 Links and debugging
Pseudo-classes: `:link`, `:visited`, `:hover`, `:active`. At equal specificity, declare them in that **LVHA** order so hover/active behave as expected. Add `:focus-visible` for keyboard users.

If CSS seems ignored, check: stylesheet path, `rel="stylesheet"`, spelling, braces, the element's actual class/id, and a more specific rule. Inspect **computed styles** in DevTools. `.main-title` vs `#main-title` is a real trap.

---

## PART 2 — Quiz (answers at the bottom)

1. For the HTML in §1.2, list exactly which elements match: `section p`, `section > p`, `.intro`, `p`, `section, p`.
2. Why is "internal CSS always beats external CSS" wrong? Give a concrete counter-example.
3. Give the specificity (IDs, classes, types) of: `p`, `.note`, `#special`, `section p`, `p.intro`, `[required]`, `p::first-line`, `*`.
4. With the three rules from §1.3 and `<p id="special" class="note">Hello</p>`, what colour is the text? Then: (a) add inline `style="color:green"`; (b) add `.note { color: purple !important; }`.
5. Why is `font-size: 20` invalid but `line-height: 1.6` valid?
6. Explain `rem` vs `em` for `font-size` with a concrete example.
7. What is the visual difference between `opacity: 0.5` on a container and `background-color: rgba(255,0,0,0.5)` on it?
8. `background-size: cover` vs `contain` — when would you choose each?
9. Why declare link states in `:link :visited :hover :active` order?
10. What is wrong with `text-shadow: 20px`?

<details>
<summary>Quiz answers — open after trying</summary>

1. `section p` → A, B. `section > p` → A. `.intro` → A. `p` → A, B, C. `section, p` → the section + A, B, C.
2. Specificity and source order decide, not location. Example: external `#special { color: red; }` beats internal `p { color: blue; }` because 1 ID > 1 type. If specificity ties, the later declaration wins — which could be the external sheet if it is loaded last.
3. `p` = (0,0,1). `.note` = (0,1,0). `#special` = (1,0,0). `section p` = (0,0,2). `p.intro` = (0,1,1). `[required]` = (0,1,0). `p::first-line` = (0,0,2). `*` = (0,0,0). Combinators (space, `>`, `,`) add nothing.
4. Red (ID wins). (a) Inline green beats all ordinary stylesheet rules. (b) Author `!important` purple beats the ordinary inline style.
5. Nonzero CSS lengths require units; `20` has none. `line-height` is one of the properties that accepts a unitless multiplier, which is preferred because it scales with font size.
6. Root `font-size:16px`; `.child { font-size:2rem; }` → 32px (twice the root). `.child { font-size:2em; }` → twice the **parent's** font size, e.g. parent 20px → 40px.
7. `opacity` makes the whole element **and its text/children** translucent. `rgba()` only makes the painted background translucent; text stays fully opaque.
8. `cover` fills the whole box, cropping parts of the image — good for hero banners. `contain` shows the entire image with empty space if needed — good when the full image must be visible.
9. At equal specificity, later declarations win. Following LVHA lets `:hover` override `:link`/`:visited` and `:active` override `:hover`. (`:focus-visible` is added for keyboard focus.)
10. `text-shadow` needs at least a horizontal **and** a vertical offset, e.g. `1px 2px`. One length alone is invalid.

</details>

---

## PART 3 — Extra exercises (solutions at the bottom)

**E1 — Selector precision.** Create:
```html
<section class="card">
  <p class="note">A</p>
  <div><p class="note">B</p></div>
</section>
<p class="note">C</p>
```
Write CSS so that **only A** is red, **only B** is blue, and **only C** is green. Use three different selectors. Do not add IDs.

**E2 — Background shorthand.** Make a `.banner` div 200px tall with a background colour `#eef`, an image `banner.jpg`, no repeat, centered, `cover`. Then change `cover` to `contain` and describe what you see. Write the shorthand on one line.

**E3 — Units.** With root `font-size:16px` and a parent `.box` at `font-size:20px`, give a child `padding: 2em` and `font-size: 1.2rem`. Compute the child's font size and padding in pixels. Then change the root to 20px and recompute both.

**E4 — Link states + keyboard.** Create a nav with one link. Style `:link` navy, `:visited` purple, `:hover` red, `:active` orange, `:focus-visible` a 2px green outline. Put them in the correct order and verify with mouse and Tab key.

**E5 — Debug challenge.** This rule does nothing. Explain every possible reason and fix it:
```html
<div id="main-title" class="main-title">Hello</div>
```
```css
.main-title { color red; }
div.main-title { colour: blue; }
```

<details>
<summary>Exercise solutions</summary>

**E1**
```css
section.card > p.note { color: red; }   /* A: direct child of section */
section.card div p    { color: blue; }  /* B: p inside a div inside the card */
body > p.note         { color: green; } /* C: direct child of body */
```
Other correct combinations exist; the point is that a space, `>` and a tag qualifier change the match set.

**E2**
```css
.banner {
  background: #eef url("banner.jpg") no-repeat center / cover;
  height: 200px;
}
```
With `contain`, the whole image is visible and the `#eef` colour shows in the leftover area; with `cover` the image fills the box and edges may be cropped.

**E3**
- Root 16px, parent 20px: child `font-size: 1.2rem` = 19.2px; `padding: 2em` = 2 × child's own font size = 38.4px.
- Root 20px, parent still 20px: child `font-size` = 24px; `padding` = 48px. (`rem` follows the root; `em` follows the element's own computed font size for padding.)

**E4**
```css
a:link         { color: navy; }
a:visited      { color: purple; }
a:hover        { color: red; }
a:active       { color: orange; }
a:focus-visible{ outline: 2px solid green; }
```

**E5**
Three separate problems:
1. `color red;` — missing colon → invalid declaration, ignored.
2. `colour: blue;` — British spelling is not a CSS property → invalid, ignored.
3. `#main-title` and `.main-title` both exist; using `.main-title` (a class) where an ID was intended is a specificity trap if another rule targets the ID. Fixed:
```css
.main-title { color: red; }
div.main-title { color: blue; }  /* (0,1,1) beats (0,1,0) → blue */
#main-title { color: green; }    /* (1,0,0) → green if added */
```

</details>

---

## Done? Next

Answer the quiz in chat (or just questions 1–5), and I'll grade it before giving you Chapter 6 — box model, spacing and positioning.
