# CSS — The Complete Study Companion

**Selectors · Cascade · Box Model · Layout · Animation · Practical CSS**

Everything we covered in Chapters 5–7, the modern CSS toolbox, and the real-world CV build — explained, with syntax, worked examples, exam traps, and a full command index.

Prepared for **Mohammed Rammal**  
CCNE — Lebanese University, Faculty of Technology, Saida  
Web Development · based on the course material of Dr. Zeinab Farhat

December 2026

---

## About this companion

This is the consolidated CSS revision book for everything we studied. It joins three things that were previously scattered:

1. **The course chapters** — Chapter 5 (syntax, selectors, cascade, visual properties), Chapter 6 (box model, spacing, positioning), Chapter 7 (states, layout, animation).
2. **The reference sheets** — the full at-rule, selector, function, property, and unit maps.
3. **The practical work** — the CV page, the responsive layout, and the A4 print version, explained line by line.

CSS is not a programming language in the JavaScript sense. It has no loops, no variables in the old sense, and no “commands” that execute one after another. What people call **CSS commands** are really five kinds of thing:

| Kind | Example | What it does |
|---|---|---|
| **At-rule** | `@media (max-width: 640px) { … }` | Applies a block of rules conditionally or declares something. |
| **Selector** | `.card > h2` | Chooses which elements the rules affect. |
| **Property** | `display`, `margin`, `color` | Names the visual characteristic being set. |
| **Value / function** | `flex`, `1rem`, `clamp(1rem, 2vw, 2rem)` | Supplies the setting; functions calculate it. |
| **Unit** | `px`, `%`, `rem`, `fr`, `s` | Gives a value its meaning and scale. |

Everything in this book fits one of those five buckets. When you revise, always ask: *is this a rule, a selector, a property, a value, or a unit?*

### How to use it

- **First pass:** read Part I and Part II in order. They are the exam core.
- **Second pass:** type every example into `web-practice/index.html`, predict the result, then open the browser and change one value.
- **Before the exam:** read Chapter 19 (the exam room), then cover the answers and take the quiz.
- **While coding:** use the appendices as a lookup table.

> **Study rule —** reading CSS creates the illusion of understanding. Typing it, breaking it, and fixing it creates the understanding. Every chapter ends with something to try.

### Legend

| Mark | Meaning |
|---|---|
| **Syntax** | The exact shape of the rule or declaration. |
| **Use** | When you would reach for it in real code. |
| **Exam trap** | A distinction the course tests and students commonly get wrong. |
| **Try it** | A small exercise to do in the browser. |

---

## Contents

1. The place of CSS
2. Cascade, specificity and inheritance
3. Selectors
4. Values, units and colours
5. At-rules
6. The box model
7. Backgrounds, borders, shadows and effects
8. Positioning, stacking and float
9. Flexbox
10. Grid
11. Responsive design
12. Typography
13. Transforms, transitions and animations
14. Forms, tables, lists and UI
15. The modern CSS toolbox
16. Print CSS and A4 documents
17. Case study: the CV page
18. Debugging and common mistakes
19. The exam room
- Appendix A — Property catalogue by category
- Appendix B — Function catalogue
- Appendix C — Unit catalogue
- Appendix D — At-rule and selector index
- Appendix E — Glossary
- Appendix F — Study map and next practice

---

# Part I — Foundations

# 1. The place of CSS

## 1.1 The three layers of a web page

A web page is built from three languages, each with a separate job:

| Layer | Language | Job | Example |
|---|---|---|---|
| Structure and content | **HTML** | Says *what* is on the page and what it means. | `<h1>Mohammed Rammal</h1>` |
| Presentation | **CSS** | Says *how* it looks and where it goes. | `h1 { color: navy; font-size: 2rem; }` |
| Behaviour | **JavaScript** | Calculates, reacts to events, changes the page. | `button.addEventListener("click", …)` |

This separation matters. HTML should still make sense with CSS switched off; CSS should be replaceable without rewriting the content; JavaScript should enhance the page, not be required to read it.

**CSS does not add content.** It cannot create a paragraph of real information that assistive technology or copy-paste can see (with the narrow exception of generated content, which should never carry essential meaning). It styles boxes that HTML created.

## 1.2 What CSS actually controls

CSS controls five big families of presentation:

1. **Typography** — font, size, weight, spacing, alignment, decoration.
2. **Colour and paint** — text colour, backgrounds, gradients, borders, shadows, filters.
3. **Box geometry** — width, height, padding, borders, margins, overflow.
4. **Layout** — normal flow, flexbox, grid, positioning, floats, multi-column.
5. **Motion and state** — hover, focus, transitions, keyframe animations.

## 1.3 What the browser does with your CSS

The simplified pipeline is worth knowing because it explains “why is my CSS ignored?”:

1. The browser parses HTML and builds the **DOM** (a tree of elements).
2. It fetches and parses CSS into the **CSSOM** (a tree of rules).
3. It matches selectors and computes a **computed style** for every element.
4. It builds a **render tree** of the boxes that will actually be painted.
5. It performs **layout** (calculates positions and sizes).
6. It **paints** pixels and **composites** layers.

Two consequences:

- A rule only applies if its selector **matches an element in the DOM**. A typo in a class name means no match, not an error message.
- `display: none` removes the element from the render tree entirely, so it has no box and no layout space.

CSS in `<head>` is render-blocking: the browser avoids painting an unstyled flash, so it waits for the stylesheet. That is one reason external CSS should be small and cached.

## 1.4 Anatomy of a rule

```css
/* selector */
p {
  color: #1f2937;      /* declaration: property + value */
  font-size: 18px;     /* another declaration */
}
```

- **Selector** — `p`: which elements.
- **Declaration block** — everything inside `{ }`.
- **Declaration** — `property: value;`.
- **Property** — `color`.
- **Value** — `#1f2937`.
- **Semicolon** — separates declarations. The last one is technically optional, but always write it.
- **Comment** — `/* … */`. CSS does not use `<!-- -->` or `//`.

Whitespace is mostly insignificant. `p{color:red}` and `p { color: red; }` are equivalent. But whitespace **inside selectors** is highly significant: `section p` and `section>p` are different selectors.

### Invalid declarations

CSS is forgiving by design. If one declaration is invalid, the browser **ignores that declaration** and continues with the rest of the block:

```css
.card {
  colour: blue;      /* invalid property — ignored */
  color red;         /* missing colon — ignored */
  color: #2563eb;    /* valid — applied */
}
```

This is why a page can be “90% styled” and still look broken. There is no crash; there is silence. Use DevTools and a CSS validator.

> **Exam trap —** “CSS stops working after an error” is false. Invalid declarations are dropped individually. The usual cause of a completely unstyled page is a broken link to the stylesheet, a missing `rel="stylesheet"`, or a syntax error that swallowed a brace.

## 1.5 Shorthand versus longhand

Many properties have a shorthand that sets several longhands at once:

```css
/* longhand */
margin-top: 10px;
margin-right: 20px;
margin-bottom: 10px;
margin-left: 20px;

/* shorthand, same result */
margin: 10px 20px;
```

Shorthands are convenient but can **reset** values you did not mention. `background: red;` clears any previously set background image, position, and size. `font: 16px Arial;` resets style, variant, weight, and line-height to their initial values unless you include them.

> **Exam trap —** a shorthand always sets *all* of its longhands, including the ones you omit (they become their initial values). This is the classic reason a later `background-color` seems to “delete” an earlier background image.

## 1.6 The four ways to attach CSS

| Method | Syntax | Scope | Notes |
|---|---|---|---|
| **Inline** | `<p style="color:red">` | One element | Highest ordinary precedence; hard to reuse; avoid for real projects. |
| **Internal** | `<style> p { color:red } </style>` | One document | Good for a single page, demos, and print styles. |
| **External** | `<link rel="stylesheet" href="style.css">` | Many pages | The professional default: cacheable, reusable, maintainable. |
| **Imported** | `@import url("extra.css");` | The importing sheet | Must come before ordinary rules; slower than `<link>`; useful for splitting a large system. |

```html
<!-- external: inside <head> -->
<link rel="stylesheet" href="css/style.css">
```

```css
/* imported: first lines of style.css */
@import url("reset.css");
@import url("components.css");
```

A `.css` file contains **CSS only**. Do not put `<style>` tags or HTML inside it.

> **Exam trap —** “Inline beats internal, internal beats external” is **wrong**. Specificity and source order decide. A single ID selector in an external file beats a thousand type selectors in an internal `<style>` block. See Chapter 2.

## 1.7 CSS files, order, and organisation

The order in which stylesheets load matters when specificity ties. A common professional order is:

1. **Reset / normalise** — remove browser inconsistencies.
2. **Tokens** — custom properties for colour, spacing, type.
3. **Base** — element defaults (`body`, headings, links).
4. **Layout** — page shells, containers, grids.
5. **Components** — buttons, cards, forms, navigation.
6. **Utilities** — small single-purpose classes.
7. **Media queries / overrides** — responsive and print adjustments.

With cascade layers (Chapter 2), this order can be declared explicitly with `@layer`, so you no longer depend on file order alone.

## 1.8 A first complete stylesheet

```css
/* 1. tokens */
:root {
  --ink: #0f172a;
  --muted: #5b6b7f;
  --accent: #2563eb;
  --paper: #ffffff;
  --line: #e2e8f0;
  --radius: 12px;
}

/* 2. reset */
*,
*::before,
*::after { box-sizing: border-box; }

body {
  margin: 0;
  font-family: Georgia, "Times New Roman", serif;
  line-height: 1.6;
  color: var(--ink);
  background: #f1f5f9;
}

/* 3. layout */
.container {
  width: min(100% - 2rem, 70rem);
  margin-inline: auto;
}

/* 4. component */
.card {
  background: var(--paper);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  padding: 1.5rem;
  box-shadow: 0 12px 30px rgb(15 23 42 / 0.08);
}

/* 5. state */
.card:hover {
  transform: translateY(-2px);
  transition: transform 180ms ease;
}
```

Read that sheet again after Chapter 9 and it will look obvious. For now, notice the shape: tokens first, reset second, layout third, components fourth, states last.

> **Try it —** create `web-practice/index.html` and `web-practice/style.css`. Put one `<h1>` and one `<p class="card">` in the HTML. Link the stylesheet. Change `--accent` and watch every use of it update.

---

# 2. Cascade, specificity and inheritance

This is the most exam-tested chapter in CSS, and the one that decides why your rule “does not work”.

## 2.1 The cascade

The **cascade** is the algorithm that decides which declaration wins when several rules set the same property on the same element. It considers, in order:

1. **Origin and importance** — browser styles, user styles, author styles, and `!important` variants.
2. **Cascade layers** — declared order of `@layer` blocks.
3. **Specificity** — how targeted the selector is.
4. **Source order** — later wins when everything above ties.

For ordinary author CSS, the practical order is:

```
!important  >  inline style  >  ID  >  class / attribute / pseudo-class
            >  type / pseudo-element  >  universal
```

Then, at equal specificity, **the later declaration wins**.

## 2.2 Specificity

Specificity is written as a triple:

```
(IDs, classes/attributes/pseudo-classes, types/pseudo-elements)
```

| Selector | IDs | Classes / attrs / pseudo-classes | Types / pseudo-elements | Tuple |
|---|---:|---:|---:|---|
| `*` | 0 | 0 | 0 | `(0,0,0)` |
| `p` | 0 | 0 | 1 | `(0,0,1)` |
| `p.intro` | 0 | 1 | 1 | `(0,1,1)` |
| `.note` | 0 | 1 | 0 | `(0,1,0)` |
| `[required]` | 0 | 1 | 0 | `(0,1,0)` |
| `:hover` | 0 | 1 | 0 | `(0,1,0)` |
| `p::first-line` | 0 | 0 | 2 | `(0,0,2)` |
| `#special` | 1 | 0 | 0 | `(1,0,0)` |
| `section p` | 0 | 0 | 2 | `(0,0,2)` |
| `section > p.note` | 0 | 1 | 2 | `(0,1,2)` |
| `#nav .link:hover` | 1 | 2 | 0 | `(1,2,0)` |

Combinators (` `, `>`, `+`, `~`, `||`) and the universal selector add **nothing**. A comma creates two separate selectors; it does not add specificity.

The “points” analogy — ID = 100, class = 10, type = 1 — is useful for quick comparison, but it is not a true base-10 system. One hundred classes do **not** beat one ID. Compare the triple left to right.

### Worked example

```css
p        { color: black; }  /* (0,0,1) */
.note    { color: blue;  }  /* (0,1,0) */
#special { color: red;   }  /* (1,0,0) */
```

```html
<p id="special" class="note">Hello</p>
```

The text is **red**. The ID wins.

Now add an inline style:

```html
<p id="special" class="note" style="color: green">Hello</p>
```

It becomes **green**: an ordinary inline declaration beats ordinary stylesheet declarations, regardless of selector specificity.

Now add:

```css
.note { color: purple !important; }
```

It becomes **purple**: an author `!important` declaration beats an ordinary inline declaration. (An inline `!important` would beat it again — importance is compared before specificity.)

> **Exam trap —** `!important` is **not** an at-rule and not a selector. It is an annotation written after the value, before the semicolon: `color: red !important;`. It should be rare. Using it to win every fight creates a codebase where the next fix requires an even more important `!important`.

## 2.3 Source order

When two selectors have the same specificity and both are ordinary author declarations, the one that appears **later** wins:

```css
.alert { color: orange; }
.alert { color: crimson; }   /* wins */
```

This is why the order of stylesheets matters. It is also why link states have a conventional order (LVHA — see Chapter 3): all four states have the same specificity, so the last matching rule wins.

## 2.4 Inheritance

Some properties are **inherited** by descendants; most are not.

| Commonly inherited | Commonly not inherited |
|---|---|
| `color` | `background` |
| `font-family`, `font-size`, `font-style`, `font-weight` | `border`, `outline` |
| `line-height` | `margin`, `padding` |
| `letter-spacing`, `word-spacing` | `width`, `height` |
| `text-align`, `text-transform` | `display`, `position` |
| `list-style` (on list items) | `overflow`, `z-index` |
| `visibility` | `opacity` (it affects the subtree visually, but is not inherited as a value) |

A direct rule always beats an inherited value, even if the parent’s rule had an ID selector. Inheritance only supplies a value when the element has no declaration of its own.

```css
body { color: navy; }        /* inherited by paragraphs */
p    { color: black; }       /* direct rule wins */
```

### The four keywords

| Keyword | Meaning |
|---|---|
| `inherit` | Take the parent’s computed value. |
| `initial` | Use the property’s initial (specification) value. |
| `unset` | Inherit if the property is inherited; otherwise initial. |
| `revert` | Roll back to the value from the previous origin/layer. |
| `revert-layer` | Roll back to the value from the previous cascade layer. |
| `all` | Reset every property at once (use with care). |

```css
button { all: unset; }         /* remove browser button styling */
.reset { color: inherit; }     /* explicitly inherit */
```

## 2.5 Cascade layers

`@layer` lets you declare groups of rules whose order is fixed independently of source order and, between layers, independently of specificity.

```css
@layer reset, base, components, utilities;

@layer base {
  a { color: navy; }
}

@layer components {
  .button { color: white; }
}

@layer utilities {
  .text-red { color: red; }
}
```

Later layers win over earlier layers. A rule in `utilities` beats a more specific rule in `components`, because layer order is compared before specificity. Unlayered styles are treated as the last layer and beat all layered ordinary styles.

> **Exam trap —** layers do not make specificity irrelevant *within* a layer. They change the order *between* layers. Inside one layer, the normal ID > class > type comparison still applies.

## 2.6 Debugging a style conflict

When a style “doesn’t work”, check in this order:

1. **Did the stylesheet load?** Network tab: 200 or 404. Look at the `<link>` path and `rel`.
2. **Does the selector match?** Inspect the element; check its actual classes and IDs, not the ones you meant to write.
3. **Is the declaration valid?** Look for a missing colon, a British spelling (`colour`), a missing unit, or a typo.
4. **Is another rule winning?** DevTools → Styles panel shows overridden declarations with a strikethrough. Read the specificity.
5. **Is the value inherited or initial?** Check the Computed tab.
6. **Is the element the box you think it is?** `display`, `position`, and parent overflow can change everything.

> **Exam trap —** `.main-title` and `#main-title` are not interchangeable. The first is a class selector; the second is an ID selector. A page can have both on the same element, and the ID rule wins.

## 2.7 Chapter 2 checkpoint

Given:

```css
p        { color: black; }
.note    { color: blue; }
#special { color: red; }
```

and `<p id="special" class="note">Hi</p>`, answer in order:

1. What colour with no other styles? — **red**.
2. Add `style="color:green"` — **green**.
3. Add `.note { color: purple !important; }` — **purple**.
4. Remove the inline style and add `p { color: orange !important; }` — **orange** (both are important; the more specific `#special` would win if it were also important, but here only `p` is important, so importance beats specificity).

If you can explain every step, you understand the cascade.

> **Try it —** build a page with three paragraphs, one with an ID, one with a class, one plain. Write conflicting rules and predict the colour before opening the browser. Then inspect the computed colour.

---

# 3. Selectors

A selector is a pattern that matches elements. Everything else in CSS is applied through selectors, so precision here pays off everywhere.

## 3.1 Simple selectors

| Selector | Name | Matches |
|---|---|---|
| `*` | Universal | Every element. |
| `p` | Type / tag | Every `<p>`. |
| `.card` | Class | Every element with `class="card"`. |
| `#nav` | ID | The element with `id="nav"` (IDs should be unique). |
| `[disabled]` | Attribute presence | Elements with the attribute, whatever its value. |
| `[type="email"]` | Attribute value | Exact value match. |

```css
* { box-sizing: border-box; }
h1, h2, h3 { font-family: "Segoe UI", sans-serif; }
.card { padding: 1.5rem; }
#site-header { position: sticky; top: 0; }
```

## 3.2 Attribute selectors

| Operator | Meaning | Example matches |
|---|---|---|
| `[attr]` | Attribute exists | `[required]` |
| `[attr="x"]` | Exact value | `[type="text"]` |
| `[attr~="x"]` | One word in a space-separated list | `[class~="card"]` |
| `[attr\|="x"]` | Exact value or starts with `x-` | `[lang\|="en"]` matches `en`, `en-US` |
| `[attr^="x"]` | Starts with | `[href^="https://"]` |
| `[attr$="x"]` | Ends with | `[href$=".pdf"]` |
| `[attr*="x"]` | Contains | `[href*="github"]` |
| `[attr="x" i]` | Case-insensitive match | `[type="EMAIL" i]` |
| `[attr="x" s]` | Case-sensitive match | `[data-id="AbC" s]` |

```css
a[href^="https://"]::after { content: " ↗"; }
a[href$=".pdf"] { font-weight: bold; }
input[type="email" i] { border-color: #2563eb; }
```

## 3.3 Combinators

| Combinator | Name | Example | Meaning |
|---|---|---|---|
| `A B` | Descendant | `section p` | Every `<p>` anywhere inside a `<section>`. |
| `A > B` | Child | `section > p` | Only direct children. |
| `A + B` | Adjacent sibling | `h2 + p` | The first `<p>` immediately after an `<h2>`. |
| `A ~ B` | General sibling | `h2 ~ p` | Every `<p>` after an `<h2>` sharing the same parent. |
| `A \|\| B` | Column | `col \|\| td` | Cells in a column (table layout). Rare. |
| `&` | Nesting | `&:hover` | The parent selector inside a nested rule. |
| `,` | Grouping | `h1, h2` | Two separate selectors, same declarations. |

A **space**, a **comma**, and a **`>`** mean three completely different things:

```css
section p   { }   /* descendant: all p inside section */
section > p { }   /* child: only direct p children */
section, p  { }   /* two selectors: all sections and all p */
```

### Worked match set

```html
<section class="card">
  <p class="note">A</p>
  <div><p class="note">B</p></div>
</section>
<p class="note">C</p>
```

| Selector | Matches |
|---|---|
| `section p` | A and B |
| `section > p` | A only |
| `section .note` | A and B |
| `.note` | A, B, C |
| `p` | A, B, C |
| `body > p` | C only |
| `section, p` | the section plus A, B, C |
| `section.card > p.note` | A only |

> **Exam trap —** a descendant selector is not a child selector. `section p` matches a paragraph inside a `div` inside the section. `section > p` does not.

## 3.4 Pseudo-classes

A pseudo-class selects an element in a **state** or **position**. One colon.

### Structural

| Pseudo-class | Matches |
|---|---|
| `:root` | The document root (`<html>`); the usual home for custom properties. |
| `:empty` | Elements with no children and no text. |
| `:first-child` | First **element** child of its parent. |
| `:last-child` | Last element child. |
| `:only-child` | The only element child. |
| `:first-of-type` | First sibling of its element type. |
| `:last-of-type` | Last sibling of its type. |
| `:only-of-type` | The only sibling of its type. |
| `:nth-child(n)` | The nth element child (1-based). |
| `:nth-last-child(n)` | Counted from the end. |
| `:nth-of-type(n)` | The nth sibling of its type. |
| `:nth-last-of-type(n)` | Counted from the end, by type. |

```css
tbody tr:nth-child(even) { background: #f1f5f9; }
li:first-child { font-weight: bold; }
p:only-of-type { margin-bottom: 0; }
```

`nth-child` accepts numbers, `odd`, `even`, and formulas:

- `2n` = every second element (2, 4, 6).
- `2n+1` = odd (1, 3, 5).
- `3n` = every third.
- `-n+3` = the first three.

> **Exam trap —** `:first-child` checks position among **all element siblings**, not among elements of the same type. If an `<h2>` comes before a `<p>`, then `p:first-child` does **not** match. Use `p:first-of-type` for “first paragraph”.

### Logical

| Pseudo-class | Meaning |
|---|---|
| `:is(sel1, sel2)` | Matches any selector in the list; takes the highest specificity in the list. |
| `:where(sel1, sel2)` | Same matching, but **zero specificity**. |
| `:not(sel)` | Elements that do not match. |
| `:has(sel)` | Elements that contain a matching descendant (parent selection). |

```css
:is(h1, h2, h3) + p { margin-top: 0; }
:where(ul, ol) { padding-left: 1.25rem; }
.card:not(.featured) { opacity: 0.9; }
.card:has(img) { grid-template-columns: 200px 1fr; }
```

`:has()` is the modern “parent selector”: `.card:has(img)` styles a card **because** it contains an image. It is supported in current browsers but check compatibility if you must support old ones.

### State and interaction

| Pseudo-class | When it matches |
|---|---|
| `:hover` | Pointer is over the element. |
| `:active` | Element is being activated (mouse down). |
| `:focus` | Element has focus (keyboard, click, script). |
| `:focus-visible` | Focus should be visibly indicated (keyboard). |
| `:focus-within` | The element or a descendant has focus. |
| `:visited` | A link the user has visited. |
| `:link` | An unvisited link. |
| `:target` | The element whose ID matches the URL fragment. |
| `:checked` | Checked checkbox/radio, or selected option. |
| `:indeterminate` | Checkbox/radio in an indeterminate state. |
| `:disabled`, `:enabled` | Form control disabled/enabled. |
| `:required`, `:optional` | Form control with/without `required`. |
| `:valid`, `:invalid` | Value passes/fails validation. |
| `:in-range`, `:out-of-range` | Numeric value inside/outside `min`/`max`. |
| `:placeholder-shown` | Placeholder is currently visible. |
| `:read-only`, `:read-write` | Whether the element is editable. |
| `:user-invalid`, `:user-valid` | Validation after user interaction. |
| `:autofill` | Browser autofilled the field. |
| `:modal`, `:popover-open` | Open modal/popover. |
| `:fullscreen` | Element is fullscreen. |

### Link order — LVHA

All four link pseudo-classes have the same specificity, so order decides:

```css
a:link          { color: navy; }
a:visited       { color: purple; }
a:hover         { color: crimson; }
a:active        { color: orange; }
a:focus-visible { outline: 2px solid #2563eb; outline-offset: 2px; }
```

If `:hover` comes before `:link`, the link colour wins and hover appears broken. The traditional mnemonic is **LVHA** (LoVe HAte). Add `:focus-visible` for keyboard users.

> **Exam trap —** `:visited` is heavily restricted for privacy: you can change colour, background, border and a few other properties, but not size, layout, or content. Do not build a layout that depends on it.

### Language and direction

| Pseudo-class | Meaning |
|---|---|
| `:lang(en)` | Element language matches (including `en-US`). |
| `:dir(rtl)` | Element direction is right-to-left. |

## 3.5 Pseudo-elements

A pseudo-element styles a **part** of an element. Two colons (the single-colon legacy forms exist for `:before`, `:after`, `:first-line`, `:first-letter`; prefer two).

| Pseudo-element | Styles |
|---|---|
| `::before`, `::after` | Generated content before/after the element’s content. Requires `content`. |
| `::first-line` | First formatted line. |
| `::first-letter` | First letter (drop caps). |
| `::marker` | List item marker. |
| `::selection` | Text selected by the user. |
| `::placeholder` | Placeholder text. |
| `::backdrop` | Backdrop behind a modal/fullscreen element. |
| `::file-selector-button` | The button of `<input type="file">`. |
| `::part()`, `::slotted()` | Shadow DOM parts/slots. |
| `::target-text` | Text highlighted by a text fragment. |
| `::view-transition-*` | View-transition layers. |

```css
.note::before {
  content: "Tip: ";
  font-weight: bold;
  color: #2563eb;
}

li::marker { color: crimson; }

input::placeholder { color: #94a3b8; }

p::first-letter {
  font-size: 3rem;
  float: left;
  line-height: 0.9;
  padding-right: 0.1em;
}
```

> **Exam trap —** `::before` and `::after` need a `content` property, even `content: ""`. Without it, nothing is generated. Generated text is not reliable for essential information: it may not be read by assistive technology in the way real text is, and it is not in the DOM for copy-paste in the expected way.

## 3.6 Nesting

Modern CSS allows a rule inside another rule:

```css
.card {
  padding: 1.5rem;

  & h2 { margin-top: 0; }

  &:hover {
    transform: translateY(-2px);
  }

  .badge {
    position: absolute;
    top: 0.75rem;
    right: 0.75rem;
  }
}
```

The `&` refers to the parent selector. Without `&`, a nested type selector still behaves like a descendant. Nesting improves readability but does not change specificity rules in a magical way; the nested selector’s specificity is still calculated from the full selector.

## 3.7 Selector recipes

**Style every link that leaves the site:**

```css
a[href^="http"]:not([href*="mysite.com"])::after {
  content: " ↗";
}
```

**Style a form field only when its value is invalid and the user has typed:**

```css
input:user-invalid {
  border-color: #dc2626;
  background: #fef2f2;
}
```

**Style a card only if it contains a badge:**

```css
.card:has(.badge) { border-color: #f59e0b; }
```

**Style the first paragraph after any heading:**

```css
:is(h1, h2, h3, h4) + p { margin-top: 0.5rem; }
```

**Give a zebra table without extra classes:**

```css
tbody tr:nth-child(even) { background: #f8fafc; }
```

## 3.8 Chapter 3 checkpoint

For the HTML in §3.3, write CSS that makes **only A red**, **only B blue**, and **only C green**, without IDs. One possible answer:

```css
section.card > p.note   { color: red; }
section.card div p      { color: blue; }
body > p.note           { color: green; }
```

Then explain why `section p { color: red; }` would colour both A and B. If you can, the selector chapter is done.

> **Try it —** add a `:has()` rule to the CV: `.cv section:has(.badge) { … }`. Then remove the badge and watch the rule stop matching.

---

# 4. Values, units and colours

A property is only half a declaration. The value gives it scale, colour, or behaviour.

## 4.1 Length units

### Absolute

| Unit | Meaning |
|---|---|
| `px` | CSS pixel — a logical unit, not necessarily one physical pixel. |
| `in` | Inch; `1in = 96px`. |
| `cm` | Centimetre; `1cm = 96/2.54px ≈ 37.8px`. |
| `mm` | Millimetre. |
| `pt` | Point; `1pt = 1/72in = 1.333px`. |
| `pc` | Pica; `1pc = 12pt = 16px`. |
| `Q` | Quarter-millimetre. |

### Font-relative

| Unit | Relative to |
|---|---|
| `em` | The element’s own computed font size for most properties; the **parent’s** font size when used in `font-size`. |
| `rem` | The **root** (`<html>`) font size. |
| `ex` | The font’s x-height (approximately). |
| `ch` | The width of the font’s `0` glyph. |
| `cap` | Cap height. |
| `ic` | Width of the “水” glyph (CJK). |
| `lh` | Line height. |
| `rlh` | Root line height. |

### Viewport and container

| Unit | Meaning |
|---|---|
| `vw` | 1% of viewport width. |
| `vh` | 1% of viewport height. |
| `vmin` | 1% of the smaller viewport dimension. |
| `vmax` | 1% of the larger dimension. |
| `svw`, `svh` | Small viewport (with browser UI visible). |
| `lvw`, `lvh` | Large viewport (browser UI retracted). |
| `dvw`, `dvh` | Dynamic viewport (tracks UI changes). |
| `cqw`, `cqh`, `cqi`, `cqb` | Container query units. |

### Other

| Unit | Used for |
|---|---|
| `fr` | Grid/flex fraction of remaining space. |
| `deg`, `rad`, `grad`, `turn` | Angles. `1turn = 360deg`. |
| `s`, `ms` | Time. |
| `dpi`, `dpcm`, `dppx`, `x` | Resolution. |
| `%` | Relative to a property-specific reference. |

### `em` versus `rem` — the classic exam question

Assume `html { font-size: 16px; }` and a parent `.box { font-size: 20px; }`.

```css
.child {
  font-size: 1.2rem;  /* 1.2 × root 16px = 19.2px */
  padding: 2em;       /* 2 × the child's own font size = 38.4px */
}
```

Now change the root to `20px`:

- `font-size: 1.2rem` = `1.2 × 20 = 24px`.
- `padding: 2em` = `2 × 24 = 48px`.

So `rem` follows the root; `em` follows the element’s own computed font size for padding. In `font-size` itself, `em` follows the **parent**:

```css
.parent { font-size: 20px; }
.child  { font-size: 1.5em; }  /* 30px */
```

> **Exam trap —** `em` is not always “relative to the parent”. It is relative to the parent only when setting `font-size`. For `padding`, `margin`, `width`, etc. it uses the element’s own font size. `rem` is always the root.

## 4.2 Unit rules

- `0` may be written without a unit: `margin: 0;`.
- Every other length needs a unit: `font-size: 20` is invalid; `font-size: 20px` is valid.
- No space between number and unit: `20px`, not `20 px`.
- `line-height` accepts a **unitless number** (`1.6`), which is preferred because it scales with font size. `line-height: 1.6` on a 16px element gives 25.6px; on a 24px element it gives 38.4px.
- Percentages depend on the property: `width: 50%` is half the containing block; `line-height: 150%` is 1.5 × font size; `margin: 10%` is 10% of the containing block’s **width**, even for top/bottom margins.

## 4.3 Colours

### Syntaxes

| Syntax | Example | Notes |
|---|---|---|
| Named | `navy`, `crimson`, `transparent` | About 150 names; convenient but limited. |
| Hex | `#2563eb`, `#f00`, `#2563ebcc` | `#rrggbb`; 8 digits add alpha. |
| RGB | `rgb(37 99 235)`, `rgb(37 99 235 / 50%)` | Modern space syntax; comma syntax also valid. |
| HSL | `hsl(217 91% 60%)` | Hue 0–360, saturation, lightness. |
| HWB | `hwb(217 15% 8%)` | Hue, whiteness, blackness. |
| LAB / LCH | `lab(45% 20 -60)`, `lch(45% 70 260)` | Device-independent. |
| OKLAB / OKLCH | `oklch(55% 0.18 260)` | Perceptually uniform; excellent for palettes. |
| `color()` | `color(display-p3 0.1 0.4 0.9)` | Wide-gamut colour spaces. |
| `color-mix()` | `color-mix(in oklab, navy 70%, white)` | Mix two colours. |
| `light-dark()` | `light-dark(#0f172a, #e2e8f0)` | Pick based on `color-scheme`. |
| `currentColor` | `border-color: currentColor` | Uses the element’s `color`. |

```css
:root {
  --accent: #2563eb;
  --accent-soft: color-mix(in oklab, var(--accent) 15%, white);
}

.button {
  background: var(--accent);
  color: white;
  border: 1px solid color-mix(in oklab, var(--accent) 70%, black);
}
```

### Alpha: `opacity` versus `rgba()`

```css
.card-faded { opacity: 0.5; }                 /* whole element, including text */
.card-glass { background: rgb(255 0 0 / 0.5); } /* only the background */
```

`opacity` creates a new stacking context and fades the entire subtree. A translucent background colour affects only the painted background; text and children stay fully opaque. If you want a frosted-glass panel, combine a translucent background with `backdrop-filter: blur(...)`.

> **Exam trap —** `opacity: 0.5` on a container also fades its text and images. `background-color: rgba(..., 0.5)` does not. They are not interchangeable.

## 4.4 Global keywords and special values

| Value | Meaning |
|---|---|
| `inherit` | Use the parent’s computed value. |
| `initial` | Use the property’s initial value. |
| `unset` | Inherit or initial, depending on the property. |
| `revert` | Roll back to the previous origin. |
| `revert-layer` | Roll back to the previous layer. |
| `currentColor` | The computed `color`. |
| `transparent` | Fully transparent black. |
| `none` | Usually “no value”, but meaning depends on the property. |
| `auto` | Let the browser calculate. |
| `min-content`, `max-content`, `fit-content` | Intrinsic sizing keywords. |
| `stretch` | Fill the available space in some layout contexts. |

## 4.5 Math functions

| Function | Use |
|---|---|
| `calc(100% - 2rem)` | Mix units and operations. |
| `min(100%, 70rem)` | The smaller of the values. |
| `max(1rem, 2vw)` | The larger. |
| `clamp(min, preferred, max)` | Bound a fluid value. |
| `round(up, 10.6px, 1px)` | Round to a step. |
| `mod(a, b)`, `rem(a, b)` | Remainder. |
| `abs(x)`, `sign(x)` | Absolute value / sign. |
| `pow()`, `sqrt()`, `hypot()`, `log()`, `exp()` | Powers and roots. |
| `sin()`, `cos()`, `tan()` | Trigonometry (angles). |

```css
.container {
  width: min(100% - 2rem, 70rem);
  margin-inline: auto;
}

h1 {
  font-size: clamp(1.75rem, 1.2rem + 2vw, 3rem);
}
```

> **Exam trap —** in `calc()`, operators `+` and `-` need spaces around them. `calc(100%-2rem)` is invalid; `calc(100% - 2rem)` is valid. `*` and `/` do not require spaces, but spacing them is clearer.

## 4.6 Chapter 4 checkpoint

1. Root 16px, parent 20px, child `font-size: 1.2rem; padding: 2em`. Compute both in pixels. — **19.2px and 38.4px**.
2. Change the root to 20px. Recompute. — **24px and 48px**.
3. Why is `font-size: 20` invalid but `line-height: 1.6` valid? — lengths need units; `line-height` accepts a unitless multiplier.
4. `opacity: 0.5` versus `rgb(0 0 0 / 0.5)` background? — the first fades everything; the second only the background.

> **Try it —** make a `clamp()` heading and resize the window slowly. Then replace `clamp()` with a fixed `px` value and compare.

---

# 5. At-rules

At-rules begin with `@` and control the stylesheet itself rather than one element. They are not selectors, and `!important` is not one of them.

## 5.1 `@charset`

```css
@charset "UTF-8";
```

Declares the stylesheet’s character encoding. It must be the **very first** thing in an external CSS file (no comments or whitespace before it). In modern practice, the server’s `Content-Type` header usually handles this, but the rule is still valid and tested.

## 5.2 `@import`

```css
@import url("reset.css");
@import url("print.css") print;
@import url("wide.css") (min-width: 900px);
```

Imports another stylesheet. It must appear before ordinary rules (after `@charset` and `@layer` statements). `@import` creates a serial request chain and is slower than multiple `<link>` tags. Use it for splitting a design system, not for critical CSS.

> **Exam trap —** `@import` belongs in CSS (or inside `<style>`), not as a raw line in `<head>`. In HTML, use `<link rel="stylesheet">`.

## 5.3 `@namespace`

```css
@namespace svg url("http://www.w3.org/2000/svg");
svg|circle { fill: navy; }
```

Binds an XML namespace for selectors. Rare outside SVG/XML documents; not needed for ordinary HTML.

## 5.4 `@media`

```css
@media (max-width: 640px) {
  .split { grid-template-columns: 1fr; }
}

@media print {
  .no-print { display: none; }
}

@media (prefers-color-scheme: dark) {
  :root { --paper: #0b1220; --ink: #e2e8f0; }
}
```

Applies rules conditionally. Common features:

| Feature | Example | Meaning |
|---|---|---|
| `width`, `min-width`, `max-width` | `(max-width: 640px)` | Viewport width. |
| `height` | `(min-height: 700px)` | Viewport height. |
| `orientation` | `(orientation: landscape)` | Portrait/landscape. |
| `prefers-color-scheme` | `(prefers-color-scheme: dark)` | User’s theme preference. |
| `prefers-reduced-motion` | `(prefers-reduced-motion: reduce)` | Reduce animation. |
| `prefers-contrast` | `(prefers-contrast: more)` | Higher contrast preference. |
| `hover` | `(hover: hover)` | Device supports hover. |
| `pointer` | `(pointer: coarse)` | Touch vs mouse precision. |
| `resolution` | `(min-resolution: 2dppx)` | High-DPI screens. |
| `print` / `screen` | `@media print` | Media type. |

Range syntax is also valid:

```css
@media (400px <= width <= 900px) { … }
```

Media queries are covered in depth in Chapter 11.

## 5.5 `@supports`

```css
@supports (display: grid) {
  .layout { display: grid; }
}

@supports not (backdrop-filter: blur(10px)) {
  .glass { background: rgb(255 255 255 / 0.9); }
}
```

Feature detection: applies rules only if the browser supports a property/value pair. Use it for progressive enhancement, not for hiding essential content.

## 5.6 `@font-face`

```css
@font-face {
  font-family: "Inter";
  src: url("fonts/Inter-Regular.woff2") format("woff2"),
       url("fonts/Inter-Regular.woff") format("woff");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}
```

Defines a custom font family. `font-display: swap` shows fallback text immediately and swaps when the font loads, avoiding invisible text. Include `font-weight`/`font-style` for each face of a family.

> **Exam trap —** `@font-face` does not download the font by itself. The font is fetched when an element actually uses the family. A wrong path fails silently in the sense that the browser falls back to the next font in the stack.

## 5.7 `@keyframes`

```css
@keyframes pulse {
  0%, 100% { transform: scale(1); opacity: 1; }
  50%      { transform: scale(1.05); opacity: 0.8; }
}

.badge { animation: pulse 2s ease-in-out infinite; }
```

Defines the steps of an animation. `from` = 0%, `to` = 100%. Multiple percentages can share a block. The animation is applied with the `animation` property (Chapter 13).

## 5.8 `@page`

```css
@page {
  size: A4;
  margin: 20mm;
}

@page :first {
  margin-top: 30mm;
}
```

Sets page size and margins for print. Page margin boxes such as `@top-center` are part of the paged-media specification but not supported in all browsers; browser print dialogs add their own headers/footers.

## 5.9 `@layer`

```css
@layer reset, base, components, utilities;

@layer components {
  .button { background: navy; color: white; }
}
```

Declares cascade layers. The statement form fixes the order without creating empty layers. See §2.5.

## 5.10 `@container`

```css
.card-wrap { container-type: inline-size; container-name: card; }

@container card (min-width: 400px) {
  .card { grid-template-columns: 180px 1fr; }
}
```

Styles children based on the size of a **container**, not the viewport. This is how a component becomes responsive in a sidebar and a wide main column without knowing the page width. See §11.6.

## 5.11 `@property`

```css
@property --angle {
  syntax: "<angle>";
  initial-value: 0deg;
  inherits: false;
}

.spinner {
  --angle: 0deg;
  transform: rotate(var(--angle));
  transition: --angle 1s;
}
```

Registers a custom property with a type, initial value, and inheritance. Typed custom properties can be animated and validated. Without `@property`, a custom property is an untyped token stream.

## 5.12 Other at-rules

| At-rule | Use |
|---|---|
| `@scope` | Limit rules to a DOM subtree without extra classes. |
| `@starting-style` | Define the “before” state for entry transitions. |
| `@counter-style` | Define custom list marker styles. |
| `@font-feature-values` | Define named OpenType feature sets. |
| `@view-transition` | Opt into cross-document view transitions. |
| `@color-profile` | Declare a colour profile. |
| `@position-try` | Define fallback positions for anchor positioning. |

```css
@scope (.card) to (.card__content) {
  img { border-radius: 8px; }
}
```

## 5.13 `!important` is not an at-rule

```css
color: red !important;   /* correct */
@important color: red;   /* nonsense */
```

It is a declaration annotation. It changes the cascade, not the stylesheet structure. Use it as a last resort, document why, and prefer layers or better selectors.

> **Try it —** add `@media (prefers-color-scheme: dark)` to the CV and define a dark set of custom properties. Then switch your OS theme and watch it change.

# Part II — The box and layout

# 6. The box model

Every element in normal flow generates one or more rectangular boxes. The box model is the single most important diagram in CSS, and the source of most “why is this 2px too wide?” bugs.

## 6.1 The four layers

From the inside out:

```
┌──────────────────────────────────────────┐
│ MARGIN — transparent, outside            │
│  ┌────────────────────────────────────┐  │
│  │ BORDER                             │  │
│  │  ┌──────────────────────────────┐  │  │
│  │  │ PADDING                      │  │  │
│  │  │  ┌────────────────────────┐  │  │  │
│  │  │  │ CONTENT (text, image)  │  │  │  │
│  │  │  └────────────────────────┘  │  │  │
│  │  └──────────────────────────────┘  │  │
│  └────────────────────────────────────┘  │
└──────────────────────────────────────────┘
```

- **Content** — the text, image, or child boxes.
- **Padding** — space inside the border; the element’s background paints into it.
- **Border** — the visible edge; also inside the background’s default painting area.
- **Margin** — space outside the border; always transparent, never painted by the element’s background.

The **background** paints through the content and padding, and under the border by default. `background-clip` can restrict it to the content box, padding box, or border box.

## 6.2 Sizing

```css
.card {
  width: 320px;
  height: auto;
  min-width: 240px;
  max-width: 100%;
  aspect-ratio: 16 / 9;
}
```

| Property | Meaning |
|---|---|
| `width`, `height` | Preferred size. `auto` lets the browser calculate. |
| `min-width`, `min-height` | Lower bounds; win over `width`/`height` if conflicting. |
| `max-width`, `max-height` | Upper bounds. |
| `inline-size`, `block-size` | Logical equivalents (writing-mode aware). |
| `aspect-ratio` | width / height ratio; the browser derives the missing dimension. |

`height: auto` is usually right for content. A fixed `height` can clip or overlap long text; prefer `min-height` when a minimum is needed.

> **Exam trap —** `width: 100%` plus `padding` plus `border` overflows the parent under `content-box`. Use `box-sizing: border-box` or `width: auto`.

## 6.3 Padding and margin

```css
padding: 10px;                  /* all four sides */
padding: 10px 20px;             /* top/bottom 10, left/right 20 */
padding: 10px 20px 30px;        /* top 10, left/right 20, bottom 30 */
padding: 10px 20px 30px 40px;   /* top, right, bottom, left */
```

The four-value order is **clockwise from the top**: top, right, bottom, left.

- Padding can **never** be negative.
- Margins **can** be negative, pulling the element or its neighbours.
- `margin: 0 auto` centres a block with a definite width inside its container.
- Logical versions: `padding-inline`, `padding-block`, `margin-inline`, `margin-block`.

### Margin collapse

Vertical margins between ordinary block boxes in normal flow can **collapse**: instead of adding, the larger margin wins.

```css
h2 { margin-bottom: 24px; }
p  { margin-top: 16px; }
/* the gap is 24px, not 40px */
```

Margin collapse does not happen for flex items, grid items, absolutely positioned boxes, floats, or elements that establish a new block formatting context (`overflow: hidden`, `display: flow-root`). It also does not happen horizontally.

> **Exam trap —** do not assume every pair of vertical margins sums. In normal block flow, adjacent vertical margins collapse to the largest. This is why a page can look “too tight” even though both elements have margins.

## 6.4 Borders

A visible border needs **three** things: width, style, and colour.

```css
.box {
  border: 2px solid #1f2937;  /* width | style | colour */
}
```

If you set only `border-width: 2px`, the default `border-style` is `none`, so no line is painted. This is one of the most common beginner bugs.

| Style | Look |
|---|---|
| `solid` | Continuous line. |
| `dotted` | Dots. |
| `dashed` | Dashes. |
| `double` | Two lines. |
| `groove`, `ridge` | 3D grooves/ridges. |
| `inset`, `outset` | 3D inset/outset. |
| `none`, `hidden` | No border (hidden also affects table border conflict resolution). |

Per-side properties: `border-top`, `border-right`, `border-bottom`, `border-left`; or longhands such as `border-top-width`.

`border-radius` rounds corners:

```css
.chip  { border-radius: 999px; }       /* pill */
.avatar{ border-radius: 50%; }         /* circle */
.card  { border-radius: 12px; }        /* rounded rectangle */
```

`border-radius: 12px 12px 0 0` rounds only the top corners.

## 6.5 Outlines

An outline is drawn **outside the border** and takes **no layout space**. It can overlap neighbouring elements, which is why it is used for focus rings.

```css
:focus-visible {
  outline: 2px solid #2563eb;
  outline-offset: 3px;
}
```

Never remove a focus outline without replacing it. Keyboard users rely on it.

| Property | Use |
|---|---|
| `outline` | Shorthand: width, style, colour. |
| `outline-offset` | Gap between border and outline. |
| `outline-style` | `solid`, `dashed`, `dotted`, `none`, etc. |

## 6.6 `box-sizing` — the most useful reset

```css
*, *::before, *::after {
  box-sizing: border-box;
}
```

With the default `content-box`, `width` sets the **content** width; padding and border are added on top. With `border-box`, `width` includes padding and border, so the number you write is the space the box occupies (excluding margin).

### Worked calculation

```css
.card {
  width: 200px;
  padding: 10px;
  border: 2px solid #333;
  margin: 15px;
}
```

**`content-box`:**

- Content width = 200px.
- Border-box width = 200 + 10 + 10 + 2 + 2 = **224px**.
- Total horizontal space = 224 + 15 + 15 = **254px**.

**`border-box`:**

- Declared width = 200px includes padding and border.
- Content width = 200 − 20 − 4 = **176px**.
- Total horizontal space = 200 + 30 = **230px**.

> **Exam trap —** `box-sizing: border-box` does not include the margin. The margin is always outside the declared width.

## 6.7 Overflow

```css
.panel {
  height: 200px;
  overflow: auto;
}
```

| Value | Effect |
|---|---|
| `visible` | Content spills out (default). |
| `hidden` | Content is clipped; no scrollbars. |
| `scroll` | Scrollbars are always present. |
| `auto` | Scrollbars appear only when needed. |
| `clip` | Clips without a scrolling container. |

`overflow-x` and `overflow-y` control each axis. Setting one axis to a non-visible value can force the other to `auto` in some combinations.

`overflow: hidden` on a parent also **contains floats** and prevents margin collapse, because it establishes a block formatting context. That side effect is often more important than the clipping.

## 6.8 `display` and hiding

| `display` value | Behaviour |
|---|---|
| `block` | Starts on a new line; width fills the container by default. |
| `inline` | Stays in the text line; **width and height are ignored**. |
| `inline-block` | Inline placement, but accepts width/height and vertical padding/margin. |
| `none` | No box at all; removed from layout and accessibility tree. |
| `flex` | Block-level flex container. |
| `inline-flex` | Inline-level flex container. |
| `grid` | Block-level grid container. |
| `inline-grid` | Inline-level grid container. |
| `flow-root` | Block container that contains floats. |
| `contents` | The element’s box disappears; children participate in the parent layout. |
| `table`, `table-row`, `table-cell` | Table-like layout. |
| `list-item` | Behaves like a list item. |

### Three ways to hide — very different

| CSS | Box in layout? | Visible? | Clickable? | Accessible? |
|---|---|---|---|---|
| `display: none` | No | No | No | No |
| `visibility: hidden` | Yes | No | No | No (usually) |
| `opacity: 0` | Yes | No | **Yes** | Yes (still focusable) |

If you use `opacity: 0` for a custom checkbox, you must also handle pointer events and focus. `display: none` is the clean way to remove something from layout, but it also removes it from the accessibility tree.

> **Exam trap —** `visibility: hidden` keeps the space; `display: none` does not. `opacity: 0` keeps both space and interactivity.

## 6.9 Chapter 6 checkpoint

With `content-box`, `width: 200px; padding: 10px; border: 2px solid; margin: 15px`:

1. Border-box width? — **224px**.
2. Total horizontal space? — **254px**.
3. With `box-sizing: border-box`, content width? — **176px**.
4. Total horizontal space? — **230px**.

If those four numbers are automatic, the box model is solid.

> **Try it —** create two boxes with the same `width: 200px`, one `content-box` and one `border-box`, both with 20px padding and a 4px border. Inspect their computed sizes.

---

# 7. Backgrounds, borders, shadows and effects

## 7.1 Background properties

| Property | Use |
|---|---|
| `background-color` | Solid colour behind the content. |
| `background-image` | One or more images/gradients. |
| `background-repeat` | `repeat`, `repeat-x`, `repeat-y`, `no-repeat`, `space`, `round`. |
| `background-position` | `center`, `top right`, `20% 40%`, lengths. |
| `background-size` | `auto`, `cover`, `contain`, or explicit width/height. |
| `background-attachment` | `scroll`, `fixed`, `local`. |
| `background-origin` | Where the image is positioned: `padding-box`, `border-box`, `content-box`. |
| `background-clip` | Where the image is painted/clipped. |
| `background-blend-mode` | How layers blend. |

```css
.hero {
  background-color: #0f172a;
  background-image: url("hero.jpg");
  background-repeat: no-repeat;
  background-position: center;
  background-size: cover;
  min-height: 320px;
}
```

## 7.2 The `background` shorthand

```css
.hero {
  background: #eef url("banner.jpg") no-repeat center / cover;
}
```

Order is flexible, but the **slash** separates position from size: `position / size`. If you omit a value, it resets to its initial value. That is why `background: red;` removes a previously set image.

```css
/* two layers: gradient on top of a photo */
.hero {
  background:
    linear-gradient(180deg, rgb(15 23 42 / 0.7), rgb(15 23 42 / 0.2)),
    url("hero.jpg") center / cover no-repeat;
}
```

The first layer is on top. This is the standard “dark overlay on a hero image” technique.

## 7.3 `cover` versus `contain`

| Value | Behaviour | Choose when |
|---|---|---|
| `cover` | Scales the image to fill the box, cropping overflow. | Hero banners, cards where the box must be full. |
| `contain` | Scales the image to fit entirely inside the box, leaving gaps. | Diagrams, logos, images that must not be cropped. |

With `cover`, use `background-position: center` to control which part survives the crop.

> **Exam trap —** `cover` can crop; `contain` never crops but can leave empty space. Neither changes the image’s aspect ratio.

## 7.4 Gradients

Gradients are images generated by CSS, not files.

```css
.linear {
  background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 100%);
}

.radial {
  background: radial-gradient(circle at 30% 30%, #fff, #2563eb 70%);
}

.conic {
  background: conic-gradient(from 90deg, red, yellow, lime, cyan, blue, magenta, red);
}
```

- **Linear** — colour stops along a line; angle or direction keyword.
- **Radial** — colour stops radiating from a centre; shape and size.
- **Conic** — colour stops around a circle; useful for pie charts and colour wheels.
- **Repeating** variants repeat the stop pattern.

```css
.stripes {
  background: repeating-linear-gradient(
    45deg,
    #f8fafc 0 10px,
    #e2e8f0 10px 20px
  );
}
```

## 7.5 Borders and `border-image`

`border-image` uses an image as the border, sliced into nine regions:

```css
.fancy {
  border: 12px solid transparent;
  border-image: url("frame.png") 30 round;
}
```

Rare in modern UI; gradients and shadows usually look better. `border-collapse` and `border-spacing` are covered with tables in Chapter 14.

## 7.6 `box-shadow`

```css
.card {
  box-shadow: 0 12px 30px rgb(15 23 42 / 0.12);
}
```

The order is:

```
offset-x  offset-y  blur-radius  spread-radius  color  [inset]
```

- Positive `offset-x` moves the shadow right; positive `offset-y` moves it down.
- `blur-radius` softens the edge; larger = softer.
- `spread-radius` grows (positive) or shrinks (negative) the shadow.
- `inset` puts the shadow inside the box.

```css
.button:active {
  box-shadow: inset 0 2px 4px rgb(0 0 0 / 0.2);
}
```

Multiple shadows are comma-separated. Unlike `text-shadow`, `box-shadow` allows a spread radius.

## 7.7 Opacity, filters and backdrop filters

```css
.dimmed { opacity: 0.6; }

.blur    { filter: blur(4px); }
.gray    { filter: grayscale(100%); }
.bright  { filter: brightness(1.2) contrast(1.1); }
.drop    { filter: drop-shadow(0 6px 10px rgb(0 0 0 / 0.25)); }

.glass {
  background: rgb(255 255 255 / 0.55);
  backdrop-filter: blur(12px) saturate(140%);
}
```

| Filter | Effect |
|---|---|
| `blur(radius)` | Gaussian blur; nonnegative length. |
| `brightness(x)` | `0%` black, `100%` unchanged, `>100%` brighter. |
| `contrast(x)` | `0%` uniform grey, `100%` unchanged. |
| `grayscale(x)` | `0%` none, `100%` full grey. |
| `invert(x)` | `0%` none, `100%` full inversion. |
| `hue-rotate(angle)` | Rotates hue; wraps beyond 360°. |
| `saturate(x)` | Colour intensity. |
| `sepia(x)` | Sepia tone. |
| `drop-shadow(...)` | Shadow that follows the alpha shape (unlike `box-shadow`). |

Filters **chain in order**: `filter: grayscale(100%) blur(2px);` is not the same as `blur(2px) grayscale(100%)` in every case, so read left to right.

`backdrop-filter` filters what is behind the element. It needs a translucent background to be visible, and browser support/perf should be checked.

## 7.8 Blend modes, clipping and masking

```css
.duotone {
  background: linear-gradient(135deg, #1d4ed8, #db2777);
  mix-blend-mode: multiply;
}

.rounded-photo {
  clip-path: circle(45%);
}

.fade-bottom {
  mask-image: linear-gradient(to bottom, black 60%, transparent);
}
```

| Property | Use |
|---|---|
| `mix-blend-mode` | Blend an element with what is behind it. |
| `background-blend-mode` | Blend multiple background layers. |
| `clip-path` | Clip to a shape (`circle()`, `ellipse()`, `polygon()`, `path()`, `inset()`). |
| `mask-image` / `mask` | Use an image/gradient as an alpha mask. |
| `shape-outside` | Let text wrap around a shape. |

These are decorative. Do not use them to hide essential content from assistive technology.

## 7.9 Chapter 7 checkpoint

1. Which background value crops, and which shows the whole image? — **cover crops; contain shows all**.
2. What does `background: red;` do to a previously set background image? — **removes it**, because the shorthand resets omitted longhands.
3. Write a `box-shadow` that is soft, below the card, and slightly spread. — e.g. `0 12px 30px 2px rgb(15 23 42 / 0.12)`.
4. What is the difference between `filter: drop-shadow()` and `box-shadow`? — drop-shadow follows the alpha shape; box-shadow follows the border box.

> **Try it —** build a hero with a gradient overlay on a photo, a centred white title, and a glass card using `backdrop-filter`. Then remove the overlay and compare readability.

---

# 8. Positioning, stacking and float

Normal flow lays block boxes vertically and inline boxes horizontally. Positioning lets you take a box out of that flow, or shift it relative to a reference.

## 8.1 `position`

| Value | In normal flow? | Reference for offsets | Notes |
|---|---|---|---|
| `static` | Yes | None | Default. `top`/`left` are ignored. |
| `relative` | Yes (space kept) | Its own normal position | `left: 20px` moves it right; `top: -10px` moves it up. |
| `absolute` | **No** (removed) | Nearest positioned ancestor; otherwise the initial containing block | The classic badge/overlay tool. |
| `fixed` | No | The viewport | Stays put while scrolling. |
| `sticky` | Yes, until threshold | Nearest scrolling ancestor | Sticks when it reaches `top`/`bottom`. |

```css
.panel {
  position: relative;
  width: 320px;
  height: 180px;
}

.badge {
  position: absolute;
  top: 10px;
  right: 10px;
}
```

The badge sits 10px from the panel’s top-right corner **because the panel is positioned**. Without `position: relative` on the panel, the badge would position against the page (the initial containing block).

> **Exam trap —** `absolute` is **not** always relative to the screen. It is relative to the nearest ancestor whose `position` is not `static`. If there is none, it uses the initial containing block. This is the most common positioning exam question.

## 8.2 Offsets

```css
.box {
  position: absolute;
  inset: 0;              /* top/right/bottom/left all 0 */
  inset-block: 1rem;      /* logical top/bottom */
  inset-inline: 2rem;     /* logical left/right */
}
```

`inset: 0` on an absolutely positioned element with a definite size stretches it to fill its containing block. With `width: auto` and both left and right set, the box stretches; with a width set, over-constrained values are resolved according to direction.

## 8.3 `z-index` and stacking contexts

`z-index` orders positioned boxes (and flex/grid items) **within the same stacking context**. Higher numbers are in front.

```css
.modal   { position: fixed; inset: 0; z-index: 1000; }
.tooltip { position: absolute; z-index: 1100; }
```

A child with `z-index: 9999` **cannot escape** an ancestor that creates a lower stacking context. The whole subtree is painted at the ancestor’s level.

Things that create a stacking context include:

- The root element.
- `position` other than `static` with a `z-index` other than `auto`.
- `opacity` less than 1.
- `transform`, `filter`, `perspective`, `clip-path`, `mask`.
- `isolation: isolate`.
- `will-change` naming one of those properties.
- Flex/grid items with `z-index` other than `auto`.

> **Exam trap —** adding `transform` or `opacity` to a parent can break a child’s `z-index` because the parent becomes a new stacking context. “Why is my modal behind the header?” is often this.

## 8.4 Sticky headers

```css
.site-header {
  position: sticky;
  top: 0;
  z-index: 50;
  background: white;
  border-bottom: 1px solid #e2e8f0;
}
```

`sticky` needs a threshold (`top`, `bottom`, `left`, or `right`) and a scrolling ancestor. It also needs the element to be smaller than the scroll container, or it will never move.

## 8.5 Centring recipes

**Horizontally centre a block:**

```css
.container {
  width: min(100% - 2rem, 70rem);
  margin-inline: auto;
}
```

**Centre anything with flex:**

```css
.center {
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100svh;
}
```

**Centre with grid:**

```css
.center {
  display: grid;
  place-items: center;
  min-height: 100svh;
}
```

**Centre an absolute box:**

```css
.centre-abs {
  position: absolute;
  inset: 0;
  margin: auto;
  width: 300px;
  height: 200px;
}
```

## 8.6 Float and clear

```css
.figure {
  float: right;
  width: 240px;
  margin: 0 0 1rem 1.5rem;
}

.clear { clear: both; }
```

`float` lets inline content wrap around a box. `clear` stops an element from sitting beside a float. A parent with only floated children collapses to zero height unless it establishes a block formatting context:

```css
.parent { display: flow-root; }   /* modern, clean */
.parent { overflow: hidden; }     /* older trick, has side effects */
```

Floats were the old layout system. Use flex or grid for page layout; keep float for the “image with text wrapped around it” case.

## 8.7 `object-fit` and `object-position`

```css
.avatar {
  width: 120px;
  height: 120px;
  object-fit: cover;
  object-position: center;
  border-radius: 50%;
}
```

`object-fit` controls how a replaced element (image, video) fills its box:

| Value | Behaviour |
|---|---|
| `fill` | Stretch to fill (may distort). |
| `contain` | Show the whole image, letterbox. |
| `cover` | Fill the box, crop overflow. |
| `none` | Natural size, may overflow. |
| `scale-down` | The smaller of `none` and `contain`. |

This is the correct way to make a circular avatar without distorting the face.

## 8.8 Chapter 8 checkpoint

1. What do `top` and `left` do on `position: static`? — **nothing**.
2. What is the containing block for `absolute`? — nearest non-static ancestor, else the initial containing block.
3. Why can a child with `z-index: 9999` be behind an outside element? — its ancestor’s stacking context limits it.
4. How do you make a sticky header? — `position: sticky; top: 0;` inside a scrolling container.

> **Try it —** give the CV header `position: relative` and add a “New” badge with `position: absolute; top: 10px; right: 10px`. Then remove `position: relative` and watch the badge jump.

---

# 9. Flexbox

Flexbox is a **one-dimensional** layout system: it distributes items along one main axis, with alignment on the cross axis. It is the right tool for navigation bars, button rows, card rows, media objects, and centring.

## 9.1 The model

```css
.row {
  display: flex;
  gap: 1rem;
}
```

- The element with `display: flex` is the **flex container**.
- Its direct children become **flex items**.
- The **main axis** is the direction items flow: horizontal by default.
- The **cross axis** is perpendicular to the main axis.

> **Exam trap —** only **direct children** become flex items. A grandchild is a normal element unless its own parent is also a flex container.

## 9.2 Direction and wrapping

| Property | Values | Use |
|---|---|---|
| `flex-direction` | `row` (default), `row-reverse`, `column`, `column-reverse` | Sets the main axis. |
| `flex-wrap` | `nowrap` (default), `wrap`, `wrap-reverse` | Allows multiple lines. |
| `flex-flow` | `<direction> <wrap>` | Shorthand. |

```css
.stack {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}
```

When `flex-direction: column`, the main axis becomes vertical. `justify-content` then distributes **vertically**, and `align-items` aligns **horizontally**. This axis swap is the part that breaks brains.

## 9.3 Alignment

| Property | Axis | What it does |
|---|---|---|
| `justify-content` | Main | Distributes items and free space along the main axis. |
| `align-items` | Cross | Aligns items within the line. |
| `align-content` | Cross | Distributes **lines** when wrapping. |
| `align-self` | Cross | Overrides `align-items` for one item. |
| `place-content` | Both | `align-content` + `justify-content`. |
| `place-items` | Both | `align-items` + `justify-items`. |
| `place-self` | Both | `align-self` + `justify-self`. |

`justify-content` values:

| Value | Effect |
|---|---|
| `flex-start` | Pack at the start. |
| `flex-end` | Pack at the end. |
| `center` | Centre. |
| `space-between` | First at start, last at end, equal gaps. |
| `space-around` | Equal space around each item. |
| `space-evenly` | Equal space between items and edges. |

## 9.4 `gap`

```css
.cards {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
}
```

`gap` replaces margin hacks. It applies between items, not around the outer edges. `row-gap` and `column-gap` control each axis.

## 9.5 Growing, shrinking and basis

| Property | Meaning |
|---|---|
| `flex-grow` | How much of the **positive free space** the item takes. |
| `flex-shrink` | How much the item shrinks when space is negative. |
| `flex-basis` | The item’s initial main size before growing/shrinking. |
| `flex` | Shorthand: `grow shrink basis`. |

```css
.sidebar { flex: 0 0 240px; }   /* fixed 240px, no grow/shrink */
.main    { flex: 1 1 0; }       /* take the rest */
```

Common shorthands:

- `flex: 1` = `1 1 0%` — share the remaining space equally.
- `flex: auto` = `1 1 auto` — size from content, then share extra.
- `flex: none` = `0 0 auto` — do not grow or shrink.

> **Exam trap —** a flex item’s default `min-width` is `auto`, not `0`. Long unbreakable content can prevent shrinking and cause overflow. Set `min-width: 0` on the item (or use `minmax(0, 1fr)` in grid) when text must shrink.

## 9.6 `order`

```css
.first { order: -1; }
.last  { order: 1; }
```

Items are painted in ascending `order` (default `0`). `order` changes **visual order only**, not DOM or keyboard order. Do not use it to reorder meaningful content; it creates an accessibility mismatch.

## 9.7 Recipes

**Navigation bar:**

```css
.nav {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 1rem 1.5rem;
}

.nav ul {
  display: flex;
  gap: 1.25rem;
  list-style: none;
  margin: 0;
  padding: 0;
}
```

**Card row that wraps:**

```css
.cards {
  display: flex;
  flex-wrap: wrap;
  gap: 1rem;
  justify-content: center;
  align-items: stretch;
}

.cards > .card {
  flex: 1 1 220px;
  min-width: 0;
}
```

**Media object (avatar + text):**

```css
.media {
  display: flex;
  align-items: flex-start;
  gap: 1rem;
}

.media__body { flex: 1; min-width: 0; }
```

**Push an item to the far end:**

```css
.toolbar { display: flex; align-items: center; }
.toolbar .spacer { margin-left: auto; }
```

## 9.8 Flexbox versus grid

Use **flex** when the content should determine the layout along one axis: a row of buttons, a navbar, a card row, a media object. Use **grid** when you need rows and columns together, or when the layout should determine the content: a page shell, a dashboard, a gallery.

> **Try it —** rebuild the CV’s skills chips with `display: flex; flex-wrap: wrap; gap: 0.5rem`. Then change `flex-wrap` to `nowrap` and observe the overflow.

---

# 10. Grid

Grid is a **two-dimensional** layout system: rows and columns at the same time. It is the right tool for page shells, dashboards, galleries, and any layout where alignment across both axes matters.

## 10.1 The model

```css
.layout {
  display: grid;
  grid-template-columns: 160px 1fr 180px;
  gap: 12px;
}
```

- The element with `display: grid` is the **grid container**.
- Direct children become **grid items**.
- `grid-template-columns` / `grid-template-rows` define the **explicit grid**.
- Items placed outside those tracks create **implicit** tracks.

## 10.2 Tracks and fractions

```css
.grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: 200px 100px;
  gap: 1rem;
}
```

| Value | Meaning |
|---|---|
| `200px` | Fixed track. |
| `1fr` | One fraction of the remaining space after fixed tracks and gaps. |
| `repeat(3, 1fr)` | Three equal fractions. |
| `minmax(200px, 1fr)` | At least 200px, at most one fraction. |
| `auto` | Size to content / stretch. |
| `min-content` | Narrowest without overflow. |
| `max-content` | Widest content. |
| `fit-content(300px)` | Content-sized but capped. |

```css
/* responsive gallery without media queries */
.gallery {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 1rem;
}
```

- `auto-fit` collapses empty tracks; `auto-fill` keeps them.
- `minmax(220px, 1fr)` prevents cards from getting narrower than 220px.

> **Exam trap —** `1fr` is not “one equal column” in every case. It is one fraction of the **remaining** space after fixed tracks. A single long word can also overflow a `1fr` track unless you use `minmax(0, 1fr)`.

## 10.3 Gaps

```css
.grid {
  gap: 1rem;             /* row and column */
  row-gap: 1.5rem;
  column-gap: 0.75rem;
}
```

Gaps only appear **between** tracks, never outside the grid.

## 10.4 Placing items

Grid lines are numbered from 1. A 3-column grid has four vertical lines.

```css
.feature {
  grid-column: 1 / 3;    /* start line 1, end line 3 */
  grid-row: 2 / 4;
}
```

| Property | Use |
|---|---|
| `grid-column`, `grid-row` | Start / end line shorthand. |
| `grid-column-start`, `grid-column-end` | Longhands. |
| `grid-area` | `row-start / column-start / row-end / column-end`, or a named area. |
| `span 2` | Occupy two tracks. |

```css
.wide { grid-column: span 2; }
```

## 10.5 Named areas

```css
.page {
  display: grid;
  grid-template-columns: 220px 1fr;
  grid-template-rows: auto 1fr auto;
  grid-template-areas:
    "header header"
    "sidebar main"
    "footer footer";
  min-height: 100svh;
  gap: 1rem;
}

.page > header  { grid-area: header; }
.page > aside   { grid-area: sidebar; }
.page > main    { grid-area: main; }
.page > footer  { grid-area: footer; }

@media (max-width: 700px) {
  .page {
    grid-template-columns: 1fr;
    grid-template-areas:
      "header"
      "main"
      "sidebar"
      "footer";
  }
}
```

Named areas make a page layout readable. The dots (`.`) represent empty cells.

## 10.6 Alignment

| Property | Axis | Use |
|---|---|---|
| `justify-items` | Inline (columns) | Align items inside their cells. |
| `align-items` | Block (rows) | Align items inside their cells. |
| `justify-content` | Inline | Distribute the whole grid when tracks do not fill it. |
| `align-content` | Block | Distribute rows. |
| `justify-self`, `align-self` | Both | Override for one item. |
| `place-items`, `place-content`, `place-self` | Both | Shorthands. |

```css
.cards {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  place-items: center;
}
```

## 10.7 Auto-flow and dense packing

```css
.grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  grid-auto-flow: row;      /* default */
}

.masonry-ish {
  grid-auto-flow: row dense; /* fills holes left by larger items */
}
```

`grid-auto-rows` and `grid-auto-columns` size implicit tracks. `dense` can reorder items visually; use with care for accessibility.

## 10.8 Subgrid

```css
.card-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
}

.card {
  display: grid;
  grid-row: span 2;
  grid-template-rows: subgrid; /* align card rows with the parent grid */
}
```

`subgrid` lets a child grid use the parent’s tracks, so headings and bodies align across cards. Support is good in current browsers but check your target.

## 10.9 Recipes

**Page shell with header, sidebar, main, footer** — see §10.5.

**Responsive gallery with no media query:**

```css
.gallery {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 1rem;
}
```

**Dashboard with a fixed sidebar:**

```css
.dashboard {
  display: grid;
  grid-template-columns: 240px minmax(0, 1fr);
  gap: 1.5rem;
}
```

The `minmax(0, 1fr)` prevents long table content from blowing out the main column.

> **Exam trap —** a grid item with `grid-column: 1 / 3` spans from line 1 to line 3, which is **two tracks**, not three. Count lines, not tracks.

## 10.10 Grid versus flex

| Use grid when | Use flex when |
|---|---|
| You need rows **and** columns. | You need one axis. |
| You want items aligned across rows. | Items should size to content. |
| You know the page shell. | You have a toolbar or card row. |
| You want named areas. | You want simple distribution. |

> **Try it —** rebuild the CV’s `.split` section with `grid-template-columns: 1.15fr 1fr; gap: 40px;`. Then change to `1fr` under 640px and observe the stack.

---

# 11. Responsive design

Responsive design means the page adapts to the device, the viewport, and sometimes the component’s own container — without a separate mobile site.

## 11.1 The viewport meta tag

```html
<meta name="viewport" content="width=device-width, initial-scale=1">
```

Without it, mobile browsers assume a ~980px layout viewport and zoom out. With it, CSS pixels match the device width, and media queries behave as expected.

## 11.2 Media queries

```css
@media (max-width: 640px) {
  .split { grid-template-columns: 1fr; }
}
```

A media query has a **media type** (`screen`, `print`, `all`) and/or **features**:

```css
@media screen and (min-width: 768px) { … }
@media (400px <= width <= 900px) { … }
```

### Mobile-first versus desktop-first

**Mobile-first** writes the small layout as the default, then adds complexity with `min-width`:

```css
.cards { grid-template-columns: 1fr; }

@media (min-width: 640px) {
  .cards { grid-template-columns: repeat(2, 1fr); }
}

@media (min-width: 960px) {
  .cards { grid-template-columns: repeat(3, 1fr); }
}
```

**Desktop-first** starts large and removes with `max-width`. Both work, but mobile-first usually produces less overriding and better performance on phones.

> **Exam trap —** `max-width: 640px` means “640px and **narrower**”; `min-width: 640px` means “640px and **wider**”. At exactly 640px, both match. Use consistent boundaries to avoid gaps.

### Common breakpoints

There is no universal set. A practical starting point:

| Width | Target |
|---|---|
| `< 480px` | Small phones |
| `480–640px` | Large phones |
| `640–900px` | Tablets / small laptops |
| `900–1200px` | Laptops |
| `> 1200px` | Desktops |

Choose breakpoints where **your layout breaks**, not where a device catalogue says.

## 11.3 Fluid type and spacing

```css
h1 {
  font-size: clamp(1.75rem, 1.2rem + 2vw, 3rem);
}

.section {
  padding-block: clamp(2rem, 5vw, 5rem);
}
```

`clamp(min, preferred, max)` keeps text readable at both ends while scaling in between. Avoid pure `vw` font sizes: they can become unreadably small or huge.

## 11.4 Responsive images

```css
img {
  max-width: 100%;
  height: auto;
}
```

This prevents overflow while preserving aspect ratio. It does **not** serve a smaller file to a phone.

```html
<img
  src="photo-800.jpg"
  srcset="photo-400.jpg 400w, photo-800.jpg 800w, photo-1600.jpg 1600w"
  sizes="(max-width: 640px) 100vw, 50vw"
  alt="Description"
  width="800"
  height="600"
  loading="lazy"
>
```

`srcset` + `sizes` let the browser choose an appropriate resolution. Always keep `width` and `height` (or `aspect-ratio`) to reserve space and prevent layout shift.

`<picture>` is for art direction or modern formats:

```html
<picture>
  <source srcset="hero.avif" type="image/avif">
  <source srcset="hero.webp" type="image/webp">
  <img src="hero.jpg" alt="…">
</picture>
```

## 11.5 Container queries

Media queries respond to the **viewport**. Container queries respond to a **component’s container**.

```css
.card-wrap {
  container-type: inline-size;
  container-name: card;
}

@container card (min-width: 420px) {
  .card {
    display: grid;
    grid-template-columns: 160px 1fr;
    gap: 1rem;
  }
}
```

The same card can be stacked in a narrow sidebar and horizontal in a wide main column without knowing the page width. This is the modern way to build truly reusable components.

## 11.6 Logical properties

Logical properties replace physical directions with writing-mode-aware ones:

| Physical | Logical |
|---|---|
| `margin-left` / `margin-right` | `margin-inline-start` / `margin-inline-end` |
| `margin-top` / `margin-bottom` | `margin-block-start` / `margin-block-end` |
| `padding-left` / `padding-right` | `padding-inline` |
| `width` / `height` | `inline-size` / `block-size` |
| `top` / `bottom` | `inset-block-start` / `inset-block-end` |
| `left` / `right` | `inset-inline-start` / `inset-inline-end` |
| `border-left` | `border-inline-start` |

```css
.card {
  margin-inline: auto;
  padding-block: 1.5rem;
  border-inline-start: 4px solid var(--accent);
}
```

Logical properties make a layout work in right-to-left languages (Arabic, Hebrew) without a second stylesheet.

## 11.7 User preferences

```css
@media (prefers-color-scheme: dark) {
  :root {
    --paper: #0b1220;
    --ink: #e2e8f0;
    --line: #1e293b;
  }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}

@media (prefers-contrast: more) {
  :root { --muted: #334155; }
}
```

Respecting `prefers-reduced-motion` is not optional for a polished site. It protects users with vestibular disorders.

## 11.8 Testing responsiveness

1. Open DevTools → device toolbar.
2. Test at 320, 375, 480, 640, 768, 1024, 1280, 1440.
3. Test with the keyboard only (Tab through the page).
4. Test at 200% zoom.
5. Test with a long word, a missing image, and slow network throttling.
6. Test print preview.

> **Exam trap —** hiding content on mobile with `display: none` is not “responsive” if the content is essential. Responsive means reflowing, not deleting.

> **Try it —** take the CV and test it at 320px. Find the first element that overflows. Fix it with `min-width: 0`, `overflow-wrap: anywhere`, or a different grid template.

---

# Part III — Type, motion and interface

# 12. Typography

Typography is most of web design. CSS gives you control over the font, the size, the spacing, the line length, and the rhythm of the page.

## 12.1 Font families

```css
body {
  font-family: Georgia, "Times New Roman", serif;
}

code {
  font-family: "Cascadia Code", Consolas, "Courier New", monospace;
}
```

- `font-family` is a **list** of fallbacks, tried left to right.
- Quote family names containing spaces: `"Segoe UI"`.
- Always finish with a **generic family**: `serif`, `sans-serif`, `monospace`, `cursive`, `fantasy`, `system-ui`.
- `system-ui` uses the operating system’s UI font; it is fast and native-looking but varies by platform.

## 12.2 `@font-face` and font loading

```css
@font-face {
  font-family: "Inter";
  src: url("fonts/Inter-Regular.woff2") format("woff2");
  font-weight: 400;
  font-style: normal;
  font-display: swap;
}
```

| `font-display` | Behaviour |
|---|---|
| `auto` | Browser default. |
| `block` | Short invisible period, then swap. |
| `swap` | Show fallback immediately, swap when ready. |
| `fallback` | Short block, then fallback if slow. |
| `optional` | Use the font only if it is quick; otherwise skip. |

`swap` is usually the best default for body text. It avoids invisible text but can cause a visible reflow.

## 12.3 Size, weight, style, variant

```css
h1 {
  font-size: clamp(2rem, 1.4rem + 2vw, 3.5rem);
  font-weight: 700;
  font-style: normal;
  font-variant: small-caps;
  letter-spacing: -0.02em;
}
```

| Property | Use |
|---|---|
| `font-size` | Size; use `rem`/`clamp()` for scalable type. |
| `font-weight` | `100`–`900`, or `normal` (400), `bold` (700). |
| `font-style` | `normal`, `italic`, `oblique`. |
| `font-variant` | `small-caps`, ligatures, numeric variants. |
| `font-stretch` | Condensed/expanded faces. |
| `font-feature-settings` | Low-level OpenType features. |
| `font-variation-settings` | Variable-font axes. |
| `line-height` | Line box height; unitless preferred. |

## 12.4 The `font` shorthand

```css
body {
  font: 16px/1.6 "Segoe UI", Arial, sans-serif;
}

h1 {
  font: italic small-caps 700 28px/1.2 Georgia, serif;
}
```

The shorthand **requires font-size and font-family**. It may include style, variant, weight, and line-height (after the slash). Omitted values reset to initial.

> **Exam trap —** `font: 16px Arial;` is valid; `font: Arial;` is not (no size). The family must come last.

## 12.5 Line height and measure

```css
p {
  max-width: 68ch;
  line-height: 1.6;
}
```

- Unitless `line-height` scales with font size and is preferred.
- A comfortable reading measure is roughly **45–75 characters**; `68ch` is a good default.
- Headings need tighter line-height (`1.1–1.25`) than body text.

## 12.6 Spacing, alignment, indentation

| Property | Use |
|---|---|
| `letter-spacing` | Space between letters; use sparingly, often negative on large headings. |
| `word-spacing` | Space between words. |
| `text-align` | `left`, `right`, `center`, `justify`, `start`, `end`. |
| `text-indent` | First-line indent. |
| `text-align-last` | Alignment of the last line. |
| `text-justify` | Justification method. |
| `direction` | `ltr` / `rtl`. |
| `writing-mode` | Horizontal/vertical text flow. |

> **Exam trap —** `text-align: center` centres the **inline content inside** the container, not the container itself. To centre a block, use `margin-inline: auto` (with a width) or a flex/grid parent.

## 12.7 Decoration and shadow

```css
a {
  text-decoration: underline;
  text-decoration-color: color-mix(in oklab, currentColor 40%, transparent);
  text-decoration-thickness: 1px;
  text-underline-offset: 0.18em;
}

h1 {
  text-shadow: 0 2px 12px rgb(15 23 42 / 0.25);
}
```

`text-shadow` order: **offset-x offset-y [blur] colour**. It needs at least two offsets. `text-shadow: 20px` alone is invalid.

`text-decoration` can be split into line, colour, style, and thickness. `text-decoration: none` removes the underline but should be paired with another affordance for links.

## 12.8 Wrapping, whitespace, overflow

| Property | Use |
|---|---|
| `white-space: normal` | Collapse spaces, wrap normally. |
| `white-space: nowrap` | No wrapping; can overflow. |
| `white-space: pre` | Preserve spaces and line breaks; no wrapping. |
| `white-space: pre-wrap` | Preserve and wrap. |
| `word-break` | Break within words (`break-all`, `keep-all`). |
| `overflow-wrap: anywhere` | Break long words when needed. |
| `hyphens: auto` | Hyphenate with language rules. |
| `text-overflow: ellipsis` | Add an ellipsis when clipped; needs `overflow: hidden` and `white-space: nowrap`. |
| `text-wrap: balance` | Balance heading lines. |
| `text-wrap: pretty` | Avoid orphans in paragraphs. |

```css
.truncate {
  overflow: hidden;
  white-space: nowrap;
  text-overflow: ellipsis;
}
```

## 12.9 Lists and markers

```css
ul {
  list-style: square inside;
}

li::marker {
  color: crimson;
  font-weight: bold;
}
```

| Property | Use |
|---|---|
| `list-style-type` | `disc`, `circle`, `square`, `decimal`, `lower-alpha`, `upper-roman`, `none`. |
| `list-style-position` | `inside` / `outside`. |
| `list-style-image` | Custom image marker. |
| `list-style` | Shorthand. |

`none` is a **type** value, not a position. To remove bullets: `list-style-type: none;` (and usually `padding-left: 0`).

> **Exam trap —** `list-style-position: none` is invalid. Use `list-style-type: none`.

## 12.10 Writing modes and direction

```css
.vertical-label {
  writing-mode: vertical-rl;
  text-orientation: mixed;
}
```

`writing-mode` changes the flow of text and therefore the meaning of logical properties. `direction: rtl` is the basis for Arabic and Hebrew layouts; pair it with `text-align: start` and logical properties.

## 12.11 A practical type scale

```css
:root {
  --step--1: clamp(0.83rem, 0.8rem + 0.15vw, 0.9rem);
  --step-0:  clamp(1rem, 0.95rem + 0.25vw, 1.125rem);
  --step-1:  clamp(1.25rem, 1.15rem + 0.5vw, 1.5rem);
  --step-2:  clamp(1.56rem, 1.35rem + 1vw, 2rem);
  --step-3:  clamp(1.95rem, 1.6rem + 1.8vw, 2.75rem);
}
```

Use the steps consistently: body `--step-0`, section headings `--step-2`, page title `--step-3`. Consistent scale is what makes a page look designed rather than assembled.

> **Try it —** set `body { font: 16px/1.6 Georgia, serif; max-width: 68ch; margin-inline: auto; }` and add a heading. Then change only the line-height to `1.2` and observe the density.

---

# 13. Transforms, transitions and animations

## 13.1 Transforms

`transform` moves, rotates, scales, or skews an element **without changing the layout** of its neighbours.

```css
.card:hover {
  transform: translateY(-4px) scale(1.01);
  transform-origin: center;
}
```

### 2D functions

| Function | Effect |
|---|---|
| `translate(x, y)` | Move. |
| `translateX(x)`, `translateY(y)` | Move on one axis. |
| `scale(x, y)` | Scale; one value = uniform. |
| `scaleX(x)`, `scaleY(y)` | Scale one axis. |
| `rotate(angle)` | Rotate clockwise. |
| `skew(x, y)` | Slant. |
| `matrix(a,b,c,d,e,f)` | Low-level 2D matrix. |

### 3D functions

| Function | Effect |
|---|---|
| `translateZ(z)`, `translate3d(x,y,z)` | Move in depth. |
| `rotateX(angle)`, `rotateY(angle)`, `rotate3d(x,y,z,angle)` | Rotate in 3D. |
| `scaleZ(z)`, `scale3d(x,y,z)` | Scale depth. |
| `perspective(d)` | Depth perspective for children. |
| `matrix3d(...)` | Low-level 4×4 matrix. |

```css
.scene {
  perspective: 800px;
}

.flip:hover {
  transform: rotateY(180deg);
  transform-style: preserve-3d;
}
```

`transform-origin` sets the pivot: `center`, `top left`, `20% 80%`, etc.

> **Exam trap —** transforms do not affect normal flow. A scaled or translated element can overlap neighbours, and `transform` creates a stacking context (which can break `z-index` assumptions).

## 13.2 Transitions

A transition animates a property when its value **changes**, usually on hover, focus, or a class toggle.

```css
.button {
  background: #2563eb;
  transition: background-color 200ms ease, transform 200ms ease;
}

.button:hover {
  background: #1d4ed8;
  transform: translateY(-1px);
}
```

Longhands:

| Property | Use |
|---|---|
| `transition-property` | Which properties animate. |
| `transition-duration` | How long. |
| `transition-timing-function` | Speed curve. |
| `transition-delay` | Wait before starting. |
| `transition-behavior` | Allows transitions of discrete properties (`allow-discrete`). |

Shorthand:

```css
transition: property duration timing-function delay;
```

> **Exam trap —** in the shorthand, the **first time is duration**, the **second is delay**. `transition: all 0.3s 0.1s ease;` means 300ms duration, 100ms delay.

Not every property animates. `display`, `position`, and most layout properties do not interpolate. `opacity`, `transform`, `color`, `background-color`, `filter`, and `box-shadow` are safe and performant. Animating `width`, `height`, `top`, or `left` can trigger layout and jank; prefer `transform` and `opacity`.

## 13.3 Timing functions

| Value | Feel |
|---|---|
| `linear` | Constant speed. |
| `ease` | Slow start/end (default). |
| `ease-in` | Slow start. |
| `ease-out` | Slow end. |
| `ease-in-out` | Slow both. |
| `cubic-bezier(x1,y1,x2,y2)` | Custom curve. |
| `steps(n, end)` | Stepped animation. |
| `linear(...)` | Custom linear points. |

```css
.bounce {
  transition: transform 400ms cubic-bezier(0.34, 1.56, 0.64, 1);
}
```

## 13.4 Keyframe animations

```css
@keyframes move {
  0%   { transform: translate(0, 0);      background: blue; }
  50%  { transform: translate(200px, 0);  background: red; }
  100% { transform: translate(200px, 200px); background: green; }
}

.box {
  width: 80px;
  height: 80px;
  animation: move 4s linear 1s 3 alternate forwards;
}
```

The shorthand order:

```
name duration timing-function delay iteration-count direction fill-mode play-state
```

| Part | Meaning in the example |
|---|---|
| `move` | Animation name. |
| `4s` | Duration of one iteration. |
| `linear` | Timing function. |
| `1s` | Delay before starting. |
| `3` | Iteration count. |
| `alternate` | Forward, back, forward. |
| `forwards` | Keep the final state after ending. |

`animation-fill-mode`:

- `none` — no styles applied outside the active period.
- `forwards` — keep the last keyframe.
- `backwards` — apply the first keyframe during the delay.
- `both` — forwards + backwards.

`animation-direction`: `normal`, `reverse`, `alternate`, `alternate-reverse`.
`animation-play-state: paused` pauses; `running` resumes.

> **Exam trap —** the path in the example has **two segments**: right along the top (0→50%), then down (50→100%). It is not one diagonal. Also, `alternate` reverses the whole sequence, so the second iteration goes down then left.

## 13.5 Multiple animations

```css
.loader {
  animation:
    spin 1s linear infinite,
    pulse 2s ease-in-out infinite;
}
```

Comma-separate each animation. Each may have its own duration, delay, and timing.

## 13.6 Reduced motion

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```

This is a baseline accessibility requirement. It does not remove functionality; it removes unnecessary motion.

## 13.7 Modern motion features

**View transitions** animate between DOM states or pages:

```css
@view-transition { navigation: auto; }

.card { view-transition-name: card; }
```

**Scroll-driven animations** tie an animation to scroll progress:

```css
@keyframes reveal {
  from { opacity: 0; transform: translateY(20px); }
  to   { opacity: 1; transform: none; }
}

.reveal {
  animation: reveal linear both;
  animation-timeline: view();
  animation-range: entry 0% cover 40%;
}
```

Check browser support before relying on these; provide a static fallback.

## 13.8 Recipes

**Hover lift:**

```css
.card {
  transition: transform 180ms ease, box-shadow 180ms ease;
}

.card:hover {
  transform: translateY(-3px);
  box-shadow: 0 16px 40px rgb(15 23 42 / 0.16);
}
```

**Spinner:**

```css
.spinner {
  width: 32px;
  height: 32px;
  border: 3px solid #e2e8f0;
  border-top-color: #2563eb;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to { transform: rotate(1turn); }
}
```

**Fade-in on load:**

```css
.fade-in {
  animation: fade 600ms ease both;
}

@keyframes fade {
  from { opacity: 0; transform: translateY(12px); }
  to   { opacity: 1; transform: none; }
}
```

> **Try it —** add a hover lift to every CV section card. Then add the reduced-motion block and test with the OS “reduce motion” setting.

---

# 14. Forms, tables, lists and UI

## 14.1 Form styling basics

Form controls do **not** inherit the page font by default. Set it explicitly:

```css
button,
input,
select,
textarea {
  font: inherit;
  color: inherit;
}

input,
textarea,
select {
  width: 100%;
  padding: 0.65rem 0.8rem;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  background: white;
}

input:focus-visible,
textarea:focus-visible,
select:focus-visible {
  outline: 2px solid #2563eb;
  outline-offset: 2px;
  border-color: #2563eb;
}
```

## 14.2 `appearance` and custom controls

```css
select {
  appearance: none;
  background-image: url("chevron.svg");
  background-repeat: no-repeat;
  background-position: right 0.75rem center;
  padding-right: 2.25rem;
}
```

`appearance: none` removes the native look. If you remove it, you must rebuild the affordance (arrow, checkbox mark, focus state). Do not remove native controls without a replacement.

## 14.3 Focus and validation states

```css
input:focus-visible {
  outline: 2px solid #2563eb;
}

input:user-invalid {
  border-color: #dc2626;
  background: #fef2f2;
}

input:user-valid {
  border-color: #16a34a;
}

input:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
```

`user-invalid` is better than `invalid` because it waits until the user has interacted, avoiding red fields on first load.

## 14.4 Placeholder, file button, accent colour

```css
input::placeholder {
  color: #94a3b8;
  opacity: 1;
}

input::file-selector-button {
  font: inherit;
  padding: 0.45rem 0.8rem;
  border: 0;
  border-radius: 6px;
  background: #e2e8f0;
  margin-right: 0.75rem;
  cursor: pointer;
}

:root {
  accent-color: #2563eb;
  color-scheme: light dark;
}
```

`accent-color` colours native checkboxes, radios, range sliders, and progress bars. `color-scheme` tells the browser which native UI scheme to use.

## 14.5 Custom checkbox

```html
<label class="check">
  <input type="checkbox" name="terms">
  <span>I accept the terms</span>
</label>
```

```css
.check {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  cursor: pointer;
}

.check input {
  width: 1.1rem;
  height: 1.1rem;
  accent-color: #2563eb;
}
```

For a fully custom box, hide the input visually (not with `display: none` if you need focus), style `::before` on the label, and use `:checked + span` or `:has()`. Always keep the input in the accessibility tree and focusable.

## 14.6 Tables

```css
table {
  width: 100%;
  border-collapse: collapse;
  font-variant-numeric: tabular-nums;
}

caption {
  caption-side: top;
  text-align: left;
  font-weight: bold;
  padding-bottom: 0.5rem;
}

th, td {
  padding: 0.6rem 0.75rem;
  border-bottom: 1px solid #e2e8f0;
  text-align: left;
  vertical-align: top;
}

thead th {
  background: #f8fafc;
  font-weight: 600;
}

tbody tr:nth-child(even) {
  background: #f8fafc;
}
```

| Property | Use |
|---|---|
| `border-collapse` | `collapse` merges adjacent borders; `separate` keeps gaps. |
| `border-spacing` | Gap between cells when separate; no effect when collapsed. |
| `table-layout` | `auto` sizes to content; `fixed` uses declared widths and is faster. |
| `caption-side` | `top` / `bottom`. |
| `empty-cells` | Show/hide borders on empty cells (separate borders). |
| `vertical-align` | Align cell content. |

> **Exam trap —** use tables for **data**, not layout. A layout table creates accessibility and responsive problems that CSS grid solves cleanly.

## 14.7 Lists

```css
ul.clean {
  list-style: none;
  padding: 0;
  margin: 0;
}

ul.clean li {
  display: flex;
  gap: 0.5rem;
  align-items: baseline;
}
```

For navigation, remove markers and padding, then use flex. For prose, keep markers and spacing.

## 14.8 Interaction properties

| Property | Use |
|---|---|
| `cursor` | `pointer`, `text`, `grab`, `not-allowed`, etc. |
| `pointer-events` | `none` disables hit-testing on an element. |
| `user-select` | `none` prevents text selection. |
| `resize` | `both`, `horizontal`, `vertical` on resizable elements. |
| `touch-action` | Control touch gestures. |
| `scrollbar-width` | `auto`, `thin`, `none`. |
| `scrollbar-color` | Thumb and track colours. |
| `scroll-behavior` | `smooth` for anchor scrolling; respect reduced motion. |
| `scroll-snap-type` | Snap scrolling for carousels. |

```css
.carousel {
  display: flex;
  overflow-x: auto;
  scroll-snap-type: x mandatory;
  scroll-behavior: smooth;
}

.carousel > * {
  scroll-snap-align: start;
  flex: 0 0 80%;
}
```

## 14.9 Accessibility checklist for UI

1. Every input has a `<label for="…">` or wrapping label.
2. Focus is visible (`:focus-visible`).
3. Colour is not the only signal (add text/icon).
4. Contrast ratio is at least 4.5:1 for body text, 3:1 for large text.
5. Hit targets are at least 44×44px on touch.
6. `prefers-reduced-motion` is respected.
7. `display: none` is not hiding essential content from mobile.
8. Buttons are `<button>`, links are `<a>`; do not style a `<div>` as a button.

> **Try it —** style the CV contact form with the rules above. Tab through it and confirm every focus ring is visible and every field has a label.

---

# 15. The modern CSS toolbox

These are the features that separate “CSS that works” from “CSS that feels current”. Most are supported in current browsers; check caniuse for your target.

## 15.1 Custom properties (CSS variables)

```css
:root {
  --brand: #2563eb;
  --space: 1rem;
  --radius: 12px;
}

.card {
  background: var(--brand);
  padding: var(--space);
  border-radius: var(--radius);
}
```

- Custom properties are inherited by default.
- They can hold any value, not just colours.
- `var(--x, fallback)` supplies a fallback.
- They can be scoped to a component:

```css
.card--danger {
  --brand: #dc2626;
}
```

This is the basis of theming. Change `--brand` in one place and every consumer updates.

> **Exam trap —** a custom property is **not** a Sass variable. It is resolved at computed-value time, participates in the cascade, and can be changed by media queries or JavaScript.

## 15.2 `@property`

```css
@property --angle {
  syntax: "<angle>";
  initial-value: 0deg;
  inherits: false;
}
```

Typed custom properties can be animated and validated. Without `@property`, `transition: --angle 1s` cannot interpolate because the browser does not know the value is an angle.

## 15.3 Math functions

```css
.sidebar {
  width: clamp(200px, 25vw, 320px);
}

.grid {
  grid-template-columns: repeat(auto-fit, minmax(min(220px, 100%), 1fr));
}
```

`min()`, `max()`, and `clamp()` are the workhorses of fluid layout. `min(220px, 100%)` prevents a track from overflowing a very narrow container.

## 15.4 Colour functions

```css
:root {
  --brand: oklch(55% 0.18 260);
  --brand-soft: color-mix(in oklab, var(--brand) 18%, white);
  --brand-strong: color-mix(in oklab, var(--brand) 80%, black);
}

@media (prefers-color-scheme: dark) {
  :root { --brand-soft: color-mix(in oklab, var(--brand) 30%, black); }
}
```

`oklch()` gives perceptually even lightness, which makes palettes easier. `color-mix()` derives hover/soft/strong variants without hard-coding extra hex values.

## 15.5 `:is()`, `:where()`, `:has()`, `:not()`

```css
:where(h1, h2, h3) { line-height: 1.15; }  /* zero specificity */
:is(h1, h2, h3) a { color: inherit; }      /* highest specificity in list */
.card:has(img)     { padding-top: 0; }     /* parent selection */
.card:not(.featured) { opacity: 0.92; }
```

Use `:where()` for resets and low-specificity defaults; use `:is()` for concise grouping; use `:has()` for state that depends on descendants.

## 15.6 Nesting

```css
.card {
  padding: 1.5rem;

  & h2 { margin-top: 0; }

  &:hover { transform: translateY(-2px); }

  .badge { position: absolute; top: 0.75rem; right: 0.75rem; }
}
```

Nesting reduces repetition but does not replace a naming strategy. Deep nesting creates fragile selectors.

## 15.7 Cascade layers

```css
@layer reset, base, components, utilities;
```

Layers make the order explicit. Put low-priority resets early and utilities late. See §2.5.

## 15.8 Container queries

```css
.card-wrap {
  container-type: inline-size;
}

@container (min-width: 420px) {
  .card { grid-template-columns: 160px 1fr; }
}
```

Component-level responsiveness. See §11.5.

## 15.9 Subgrid

```css
.card {
  display: grid;
  grid-template-rows: subgrid;
  grid-row: span 2;
}
```

Aligns a child’s rows with the parent grid, so card headers and bodies line up across a row.

## 15.10 Logical properties

Use `margin-inline`, `padding-block`, `inset-inline`, `border-inline-start`, `inline-size`, and `block-size` for layouts that work in RTL and vertical writing modes.

## 15.11 Anchor positioning

```css
.trigger {
  anchor-name: --menu;
}

.menu {
  position: absolute;
  position-anchor: --menu;
  top: anchor(bottom);
  left: anchor(left);
  position-try-fallbacks: flip-block, flip-inline;
}
```

Positions a tooltip/menu relative to a trigger without JavaScript. Support is still evolving; provide a fallback.

## 15.12 View transitions

```css
@view-transition { navigation: auto; }

.hero { view-transition-name: hero; }
```

Smooth cross-page or DOM-state transitions. Decorative; the page must work without them.

## 15.13 Scroll-driven animations

```css
@keyframes grow {
  from { transform: scaleX(0); }
  to   { transform: scaleX(1); }
}

.progress {
  animation: grow linear both;
  animation-timeline: scroll(root);
}
```

Ties animation progress to scroll. Use `@supports (animation-timeline: scroll())` if the effect is important.

## 15.14 `@scope` and `@starting-style`

```css
@scope (.card) to (.card__content) {
  img { border-radius: 8px; }
}

.dialog[open] {
  opacity: 1;
  transform: translateY(0);
  transition: opacity 200ms, transform 200ms;
}

@starting-style {
  .dialog[open] {
    opacity: 0;
    transform: translateY(12px);
  }
}
```

`@scope` limits selectors to a subtree; `@starting-style` defines the state before an entry transition, which is otherwise hard to animate from `display: none`.

> **Try it —** convert the CV’s colour palette to `oklch()` and derive soft variants with `color-mix()`. Then add a dark theme using only custom properties.

---

# 16. Print CSS and A4 documents

A CV that looks good on screen can look terrible on paper. Print CSS fixes that.

## 16.1 `@page`

```css
@page {
  size: A4;
  margin: 20mm;
}

@page :first {
  margin-top: 30mm;
}
```

`size` accepts `A4`, `A5`, `letter`, `legal`, or explicit `210mm 297mm`. Margins here are the paper margins; the browser print dialog can override them.

## 16.2 `@media print`

```css
@media print {
  body {
    background: white;
    color: black;
  }

  .no-print,
  nav,
  .refresh,
  .skip-link {
    display: none !important;
  }

  .card {
    box-shadow: none;
    border: 1px solid #ccc;
  }

  a[href]::after {
    content: " (" attr(href) ")";
    font-size: 0.85em;
    color: #555;
  }
}
```

Print styles usually:

- remove backgrounds, shadows, and decorative gradients;
- hide navigation, buttons, and “skip to content” links;
- force black text on white;
- show link URLs after links (optional, often too noisy for a CV);
- prevent sections from splitting across pages.

## 16.3 Page breaks

```css
section {
  break-inside: avoid;
}

h1, h2 {
  break-after: avoid;
}

.new-page {
  break-before: page;
}

p {
  orphans: 3;
  widows: 3;
}
```

| Property | Use |
|---|---|
| `break-before`, `break-after` | Force or avoid a break before/after an element. |
| `break-inside` | Avoid splitting an element across pages. |
| `orphans` | Minimum lines at the bottom of a page. |
| `widows` | Minimum lines at the top of a page. |

Legacy `page-break-*` still works but `break-*` is the modern form.

## 16.4 Colour and images in print

```css
@media print {
  * {
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }
}
```

This asks the browser to preserve background colours. Many browsers still let the user disable “background graphics”, so do not rely on a background colour to convey information.

## 16.5 A4 CV rules

The practical rules from the CV build:

```css
@page {
  size: A4;
  margin: 18mm;
}

body {
  font: 10.5pt/1.45 Georgia, "Times New Roman", serif;
  color: #111;
  background: white;
}

.cv {
  max-width: none;
  box-shadow: none;
  border-radius: 0;
}

section {
  break-inside: avoid;
  padding: 12pt 0;
  border-bottom: 1px solid #ddd;
}

h2 {
  font-size: 12pt;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  border-bottom: 1.5pt solid #1d4ed8;
}
```

For a one-page CV, reduce content rather than shrinking type below 9pt. Check the print preview, not just the screen.

> **Exam trap —** `@media print` does not run in the normal screen view. You must open print preview to test it. A rule that “does nothing” may simply be print-only.

> **Try it —** print the CV to PDF and check: does the header fit, do sections split, are links readable, is the photo cropped correctly?

---

# 17. Case study: the CV page

This chapter connects the theory to the page we actually built. The CV used most of the course at once: custom properties, box model, gradients, `object-fit`, pseudo-elements, absolute positioning, grid, flex, transitions, media queries, and print CSS.

## 17.1 Design tokens

```css
:root {
  --ink: #0f172a;
  --muted: #5b6b7f;
  --accent: #2563eb;
  --page: #eef2f7;
  --paper: #ffffff;
  --line: #e2e8f0;
  --radius: 16px;
}
```

Defining colours once means the whole page can be re-themed by changing a handful of lines. This is the same idea as the `--brand` example in Chapter 15, applied to a real page.

## 17.2 The paper card

```css
body {
  background: var(--page);
  padding: 40px 16px;
}

.cv {
  max-width: 820px;
  margin: 0 auto;
  background: var(--paper);
  border-radius: var(--radius);
  box-shadow: 0 18px 40px rgb(15 23 42 / 0.12);
  overflow: hidden;
}
```

- `max-width` keeps the CV readable on large screens.
- `margin: 0 auto` centres it.
- `border-radius` rounds the sheet.
- `box-shadow` lifts it off the page.
- `overflow: hidden` keeps the gradient header inside the rounded corners.

That last line is a box-model/overflow interaction: without it, the header’s square corners would poke out of the rounded card.

## 17.3 The gradient header

```css
.cv-header {
  background: linear-gradient(135deg, #0f172a 0%, #1d4ed8 100%);
  color: white;
  padding: 36px 40px;
}
```

A linear gradient is an image, not a colour. It needs two or more stops. `135deg` runs from top-left toward bottom-right.

## 17.4 The circular avatar

```css
.avatar {
  width: 120px;
  height: 120px;
  border-radius: 50%;
  object-fit: cover;
  object-position: center;
  border: 3px solid rgb(255 255 255 / 0.5);
}
```

`border-radius: 50%` makes the circle. `object-fit: cover` fills it without stretching the face. `object-position: center` chooses the crop.

The fallback initials used `display: none` by default and JavaScript toggled it if the image failed to load. CSS cannot detect a missing image by itself.

## 17.5 Section headings with a short underline

```css
h2 {
  display: inline-block;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  border-bottom: 2px solid var(--accent);
  padding-bottom: 4px;
}
```

`display: inline-block` makes the element only as wide as its text, so the border underlines the heading rather than the whole page. A block-level `h2` would stretch the border across the container.

## 17.6 The education timeline

```css
.education {
  list-style: none;
  padding-left: 0;
  margin: 0;
}

.education li {
  position: relative;
  border-left: 2px solid var(--line);
  padding: 0 0 24px 24px;
}

.education li::before {
  content: "";
  position: absolute;
  left: -7px;
  top: 4px;
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: var(--paper);
  border: 3px solid var(--accent);
}
```

- The `li` is the positioning context because it has `position: relative`.
- The vertical line is a `border-left`.
- The dot is a `::before` pseudo-element with `position: absolute`, placed on the line with `left: -7px`.
- `content: ""` is required for the pseudo-element to exist.

This is the exact combination of Chapter 3 (pseudo-elements), Chapter 6 (borders/padding), and Chapter 8 (absolute positioning).

## 17.7 Skills and languages side by side

```css
.split {
  display: grid;
  grid-template-columns: 1.15fr 1fr;
  gap: 40px;
}
```

The left column is slightly wider (`1.15fr` vs `1fr`). On narrow screens the grid becomes one column (see §17.9).

**Skill chips:**

```css
.skills {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  list-style: none;
  padding: 0;
}

.skills li {
  background: #eef4ff;
  color: #1e40af;
  border: 1px solid #c7d7fe;
  border-radius: 999px;
  padding: 6px 12px;
  font-size: 0.85rem;
}
```

`border-radius: 999px` is the pill trick. `flex-wrap: wrap` lets chips flow onto new lines.

**Language bars:**

```css
.bar {
  display: block;
  height: 6px;
  background: #e2e8f0;
  border-radius: 999px;
  overflow: hidden;
}

.bar > span {
  display: block;
  height: 100%;
  background: var(--accent);
  border-radius: inherit;
}
```

```html
<span class="bar"><span style="width: 85%"></span></span>
```

The outer span is the track; the inner span is the fill. `width: 85%` is the data. `overflow: hidden` clips the fill to the rounded track.

## 17.8 The hover lift

```css
.refresh {
  display: inline-block;
  background: var(--accent);
  color: white;
  padding: 9px 26px;
  border-radius: 8px;
  text-decoration: none;
  transition: transform 180ms ease, background-color 180ms ease;
}

.refresh:hover {
  transform: translateY(-1px);
  background: #1d4ed8;
}
```

The transition makes the lift smooth. `transform` is used instead of `top` because it does not trigger layout.

## 17.9 The responsive block

```css
@media (max-width: 640px) {
  .cv {
    border-radius: 0;
  }

  .cv-header {
    padding: 24px;
  }

  .cv-header table,
  .cv-header td {
    display: block;
    width: 100%;
    text-align: center;
  }

  .split {
    grid-template-columns: 1fr;
    gap: 24px;
  }

  .avatar {
    margin: 0 auto 16px;
  }
}
```

The header table stacks, the two-column split becomes one column, and the photo centres. This is desktop-first (`max-width`) because the base design is the wide card.

## 17.10 The print block

```css
@media print {
  body {
    background: white;
    padding: 0;
  }

  .cv {
    box-shadow: none;
    border-radius: 0;
    max-width: none;
  }

  .refresh,
  .no-print {
    display: none;
  }

  section {
    break-inside: avoid;
  }
}
```

Printing removes the “website” cues: the grey desk, the shadow, the rounded card, and the refresh button. What remains is a document.

> **Exam trap —** the CV’s mobile layout is triggered by the **viewport**, but the CV’s card can also appear in a narrow column on a wide screen. That is exactly the case where a container query (`@container`) is better than a media query.

> **Try it —** add a dark mode to the CV using custom properties and `prefers-color-scheme`. Keep the print block light.

---

# 18. Debugging and common mistakes

## 18.1 The CSS-not-applying checklist

1. **Path** — is the stylesheet where the HTML says it is? Check the Network tab for 404.
2. **`rel`** — `<link rel="stylesheet" href="…">`. Without `rel`, the browser may ignore it.
3. **Placement** — is the `<link>` inside `<head>`? Is the `<style>` inside `<head>` or `<body>`?
4. **Selector** — does it actually match? Check the element’s classes and IDs in DevTools.
5. **Syntax** — missing colon, brace, semicolon, quote, or unit.
6. **Specificity** — is another rule winning? Look for strikethrough in the Styles panel.
7. **Order** — is a later stylesheet overriding you?
8. **Inheritance** — are you expecting a property that does not inherit?
9. **Computed value** — check the Computed tab; the used value may differ from the declared value.
10. **Cache** — hard reload (Ctrl+F5) if an old stylesheet is stuck.

## 18.2 The common mistakes table

| Mistake | Symptom | Fix |
|---|---|---|
| `color red;` | Declaration ignored | Add the colon: `color: red;` |
| `colour: blue;` | Ignored | Use `color`. |
| `font-size: 20;` | Ignored | `font-size: 20px;` |
| `width: 100%` + padding | Overflow | `box-sizing: border-box`. |
| `border-width: 2px` only | No visible border | Add a style: `border: 2px solid`. |
| `display: none` vs `visibility: hidden` | Layout jump / space kept | Choose deliberately. |
| `height: 200px` on text | Clipped text | `min-height` or `auto`. |
| Vertical margins not summing | Gap too small | Remember margin collapse. |
| `z-index` ignored | Element stays behind | Position it or fix the stacking context. |
| Flex item won’t shrink | Overflow | `min-width: 0`. |
| `100vh` on mobile | Content hidden behind browser UI | `100svh` / `100dvh`. |
| `cover` vs `contain` | Cropped or letterboxed image | Choose by intent. |
| `section p` vs `section > p` | Too many elements styled | Use `>`. |
| `.class` vs `#id` | Rule loses | Match the actual selector. |
| `!important` everywhere | Unmaintainable cascade | Fix specificity/layers. |
| `background: red` | Image disappeared | Use `background-color`. |
| `font: Arial` | Invalid | Include size and family. |
| `text-align: center` on a block | Block not centred | `margin-inline: auto` or flex. |
| `line-height: 20px` | Doesn’t scale | Unitless `1.5`. |
| `opacity` on a container | Text also faded | Use `rgba()` background. |
| `position: absolute` no parent | Positions against page | Add `position: relative`. |
| `::before` no content | Nothing appears | `content: ""`. |
| `height: 100%` no parent height | No effect | Give ancestors a height or use `svh`. |
| `overflow: hidden` on body | Sticky breaks | Use `overflow: clip` or fix the scroll container. |
| Inline element width | Width ignored | `display: inline-block` or `block`. |

## 18.3 DevTools workflow

1. **Inspect** the element (Ctrl+Shift+C).
2. Read the **Styles** panel top to bottom: the winning rule is at the top; overridden rules are struck through.
3. Check the **Computed** tab for the final value.
4. Toggle declarations on and off to see what changes.
5. Use the **Box Model** diagram to inspect content, padding, border, margin.
6. Use the **Layout** pane for grid/flex overlays.
7. Use the **Device toolbar** for responsive testing.
8. Use **Rendering** → “Paint flashing”, “Layout shift regions”, and “Emulate prefers-reduced-motion”.

## 18.4 Validation and compatibility

- Validate CSS with the W3C CSS Validator.
- Check browser support on caniuse or MDN before using a new feature.
- Use `@supports` for progressive enhancement.
- Test with a real phone, not only the emulator.
- Test print preview for any document-style page.

## 18.5 Performance notes

- Animate `transform` and `opacity`, not layout properties.
- Avoid deep descendant selectors for large pages.
- Use `content-visibility: auto` for long off-screen sections (with care).
- Large box-shadows and filters can be expensive; test on low-end devices.
- Self-host fonts and subset them; use `font-display: swap`.
- Compress images and use modern formats (AVIF/WebP) with fallbacks.

> **Try it —** take one broken-looking element in your project and run the ten-step checklist. Write down which step found it.

---

# 19. The exam room

## 19.1 Ten-minute rapid review

1. CSS = presentation; HTML = structure; JavaScript = behaviour.
2. A rule = selector + declaration block; declaration = property + value.
3. Cascade order: importance/origin, layers, specificity, source order.
4. Specificity: ID > class/attribute/pseudo-class > type/pseudo-element. `*` and combinators add nothing.
5. Inline beats stylesheet; author `!important` beats inline; inline `!important` beats both.
6. Inheritance: `color` and fonts inherit; margins, borders, padding do not. A direct rule beats inherited.
7. Box model: content → padding → border → margin. Background paints content + padding (+ border by default).
8. `box-sizing: border-box` makes `width` include padding and border.
9. Margin shorthands are clockwise from top. Vertical margins can collapse.
10. `display: none` removes the box; `visibility: hidden` keeps the space; `opacity: 0` keeps both space and clicks.
11. `position: absolute` is relative to the nearest positioned ancestor, not the screen.
12. `z-index` only works within a stacking context.
13. Flex = one axis; grid = two axes. `justify-content` = main; `align-items` = cross.
14. `1fr` = fraction of remaining space; `minmax(0,1fr)` prevents overflow.
15. `rem` = root; `em` = parent in `font-size`, own size elsewhere.
16. `cover` crops; `contain` fits. `opacity` fades everything; `rgba()` only the background.
17. `text-shadow` needs two offsets. `border` needs width + style + colour.
18. Link order LVHA; add `:focus-visible`.
19. `@media` = viewport; `@container` = component; `@layer` = cascade order; `@supports` = feature detection.
20. Transition animates a change; animation follows keyframes. First time in the shorthand = duration, second = delay.

## 19.2 Specificity quick table

| Selector | Tuple | Points analogy |
|---|---|---|
| `*` | (0,0,0) | 0 |
| `p` | (0,0,1) | 1 |
| `p.intro` | (0,1,1) | 11 |
| `.note` | (0,1,0) | 10 |
| `[required]` | (0,1,0) | 10 |
| `:hover` | (0,1,0) | 10 |
| `p::first-line` | (0,0,2) | 2 |
| `#special` | (1,0,0) | 100 |
| `#nav .link:hover` | (1,2,0) | 120 |

## 19.3 Selector decision table

| Need | Selector |
|---|---|
| All paragraphs | `p` |
| A reusable category | `.card` |
| One unique landmark | `#site-header` |
| Direct children only | `parent > child` |
| Any descendant | `parent child` |
| Next sibling | `h2 + p` |
| All following siblings | `h2 ~ p` |
| Attribute exists | `[required]` |
| Exact attribute value | `[type="email"]` |
| First of its type | `p:first-of-type` |
| Every even row | `tr:nth-child(even)` |
| Not this class | `:not(.featured)` |
| Contains an image | `:has(img)` |
| Before/after content | `::before` / `::after` |
| Keyboard focus | `:focus-visible` |

## 19.4 Layout decision tree

```
Do I need rows AND columns, or alignment across rows?
├─ yes → Grid
│   ├─ page shell → grid-template-areas
│   ├─ gallery → repeat(auto-fit, minmax(...))
│   └─ dashboard → 240px minmax(0, 1fr)
└─ no → Flexbox
    ├─ navbar → justify-content: space-between
    ├─ card row → flex-wrap: wrap + gap
    ├─ centre → place-items / align+justify
    └─ media object → avatar + flex:1 body

Do I need overlap / fixed to viewport?
└─ position: absolute / fixed / sticky (+ z-index)

Do I need text wrapping around a shape?
└─ float (rare)
```

## 19.5 Property-to-purpose table

| Property | Purpose |
|---|---|
| `color` | Text colour. |
| `background` | Background colour/image shorthand. |
| `font` | Font shorthand (size + family required). |
| `font-size` | Text size. |
| `font-weight` | Boldness. |
| `line-height` | Line spacing. |
| `letter-spacing` | Space between letters. |
| `text-align` | Inline content alignment. |
| `text-decoration` | Underline/overline/line-through. |
| `text-transform` | Displayed case. |
| `text-shadow` | Shadow behind text. |
| `white-space` | Space/wrap handling. |
| `width`, `height` | Preferred size. |
| `min-width`, `max-width` | Size bounds. |
| `margin` | Outer spacing. |
| `padding` | Inner spacing. |
| `border` | Visible edge. |
| `border-radius` | Rounded corners. |
| `box-sizing` | Whether width includes padding/border. |
| `overflow` | Clipping/scrolling. |
| `display` | Box type / layout mode. |
| `position` | Flow/offset scheme. |
| `inset` | Top/right/bottom/left shorthand. |
| `z-index` | Stacking order. |
| `float`, `clear` | Text wrap / float clearing. |
| `flex` | Flex item shorthand. |
| `flex-direction` | Main axis. |
| `justify-content` | Main-axis distribution. |
| `align-items` | Cross-axis alignment. |
| `gap` | Space between flex/grid items. |
| `grid-template-columns` | Column tracks. |
| `grid-template-rows` | Row tracks. |
| `grid-template-areas` | Named layout regions. |
| `grid-area` | Place an item in an area. |
| `object-fit` | How an image fills its box. |
| `opacity` | Whole-element transparency. |
| `filter` | Visual effects (blur, grayscale…). |
| `transform` | Move/rotate/scale/skew. |
| `transition` | Animate a property change. |
| `animation` | Keyframe animation. |
| `cursor` | Mouse pointer style. |
| `box-shadow` | Shadow around the box. |
| `outline` | Focus/edge line outside the border. |
| `content` | Generated content for `::before`/`::after`. |
| `list-style` | List marker shorthand. |
| `border-collapse` | Table border model. |
| `break-inside` | Avoid splitting in print. |
| `@page` | Paper size/margins. |

## 19.6 Exam traps from the course

| Wrong idea | Correct |
|---|---|
| “Inline > internal > external” | Specificity, then source order. |
| `absolute` is always screen coordinates | Relative to the nearest positioned ancestor. |
| `controls="false"` disables controls | Boolean attribute: presence enables. |
| `POST` is secure | HTTPS encrypts; POST only changes where data travels. |
| `font-size: 20` is fine | Lengths need units. |
| `line-height: 1.6` needs a unit | Unitless is valid and preferred. |
| `text-shadow: 20px` works | Needs at least two offsets. |
| `opacity` and `rgba()` are the same | Opacity fades the whole element; rgba only the paint. |
| `display: none` and `visibility: hidden` are the same | None removes the box; hidden keeps the space. |
| `p:first-child` matches the first paragraph | It matches the first element child, whatever its type. |
| `::before` works without `content` | It needs `content`, even `""`. |
| `z-index: 9999` always wins | It is limited by the ancestor’s stacking context. |
| `1fr` always fits | Long content can overflow; use `minmax(0,1fr)`. |
| `margin: 10px 20px` sets all sides | Top/bottom 10, left/right 20. |
| `border-width` alone draws a border | Needs a style and usually a colour. |

## 19.7 Mini quiz

Answer without looking. Answers follow.

1. What are the five kinds of “CSS command” in this book?
2. Write the specificity tuple for `#nav .link:hover`.
3. Which wins: external `#x { color:red }` or internal `p { color:blue }`?
4. What does `box-sizing: border-box` include in `width`?
5. Compute the border-box width: `width:200px; padding:10px; border:2px solid;` under `content-box`.
6. What is the difference between `display:none`, `visibility:hidden`, and `opacity:0`?
7. What is the containing block for `position:absolute`?
8. What is the difference between `button:hover` and `button :hover`?
9. In flexbox, which property controls the main axis?
10. What does `1fr` mean in grid?
11. `cover` vs `contain`?
12. What does `@media print` do?
13. Why does `::before` need `content`?
14. What is the difference between a transition and an animation?
15. What does `clamp(1rem, 2vw, 2rem)` do?
16. Why is `min-width: 0` important on a flex item?
17. What does `@layer` change?
18. What does `:has()` do?
19. Why is `text-shadow: 20px` invalid?
20. What is the first time value in the `animation` shorthand?

### Answers

1. At-rule, selector, property, value/function, unit.
2. `(1,2,0)`.
3. The external ID rule: `(1,0,0)` beats `(0,0,1)`.
4. Padding and border (not margin).
5. 224px.
6. None removes the box; hidden keeps the space but not visibility/interaction; opacity 0 keeps space and interaction.
7. The nearest ancestor with `position` other than `static`; otherwise the initial containing block.
8. The first targets the button itself; the second targets a hovered descendant (space = descendant combinator).
9. `justify-content`.
10. One fraction of the remaining space after fixed tracks and gaps.
11. Cover fills and crops; contain fits the whole image and may leave space.
12. Applies rules only when printing/print preview.
13. It generates the pseudo-element’s content; without it, nothing is generated.
14. A transition interpolates a property change; an animation follows a defined keyframe sequence.
15. Keeps a value between 1rem and 2rem, preferring 2vw in between.
16. A flex item’s default `min-width:auto` can prevent shrinking and cause overflow.
17. The order in which cascade layers are compared, before specificity.
18. Selects an element that contains a matching descendant (parent selection).
19. It needs horizontal and vertical offsets; one length is not enough.
20. Duration; the second time is the delay.

---

# Appendices

# Appendix A — Property catalogue by category

This is the lookup table. It covers the properties used in the course and the practical work, plus the modern properties worth knowing. “Use” says what the property is for; “Notes” gives the trap or the value you will actually write.

## A.1 Layout and box model

| Property | Use | Notes |
|---|---|---|
| `display` | Selects the box/layout type. | `block`, `inline`, `inline-block`, `flex`, `grid`, `none`, `flow-root`. |
| `position` | Takes a box out of flow or offsets it. | `static`, `relative`, `absolute`, `fixed`, `sticky`. |
| `top`, `right`, `bottom`, `left` | Offsets for positioned boxes. | Ignored on `static`. |
| `inset` | Shorthand for the four offsets. | `inset: 0` stretches an absolute box. |
| `z-index` | Stacking order. | Only within a stacking context. |
| `width`, `height` | Preferred size. | `auto` is usually right. |
| `min-width`, `min-height` | Lower bounds. | Win over `width`/`height`. |
| `max-width`, `max-height` | Upper bounds. | `max-width: 100%` for images. |
| `inline-size`, `block-size` | Logical width/height. | Writing-mode aware. |
| `aspect-ratio` | Width/height ratio. | `16 / 9`, `1 / 1`, `4 / 3`. |
| `margin` | Outer spacing. | Clockwise; can be negative; can collapse vertically. |
| `margin-inline`, `margin-block` | Logical margins. | `margin-inline: auto` centres. |
| `padding` | Inner spacing. | Cannot be negative. |
| `padding-inline`, `padding-block` | Logical padding. | Good for RTL. |
| `box-sizing` | Whether width includes padding/border. | `border-box` is the common reset. |
| `overflow` | Clip/scroll overflow. | `visible`, `hidden`, `scroll`, `auto`, `clip`. |
| `overflow-x`, `overflow-y` | Per-axis overflow. | Can interact. |
| `overscroll-behavior` | Control scroll chaining. | `contain`, `none`. |
| `float` | Let text wrap around a box. | `left`, `right`, `none`. |
| `clear` | Stop beside floats. | `both`, `left`, `right`. |
| `object-fit` | How images/videos fill their box. | `cover`, `contain`, `fill`, `none`, `scale-down`. |
| `object-position` | Crop/placement of replaced content. | `center`, `top`, percentages. |
| `visibility` | Show/hide while keeping layout space. | `hidden` keeps the box. |
| `contain` | Performance containment. | `layout`, `paint`, `size`, `strict`. |
| `content-visibility` | Skip rendering off-screen content. | `auto` can improve long pages. |
| `isolation` | Create a stacking context. | `isolate`. |
| `float` / `clear` | Legacy layout. | Prefer flex/grid for layout. |

## A.2 Flexbox

| Property | Use | Notes |
|---|---|---|
| `flex` | Item shorthand. | `grow shrink basis`; `flex: 1` = `1 1 0%`. |
| `flex-direction` | Main axis. | `row`, `column`, reversed variants. |
| `flex-wrap` | Allow multiple lines. | `wrap`, `nowrap`. |
| `flex-flow` | Direction + wrap shorthand. | — |
| `flex-grow` | Share positive free space. | Unitless number. |
| `flex-shrink` | Shrink when space is negative. | Unitless number. |
| `flex-basis` | Initial main size. | `auto`, `0`, length, percentage. |
| `justify-content` | Main-axis distribution. | `flex-start`, `center`, `space-between`, etc. |
| `align-items` | Cross-axis alignment. | `stretch`, `center`, `flex-start`. |
| `align-content` | Distribute wrapped lines. | Only with `flex-wrap: wrap`. |
| `align-self` | Per-item cross alignment. | Overrides `align-items`. |
| `order` | Visual order. | Changes visual order, not DOM order. |
| `gap`, `row-gap`, `column-gap` | Space between items. | No outer gap. |
| `place-content`, `place-items`, `place-self` | Alignment shorthands. | — |

## A.3 Grid

| Property | Use | Notes |
|---|---|---|
| `grid` | Grid shorthand. | Rarely needed; longhands are clearer. |
| `grid-template-columns` | Column tracks. | `repeat()`, `minmax()`, `fr`. |
| `grid-template-rows` | Row tracks. | — |
| `grid-template-areas` | Named layout regions. | Dots for empty cells. |
| `grid-template` | Rows/columns/areas shorthand. | — |
| `grid-auto-columns` | Size of implicit columns. | — |
| `grid-auto-rows` | Size of implicit rows. | — |
| `grid-auto-flow` | Placement of unplaced items. | `row`, `column`, `dense`. |
| `grid-row`, `grid-column` | Item placement. | `start / end`, `span n`. |
| `grid-area` | Named area or four-line placement. | — |
| `justify-items` | Inline-axis item alignment. | — |
| `align-items` | Block-axis item alignment. | — |
| `justify-self`, `align-self` | Per-item alignment. | — |
| `justify-content`, `align-content` | Distribute tracks. | — |
| `gap`, `row-gap`, `column-gap` | Space between tracks. | — |
| `grid-template-rows: subgrid` | Inherit parent tracks. | Child must span rows. |

## A.4 Typography

| Property | Use | Notes |
|---|---|---|
| `font-family` | Font stack. | End with a generic family. |
| `font-size` | Size. | `rem`, `clamp()`. |
| `font-weight` | Boldness. | 100–900. |
| `font-style` | Italic/oblique. | — |
| `font-variant` | Small caps/ligatures. | — |
| `font-stretch` | Condensed/expanded. | — |
| `font` | Shorthand. | Size + family required. |
| `line-height` | Line box height. | Unitless preferred. |
| `letter-spacing` | Letter spacing. | Negative on large headings. |
| `word-spacing` | Word spacing. | — |
| `text-align` | Inline alignment. | `start`, `center`, `justify`. |
| `text-indent` | First-line indent. | — |
| `text-transform` | Displayed case. | Does not change source. |
| `text-decoration` | Underline/overline/line-through. | Can split into colour/thickness. |
| `text-underline-offset` | Distance of underline. | — |
| `text-shadow` | Text shadow. | Needs x + y offsets. |
| `text-overflow` | Ellipsis on clipped text. | Needs `overflow:hidden` + `nowrap`. |
| `text-wrap` | `balance`, `pretty`, `nowrap`. | Modern, useful for headings. |
| `white-space` | Space/wrap handling. | `pre`, `pre-wrap`, `nowrap`. |
| `word-break` | Break inside words. | `break-all`, `keep-all`. |
| `overflow-wrap` | Break long words. | `anywhere`, `break-word`. |
| `hyphens` | Automatic hyphenation. | Needs language. |
| `vertical-align` | Inline/table cell alignment. | Not for block centring. |
| `color` | Text colour. | Inherited. |
| `caret-color` | Text cursor colour. | — |
| `direction` | LTR/RTL. | — |
| `writing-mode` | Horizontal/vertical flow. | — |
| `text-orientation` | Glyph orientation in vertical text. | — |
| `quotes` | Quotation marks for `q`. | — |
| `list-style` | List marker shorthand. | Type/position/image. |
| `list-style-type` | Marker type. | `none` removes marker. |
| `list-style-position` | Marker inside/outside. | — |
| `list-style-image` | Custom marker image. | — |
| `::marker` | Style the marker. | Pseudo-element. |
| `font-feature-settings` | OpenType features. | Advanced. |
| `font-variation-settings` | Variable-font axes. | Advanced. |
| `font-size-adjust` | Preserve x-height across fonts. | Useful for fallback matching. |

## A.5 Backgrounds, borders and effects

| Property | Use | Notes |
|---|---|---|
| `background` | Background shorthand. | Resets omitted longhands. |
| `background-color` | Solid background. | — |
| `background-image` | Image/gradient layers. | First layer on top. |
| `background-repeat` | Tiling. | `no-repeat`, `repeat-x`, etc. |
| `background-position` | Image placement. | `center`, percentages. |
| `background-size` | Image scaling. | `cover`, `contain`. |
| `background-attachment` | Scroll/fixed/local. | `fixed` can hurt mobile perf. |
| `background-origin` | Positioning area. | `padding-box` default. |
| `background-clip` | Painting/clipping area. | `text` for gradient text. |
| `background-blend-mode` | Blend layers. | — |
| `border` | Border shorthand. | Width + style + colour. |
| `border-width`, `border-style`, `border-color` | Longhands. | Style defaults to `none`. |
| `border-radius` | Rounded corners. | `50%` for circle. |
| `border-image` | Image border. | Slice + repeat. |
| `border-collapse` | Table border model. | `collapse` / `separate`. |
| `border-spacing` | Table cell gaps. | Only when separate. |
| `box-shadow` | Box shadow. | x y blur spread colour, inset. |
| `outline` | Outline outside border. | No layout space. |
| `outline-offset` | Gap for outline. | — |
| `accent-color` | Native control accent. | Checkboxes, range, progress. |
| `opacity` | Whole-element transparency. | Creates stacking context. |
| `filter` | Visual filters. | Chain in order. |
| `backdrop-filter` | Filter behind element. | Needs translucent background. |
| `mix-blend-mode` | Blend with backdrop. | — |
| `clip-path` | Clip to a shape. | `circle()`, `polygon()`, `path()`. |
| `mask` / `mask-image` | Alpha mask. | — |
| `shape-outside` | Wrap text around a shape. | — |
| `box-decoration-break` | Style fragments across lines. | Advanced. |

## A.6 Transforms and motion

| Property | Use | Notes |
|---|---|---|
| `transform` | Move/rotate/scale/skew. | No layout impact. |
| `transform-origin` | Pivot point. | `center`, percentages. |
| `transform-style` | 3D children. | `preserve-3d`. |
| `perspective` | 3D depth. | On the parent. |
| `perspective-origin` | Vanishing point. | — |
| `backface-visibility` | Show/hide the back face. | `hidden` for card flips. |
| `translate`, `rotate`, `scale` | Individual transform properties. | Modern, animatable separately. |
| `transition` | Animate a property change. | First time = duration, second = delay. |
| `transition-property` | Which properties. | Avoid `all` for performance. |
| `transition-duration` | How long. | — |
| `transition-timing-function` | Speed curve. | `ease`, `cubic-bezier()`, `steps()`. |
| `transition-delay` | Wait before start. | — |
| `transition-behavior` | Discrete property transitions. | `allow-discrete`. |
| `animation` | Keyframe animation shorthand. | Name duration timing delay count direction fill. |
| `animation-name` | Which `@keyframes`. | — |
| `animation-duration` | One iteration length. | — |
| `animation-timing-function` | Speed curve. | — |
| `animation-delay` | Start delay. | — |
| `animation-iteration-count` | Repetitions. | Number or `infinite`. |
| `animation-direction` | Forward/reverse/alternate. | — |
| `animation-fill-mode` | Styles outside the active period. | `forwards`, `backwards`, `both`. |
| `animation-play-state` | Pause/resume. | `paused`, `running`. |
| `will-change` | Hint upcoming changes. | Use sparingly. |
| `offset-path`, `offset-distance` | Motion path. | Advanced. |
| `animation-timeline` | Scroll/view timeline. | Modern. |
| `view-transition-name` | Name a view-transition element. | Modern. |

## A.7 Scrolling, columns and tables

| Property | Use | Notes |
|---|---|---|
| `scroll-behavior` | Smooth anchor scrolling. | Respect reduced motion. |
| `scroll-snap-type` | Snap scrolling. | `x mandatory`. |
| `scroll-snap-align` | Snap point. | `start`, `center`, `end`. |
| `scroll-padding` | Snap/scroll offset. | — |
| `scroll-margin` | Offset for anchor targets. | Useful with sticky headers. |
| `scrollbar-width` | Thin/none scrollbars. | Limited styling. |
| `scrollbar-color` | Thumb/track colour. | Limited styling. |
| `scrollbar-gutter` | Reserve scrollbar space. | Avoids layout shift. |
| `columns` | Multi-column shorthand. | — |
| `column-count` | Number of columns. | — |
| `column-width` | Ideal column width. | — |
| `column-gap` | Gap between columns. | — |
| `column-rule` | Divider line. | — |
| `column-span` | Span all columns. | — |
| `table-layout` | Table sizing algorithm. | `fixed` is faster/predictable. |
| `caption-side` | Caption placement. | `top` / `bottom`. |
| `empty-cells` | Show/hide empty cell borders. | Separate borders only. |

## A.8 UI and interaction

| Property | Use | Notes |
|---|---|---|
| `cursor` | Pointer style. | `pointer` for clickable. |
| `pointer-events` | Enable/disable hit-testing. | `none` disables clicks. |
| `user-select` | Allow/prevent text selection. | `none` for controls. |
| `resize` | Resizable element. | `both`, `horizontal`, `vertical`. |
| `appearance` | Native control look. | `none` requires rebuilding affordance. |
| `touch-action` | Touch gesture handling. | `manipulation`, `pan-y`. |
| `color-scheme` | Native light/dark UI. | `light dark`. |
| `forced-color-adjust` | High-contrast mode. | Use carefully. |
| `zoom` | Scale the element. | Non-standard origin; now standardising. |
| `anchor-name`, `position-anchor` | Anchor positioning. | Modern. |
| `position-area`, `position-try` | Anchor placement/fallbacks. | Modern. |

## A.9 Print and generated content

| Property | Use | Notes |
|---|---|---|
| `size` | Paper size in `@page`. | `A4`, `letter`, explicit. |
| `page` | Named page. | `@page name`. |
| `break-before`, `break-after` | Force/avoid page breaks. | `page`, `avoid`. |
| `break-inside` | Avoid splitting a box. | `avoid`. |
| `orphans`, `widows` | Minimum lines. | Print typography. |
| `print-color-adjust` | Preserve backgrounds. | `exact`. |
| `content` | Generated content. | Required for `::before`/`::after`. |
| `counter-reset`, `counter-increment` | Custom counters. | `counter()` in `content`. |
| `quotes` | Quotation marks. | — |

## A.10 Custom properties and global values

| Item | Use | Notes |
|---|---|---|
| `--name` | Custom property. | Inherited by default. |
| `var(--name, fallback)` | Use a custom property. | Fallback optional. |
| `@property` | Register a typed custom property. | Enables animation/validation. |
| `all` | Reset all properties. | Powerful, dangerous. |
| `inherit` | Take parent value. | — |
| `initial` | Property’s initial value. | — |
| `unset` | Inherit or initial. | — |
| `revert` | Previous origin value. | — |
| `revert-layer` | Previous layer value. | — |
| `currentColor` | Current text colour. | — |
| `transparent` | Transparent black. | — |

---

# Appendix B — Function catalogue

Functions appear inside values. They calculate lengths, colours, images, transforms, and timing.

## B.1 Math and sizing

| Function | Use | Example |
|---|---|---|
| `calc()` | Mix units and operations. | `calc(100% - 2rem)` |
| `min()` | Smaller value. | `min(100%, 70rem)` |
| `max()` | Larger value. | `max(1rem, 2vw)` |
| `clamp()` | Bound a preferred value. | `clamp(1rem, 2vw, 2rem)` |
| `round()` | Round to a step. | `round(up, 10.6px, 1px)` |
| `mod()` | Remainder with sign of divisor. | `mod(10, 3)` |
| `rem()` | Remainder with sign of dividend. | `rem(-10, 3)` |
| `abs()` | Absolute value. | `abs(-4px)` |
| `sign()` | -1, 0, or 1. | `sign(-4px)` |
| `pow()` | Power. | `pow(2, 3)` |
| `sqrt()` | Square root. | `sqrt(16)` |
| `hypot()` | Hypotenuse. | `hypot(3, 4)` |
| `log()`, `exp()` | Logarithms/exponentials. | `log(8, 2)` |
| `sin()`, `cos()`, `tan()` | Trigonometry. | `sin(45deg)` |
| `asin()`, `acos()`, `atan()`, `atan2()` | Inverse trig. | `atan2(1, 1)` |

## B.2 Colour

| Function | Use | Example |
|---|---|---|
| `rgb()` / `rgba()` | RGB colour with optional alpha. | `rgb(37 99 235 / 50%)` |
| `hsl()` / `hsla()` | Hue/saturation/lightness. | `hsl(217 91% 60%)` |
| `hwb()` | Hue/whiteness/blackness. | `hwb(217 15% 8%)` |
| `lab()`, `lch()` | Device-independent colour. | `lch(45% 70 260)` |
| `oklab()`, `oklch()` | Perceptually uniform colour. | `oklch(55% 0.18 260)` |
| `color()` | Wide-gamut colour space. | `color(display-p3 0.1 0.4 0.9)` |
| `color-mix()` | Mix two colours. | `color-mix(in oklab, navy 70%, white)` |
| `light-dark()` | Pick by colour scheme. | `light-dark(#111, #eee)` |
| `contrast-color()` | Max-contrast colour. | `contrast-color(navy)` |
| `device-cmyk()` | Print CMYK. | Advanced. |

## B.3 Images and gradients

| Function | Use |
|---|---|
| `linear-gradient()` | Linear colour transition. |
| `radial-gradient()` | Radial colour transition. |
| `conic-gradient()` | Colour wheel/pie. |
| `repeating-linear-gradient()` | Repeating stripes. |
| `repeating-radial-gradient()` | Repeating rings. |
| `repeating-conic-gradient()` | Repeating wheel. |
| `url()` | Reference an image/font/file. |
| `src()` | Font source in `@font-face`. |
| `format()` | Font format hint. |
| `local()` | Use a locally installed font. |
| `image-set()` | Resolution/format selection. |
| `cross-fade()` | Blend two images. |
| `element()` | Use another element as an image. | 
| `paint()` | Houdini paint worklet. |

## B.4 Transforms and filters

| Function | Use |
|---|---|
| `translate()`, `translateX()`, `translateY()`, `translateZ()`, `translate3d()` | Move. |
| `scale()`, `scaleX()`, `scaleY()`, `scaleZ()`, `scale3d()` | Scale. |
| `rotate()`, `rotateX()`, `rotateY()`, `rotateZ()`, `rotate3d()` | Rotate. |
| `skew()`, `skewX()`, `skewY()` | Skew. |
| `matrix()`, `matrix3d()` | Transform matrix. |
| `perspective()` | 3D perspective. |
| `blur()` | Blur. |
| `brightness()` | Brightness. |
| `contrast()` | Contrast. |
| `drop-shadow()` | Alpha-shaped shadow. |
| `grayscale()` | Desaturate. |
| `hue-rotate()` | Rotate hue. |
| `invert()` | Invert colours. |
| `opacity()` | Filter opacity. |
| `saturate()` | Saturate. |
| `sepia()` | Sepia tone. |

## B.5 Shapes, clipping and masks

| Function | Use | Example |
|---|---|---|
| `circle()` | Circular clip. | `circle(45%)` |
| `ellipse()` | Elliptical clip. | `ellipse(40% 30% at 50% 50%)` |
| `inset()` | Inset rectangle clip. | `inset(10px round 8px)` |
| `polygon()` | Polygon clip. | `polygon(50% 0, 100% 100%, 0 100%)` |
| `path()` | SVG path clip. | `path("M…")` |
| `rect()` | Rectangle clip. | `rect(0 100% 100% 0)` |
| `xywh()` | Rectangle by x/y/width/height. | `xywh(10px 10px 80% 80%)` |
| `shape()` | Responsive shape. | Modern. |

## B.6 Timing and animation

| Function | Use |
|---|---|
| `cubic-bezier(x1,y1,x2,y2)` | Custom easing curve. |
| `steps(n, end)` | Stepped animation. |
| `linear(...)` | Custom linear easing points. |

## B.7 Grid, counters and environment

| Function | Use |
|---|---|
| `repeat(n, track)` | Repeat grid tracks. |
| `minmax(min, max)` | Track size range. |
| `fit-content(limit)` | Content-sized capped track. |
| `counter(name)` | Show a counter. |
| `counters(name, sep)` | Nested counters. |
| `env(safe-area-inset-top)` | Device safe area. |
| `attr(data-x)` | Read an attribute value. |
| `var(--x, fallback)` | Custom property. |

> **Note —** not every function works in every property. `calc()` works in lengths, angles, times, and numbers; `rgb()` works in `<color>` slots; `url()` works in image/font slots. If a function is used in the wrong property, the declaration is invalid and ignored.

---

# Appendix C — Unit catalogue

| Unit | Type | Relative to |
|---|---|---|
| `px` | Absolute | CSS pixel (1/96 inch logical). |
| `in` | Absolute | 96px. |
| `cm` | Absolute | 96/2.54px. |
| `mm` | Absolute | 1/10 cm. |
| `Q` | Absolute | 1/40 cm. |
| `pt` | Absolute | 1/72 inch. |
| `pc` | Absolute | 12pt. |
| `em` | Font-relative | Parent in `font-size`; own size elsewhere. |
| `rem` | Font-relative | Root font size. |
| `ex` | Font-relative | x-height. |
| `ch` | Font-relative | Width of `0`. |
| `cap` | Font-relative | Cap height. |
| `ic` | Font-relative | Width of `水`. |
| `lh` | Font-relative | Line height. |
| `rlh` | Font-relative | Root line height. |
| `%` | Relative | Property-specific reference. |
| `vw` | Viewport | 1% viewport width. |
| `vh` | Viewport | 1% viewport height. |
| `vmin` | Viewport | 1% smaller dimension. |
| `vmax` | Viewport | 1% larger dimension. |
| `svw`, `svh` | Viewport | Small viewport. |
| `lvw`, `lvh` | Viewport | Large viewport. |
| `dvw`, `dvh` | Viewport | Dynamic viewport. |
| `cqw`, `cqh` | Container | 1% container width/height. |
| `cqi`, `cqb` | Container | 1% inline/block size. |
| `cqmin`, `cqmax` | Container | Smaller/larger container dimension. |
| `fr` | Layout | Fraction of remaining grid space. |
| `deg` | Angle | 1/360 turn. |
| `rad` | Angle | 1/2π turn. |
| `grad` | Angle | 1/400 turn. |
| `turn` | Angle | Full circle. |
| `s`, `ms` | Time | Seconds/milliseconds. |
| `dpi`, `dpcm`, `dppx`, `x` | Resolution | Dots per inch/cm, device pixels. |
| `Hz`, `kHz` | Frequency | — |

### Unit rules

- `0` needs no unit; every other length does.
- No space between number and unit.
- `line-height` prefers a unitless multiplier.
- `%` for vertical padding/margin is based on the container’s **width**, not height.
- `vw`/`vh` do not account for scrollbars in all browsers; `svh`/`dvh` are safer on mobile.

---

# Appendix D — At-rule and selector index

## D.1 At-rules

| At-rule | Purpose |
|---|---|
| `@charset` | Stylesheet encoding; first line. |
| `@import` | Import another stylesheet. |
| `@namespace` | XML namespace binding. |
| `@media` | Conditional rules by media/feature. |
| `@supports` | Feature detection. |
| `@font-face` | Define a custom font. |
| `@keyframes` | Define animation steps. |
| `@page` | Print page size/margins. |
| `@layer` | Cascade layer order. |
| `@container` | Container query. |
| `@property` | Typed custom property. |
| `@scope` | Scoped selectors. |
| `@starting-style` | Entry-transition start state. |
| `@counter-style` | Custom list markers. |
| `@font-feature-values` | Named OpenType feature sets. |
| `@view-transition` | Cross-document view transitions. |
| `@color-profile` | Colour profile. |
| `@position-try` | Anchor-position fallbacks. |

## D.2 Selectors

| Selector | Matches |
|---|---|
| `*` | Every element. |
| `type` | Elements of that type. |
| `.class` | Elements with the class. |
| `#id` | The element with the ID. |
| `[attr]` | Elements with the attribute. |
| `[attr="v"]` | Exact value. |
| `[attr^="v"]` | Starts with. |
| `[attr$="v"]` | Ends with. |
| `[attr*="v"]` | Contains. |
| `[attr~="v"]` | Word in a list. |
| `[attr\|="v"]` | Exact or prefix with `-`. |
| `A B` | Descendant. |
| `A > B` | Direct child. |
| `A + B` | Next sibling. |
| `A ~ B` | Following siblings. |
| `A \|\| B` | Column. |
| `A, B` | Group. |
| `&` | Nesting parent. |
| `:root` | Document root. |
| `:first-child`, `:last-child` | Position among element siblings. |
| `:nth-child()`, `:nth-of-type()` | Formula-based position. |
| `:is()`, `:where()`, `:not()`, `:has()` | Logical. |
| `:hover`, `:focus`, `:focus-visible`, `:active` | Interaction states. |
| `:checked`, `:disabled`, `:required`, `:valid`, `:invalid` | Form states. |
| `:target` | URL fragment target. |
| `::before`, `::after` | Generated content. |
| `::first-line`, `::first-letter` | Text fragments. |
| `::marker` | List marker. |
| `::selection` | Selected text. |
| `::placeholder` | Placeholder text. |
| `::backdrop` | Modal backdrop. |
| `::file-selector-button` | File input button. |

---

# Appendix E — Glossary

| Term | Meaning |
|---|---|
| **At-rule** | A CSS statement beginning with `@` that controls the stylesheet or applies rules conditionally. |
| **Cascade** | The algorithm that resolves conflicting declarations. |
| **Specificity** | A selector’s weight in the cascade, written `(IDs, classes, types)`. |
| **Inheritance** | The passing of some computed values from parent to child. |
| **Computed value** | The value after relative units and keywords are resolved, before layout. |
| **Used value** | The final value after layout. |
| **Box model** | Content, padding, border, margin. |
| **Border box** | The box including padding and border. |
| **Margin collapse** | Adjacent vertical margins merging into the larger one. |
| **Block formatting context** | An independent layout context that contains floats and stops margin collapse. |
| **Containing block** | The rectangle that percentages and positioned offsets refer to. |
| **Stacking context** | A local `z-index` ordering scope. |
| **Main axis** | The direction flex/grid items flow (flex). |
| **Cross axis** | Perpendicular to the main axis. |
| **Track** | A grid row or column. |
| **Explicit grid** | Tracks defined by `grid-template-*`. |
| **Implicit grid** | Tracks created automatically for placed items. |
| **Gutter** | The gap between tracks/columns. |
| **Viewport** | The visible area of the browser window. |
| **Container query** | A query against a component’s container size. |
| **Media query** | A query against the viewport/device. |
| **Custom property** | A `--name` value resolved by the cascade. |
| **Cascade layer** | A named group that orders rules before specificity. |
| **Logical property** | A direction-aware property (`margin-inline`). |
| **Pseudo-class** | A state/position selector (`:hover`). |
| **Pseudo-element** | A part of an element (`::before`). |
| **Transition** | Animation triggered by a property change. |
| **Keyframe animation** | A multi-step animation defined by `@keyframes`. |
| **Reflow** | Layout recalculation after a geometry change. |
| **Repaint** | Redrawing pixels without layout change. |
| **Progressive enhancement** | Build a working baseline, then add advanced features. |
| **Graceful degradation** | Build the full experience, then provide fallbacks. |

---

# Appendix F — Study map and next practice

## F.1 Where everything came from

| Course chapter | Guide pages | What this book covers |
|---|---|---|
| Chapter 5 — CSS syntax, selectors, cascade, visual properties | 15–17 | Chapters 1–5, 7, 12 |
| Chapter 6 — Box model, spacing, positioning | 18–20 | Chapters 6, 8 |
| Chapter 7 — States, layout, animations | 21–22 | Chapters 3, 9, 10, 13 |
| Chapter 12 — Solved HTML/CSS exercises | 35–47 | Chapters 17, 18 |
| Chapter 15 — Revision toolkit and corrections | 70–72 | Chapter 19, Appendix A |
| Practical CV build | — | Chapter 17, Chapter 16 |
| Reference sheets | — | Appendices A–E |

## F.2 The 30-day revision plan

| Days | Focus | Output |
|---|---|---|
| 1–3 | Chapters 1–5: syntax, cascade, selectors, units | Rewrite the specificity quiz from memory. |
| 4–6 | Chapter 6: box model, borders, overflow | Build three boxes with exact measured widths. |
| 7–9 | Chapter 8: positioning, stacking | Build a badge, a sticky header, a modal overlay. |
| 10–12 | Chapter 9: flexbox | Rebuild the navbar, card row, media object. |
| 13–15 | Chapter 10: grid | Build a page shell and a responsive gallery. |
| 16–18 | Chapter 11: responsive + container queries | Make the CV work at 320px and in a sidebar. |
| 19–21 | Chapters 12–14: type, motion, forms | Style a form with visible focus and validation. |
| 22–24 | Chapter 15: modern CSS | Convert the palette to `oklch()` and add dark mode. |
| 25–27 | Chapters 16–17: print + CV | Produce a one-page A4 PDF. |
| 28–30 | Chapter 19 + appendices | Take the mini quiz, then rebuild without notes. |

## F.3 Practice projects

1. **Personal CV** — the one we built. Extend it with a projects section, a dark theme, and print CSS.
2. **Pricing page** — three cards, flex or grid, hover states, a featured card.
3. **Dashboard shell** — fixed sidebar, sticky header, responsive grid, a data table.
4. **Photo gallery** — `repeat(auto-fit, minmax())`, `object-fit`, captions, a lightbox with `:target` or a dialog.
5. **Article page** — typographic scale, measure, blockquotes, figures, a table of contents with sticky positioning.
6. **Form** — labels, validation states, custom checkbox, focus-visible, error messages.
7. **Landing page** — hero with gradient overlay, features grid, testimonial cards, footer.
8. **Print one-pager** — an A4 document with `@page`, `break-inside`, and print-only rules.

## F.4 Final checklist before an exam

- Can you explain the cascade in four steps?
- Can you compute specificity for any selector?
- Can you calculate a border-box width under both `box-sizing` values?
- Can you explain `absolute` versus `relative` versus `fixed` versus `sticky`?
- Can you build a two-column layout with flex and with grid?
- Can you explain `em` versus `rem` with numbers?
- Can you explain `cover` versus `contain`?
- Can you explain the `animation` shorthand order?
- Can you write a media query and a container query?
- Can you write print CSS for an A4 page?
- Can you debug a rule that “does not work” in ten steps?

If you can do those ten things, you know the CSS we studied — not just the syntax, but how it behaves.

---

*End of companion. Built from the Web Development course notes, the Chapter 5–7 study packs, the CSS reference sheet, and the CV project. Type the examples, break them, and fix them — that is where the knowledge sticks.*
