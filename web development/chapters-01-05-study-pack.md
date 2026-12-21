# Chapters 1–5 Study Pack

Lessons → exercises → quiz. Answers are hidden at the bottom of each section. Study order: read a lesson, do the exercises, then take the quiz **without opening the answers**.

---

# PART A — LESSONS

## Chapter 1 — How the web works

**The three layers**
- **HTML** describes *what* the page contains (structure).
- **CSS** describes *how* it looks and where it appears.
- **JavaScript** calculates, reacts to events, and changes the page.
- Front-end = browser side. Back-end = server logic and data. A front-end can be interactive without a back-end (the calculators in the guide run entirely in the browser).

**A visit, step by step**
1. You enter a URL.
2. DNS resolves the hostname to an IP address.
3. Browser sends an HTTP request.
4. Server replies with status + content.
5. Browser parses the HTML, then requests referenced CSS, JS and images.
→ One page usually needs **several requests**.

**Browser extras:** caching (avoid repeat downloads), cookies, site data, security checks, extensions.
A **cookie** is a small value exchanged with the server. A session typically stores only an identifier in a cookie while the server keeps the session data. Don't put passwords in ordinary cookies.

**Vocabulary**
- **Protocol** = communication rules. **IP** identifies network interfaces for routing. **DNS** maps hostnames to addresses. **HTTP** = request/response for resources. **HTTPS** = HTTP protected by TLS.

**URL anatomy**
```
https://example.com:443/courses/web.html?chapter=2#links
  scheme   hostname  port  path            query      fragment
```
The fragment identifies a position inside the document and is **not sent to the server**. Multiple query parameters are separated by `&`.

**Static vs dynamic**
- Static = served as stored; change the file to change the page.
- Dynamic = built during a request, possibly from a database.
- A `.html` extension does **not** prove a page is static.

**Hypertext / hypermedia:** links let the reader choose the path — non-linear navigation. Hypermedia extends this to images, audio and video.

**History:** early 1990s → HTML 2.0 (1995) → 3.2/4.0 (1997) → 4.01 (1999) → HTML5 (2014) → Living Standard today. Don't use obsolete tags just because old slides show them. HTML = markup, CSS = style language, JavaScript = programming language.

---

## Chapter 2 — HTML foundations, text, links, lists

**Document structure**
- `<!DOCTYPE html>` asks for standards mode. It is a **declaration**, not an element with a closing tag.
- `<html>` contains `<head>` (metadata, title, stylesheets) and `<body>` (visible content).
- An element = opening tag + content + closing tag. Attributes live in the opening tag.
- Nest correctly: last opened → first closed. `<strong><em>Hello</em></strong>` ✅
- **Void elements** have no closing tag: `br`, `hr`, `img`, `input`, `meta`, `link`. A trailing slash (`<br />`) is tolerated but meaningless. Never write `</br>`.
- HTML tag names are case-insensitive but lowercase is convention. JavaScript names **are** case-sensitive.

**Headings and text**
- `h1`→`h6` express hierarchy by **meaning**, not size. Pick a heading for structure, change size with CSS.
- Ordinary spaces and source line breaks collapse to one space. `<br>` forces a break; `<hr>` is a thematic break; `<pre>` preserves whitespace and uses monospace (often paired with `<code>`).
- Don't use stacks of `<br>` for layout — that's CSS.

**Meaningful inline elements**
`strong` (importance) vs `b` (attention); `em` (stress) vs `i` (alternate voice/technical term); `mark` (relevant text); `small` (small print); `del`/`ins` (edits); `s` (no longer accurate); `u` (annotation); `sub`/`sup`; `abbr title`; `q` (browsers add quotes); `var`, `kbd`, `code`, `samp`.

**Entities:** `&lt;` `<`, `&gt;` `>`, `&amp;` `&`, `&copy;` ©, `&nbsp;` non-breaking space.

**Links**
```html
<a href="https://example.com">External</a>
<a href="about.html">Sibling file</a>
<a href="images/logo.png">Child folder</a>
<a href="../index.html">Parent folder</a>
<a href="/contact">From the site root</a>
<a href="#contact">Bookmark</a>      <h2 id="contact">Contact</h2>
<a href="mailto:info@example.com">Email</a>
<a href="tel:+9611234567">Call</a>
<a href="notes.pdf" download>Download</a>
```
- `href="google.com"` is a **relative path**, not an external site.
- `target`: `_self`, `_blank`, `_parent`, `_top`. With `_blank`, add `rel="noopener"`.
- `title`, `hreflang`, `type`, `download` are supplementary.
- `javascript:` links appear in old code — for actions use a `<button>` + event listener.
- Bookmark `href="#x"` and `id="x"` must match exactly.

**Lists**
- `<ol type="1|a|A|i|I" start="3">` communicates sequence; `<li value="7">` restarts numbering from that item.
- `<ul>` = unordered collection. Use CSS `list-style-type` for bullets.
- A nested list belongs **inside** its parent `<li>`, not beside it as a sibling of `<ul>`.
- `<dl>/<dt>/<dd>` = definition list, for definitions rather than steps.

---

## Chapter 3 — Tables, images and image maps

**Table grid**
```html
<table>
  <caption>Marks</caption>
  <thead><tr><th scope="col">Student</th><th scope="col">Mark</th></tr></thead>
  <tbody>
    <tr><th scope="row">Ali</th><td>85</td></tr>
  </tbody>
  <tfoot><tr><th scope="row">Average</th><td>85</td></tr></tfoot>
</table>
```
- Use tables for **data with rows and columns**, never for layout.
- `<caption>` must be the first child. `<colgroup>` goes after the caption, before row groups; it holds `<col>` elements. `col span="2"` describes two columns — it does **not** merge cells.
- `scope="col"` / `scope="row"` tell assistive tech what each header labels.

**colspan / rowspan**
- `colspan="2"` = occupy two slots in the same row.
- `rowspan="2"` = occupy the same slot across two rows.
- When writing the next row, **do not add a cell for an occupied slot**. Count logical slots, not `<td>` tags.

**Appearance (use CSS, not old attributes)**
Old: `border`, `cellpadding`, `cellspacing`, `width`, `align`, `bgcolor`.
New: `border-collapse`, `border-spacing`, `caption-side`, `empty-cells`, `table-layout: fixed|auto`, `text-align`, `vertical-align`.
With `border-collapse: separate`, `border-spacing` controls gaps; with `collapse`, borders merge and `border-spacing` has no effect.

**Images**
- `src` = source, `alt` = text alternative. Informative images need a useful `alt`; decorative ones use `alt=""`.
- HTML `width="300"` is a number of CSS pixels. CSS `width:300px` includes units.
- `title` is optional extra info, **not** a replacement for `alt`.
- JPEG = photos (no transparency); PNG = transparency/lossless; GIF = simple animation; SVG = scalable vector.
- `img { max-width:100%; height:auto; }` prevents overflow while preserving aspect ratio. `width:100%` can enlarge a small image. If you force both dimensions, use `object-fit` to control cropping.

**Image maps**
```html
<img src="campus.png" alt="Campus plan" usemap="#campus">
<map name="campus">
  <area shape="rect"   coords="20,30,180,120" href="library.html" alt="Library">
  <area shape="circle" coords="300,150,40"   href="lab.html" alt="Laboratory">
  <area shape="poly"   coords="400,50,500,50,450,130" href="hall.html" alt="Main hall">
</map>
```
`rect` = x1,y1,x2,y2; `circle` = center x,y,radius; `poly` = vertex pairs. Coordinates start at the image's upper-left corner. Hard-coded coordinates don't scale if the image is resized.

---

## Chapter 4 — Multimedia, semantic layout, forms, metadata

**Media**
- `<video>`/`<audio>` with `<source src type>`; the browser picks a playable candidate. Support depends on container **and codec**, not just the extension.
- Boolean attributes: `controls`, `loop`, `muted`, `autoplay`. `controls="false"` **still enables controls** — remove the attribute to turn it off. `poster` supplies the preview image. Autoplay may be blocked.

**Semantic layout**
- `div` = generic block, `span` = generic inline.
- `section` (thematic group, usually with heading), `article` (stands alone), `nav` (major links), `main` (one per page), `aside` (complementary), `header`, `footer`.
- Semantic names do **not** create columns — CSS still does layout.
- `id` = one unique identity; `class` = reusable category, several classes allowed. `data-*` exposes `dataset`. `hidden`, `tabindex="0"`, ARIA when needed — prefer native elements first.
- `<iframe>` embeds a document: `src`, `width`, `height`, `title`, `loading="lazy"`, `allowfullscreen`, `sandbox`. External sites may forbid embedding; `frameborder` is obsolete.

**Forms**
- `action` + `method`. **GET** puts values in the URL (good for search); **POST** puts them in the request body. POST does **not** encrypt — HTTPS does. A password input only hides what's displayed.
- A control's **`name` becomes the submitted key**; `id` connects labels and JS. Controls without `name` and disabled controls are excluded. Radios share a `name` and only the selected one is submitted. Unchecked checkboxes are not submitted.
- Types: `text`, `password`, `email`, `number`, `radio`, `checkbox`, `textarea`, `select`/`optgroup`/`option`, `file` (needs POST + `enctype="multipart/form-data"`), `range`, `color`, `date`, `time`.
- `required`, `minlength`, `maxlength`, `pattern`, `readonly` (kept in submission) vs `disabled` (excluded). `placeholder` is a hint, not a label.
- Button types: `submit`, `button` (script only), `reset` (restores defaults, not necessarily empty). Specify the type explicitly inside a form.

**Metadata**
`<meta charset="UTF-8">` matters for accents, Arabic and ordinary text. `description`, `author`, `keywords` (historical, no ranking guarantee), `viewport`. `http-equiv="refresh"` content `"30"` refreshes after 30s; `"4;url=next.html"` redirects.

---

## Chapter 5 — CSS syntax, selectors, cascade, visual properties

Full version: `chapter-05-css-basics.md`. Key points:
- Rule = `selector { property: value; }`; invalid declarations are ignored; comments are `/* */`.
- Ways to add CSS: inline `style=""`, internal `<style>` in head, external `<link rel="stylesheet">`, `@import` at the top of CSS (never raw in head).
- `section p` = descendant, `section > p` = direct child, `section, p` = two selectors, `[required]` = presence, `input[type="text"]` = value.
- **"inline > internal > external" is wrong.** Specificity first (ID > class/attribute/pseudo-class > type/pseudo-element), then source order. Author `!important` beats ordinary inline.
- Inherited: `color`, `font-family`. Not inherited: borders, margins, padding. A direct rule beats inheritance even from a parent with an ID selector.
- `px` ≠ physical pixel; `1in=96px`, `1pt=1/72in`, `1pc=12pt`. `rem` = root font size, `em` = parent for `font-size` but own font size elsewhere, `vw/vh` = 1% of viewport, `ch`, `ex`, unitless `0`, `line-height:1.6`.
- Colours: named, hex, `rgb()`, `hsl()`, `rgba(...,alpha)`. `opacity` fades the element **and** contents; a translucent background affects only the painted background.
- `background-size: cover` crops to fill; `contain` shows the whole image. Shorthand: `background: #eef url(x.jpg) no-repeat center / cover;` (slash separates position and size).
- `font` shorthand requires **size + family**: `body { font: 16px/1.6 Arial, sans-serif; }`. `text-transform` changes display, not source. `text-align:center` centers inline content, not the container. `text-shadow` needs horizontal + vertical offsets.
- Link order `:link :visited :hover :active` at equal specificity; add `:focus-visible`.

---

# PART B — EXERCISES (do these before the quiz)

**E1 (Ch1).** A page has one HTML file, one CSS file, one JS file and two images. How many HTTP requests is that in total (including the HTML document)? Describe the order of steps before the first request.

**E2 (Ch2).** Write a small page with: one `h1`, one `<ul>` containing an `<li>` with a nested `<ul>`, a link that jumps to a `<section id="contact">`, a `mailto:` link, and text that displays `<h1>` literally using an entity.

**E3 (Ch2).** Explain why `<br />` is accepted but `</br>` is wrong, and why `href="google.com"` doesn't open Google.

**E4 (Ch2).** What markers does this produce, in order?
```html
<ol type="I" start="3"><li>HTML</li><li value="7">CSS</li><li>JS</li></ol>
```

**E5 (Ch3).** Build a 3-column table where the first cell spans two rows. How many `<td>/<th>` cells must you write in the second row, and how many column slots does it occupy?

**E6 (Ch3).** Write an image map for a 600×400 image with one rectangle (20,30 to 180,120), one circle (center 300,150 radius 40), and one triangle polygon (400,50 → 500,50 → 450,130). Give each a meaningful `alt`.

**E7 (Ch4).** A form has: `<input name="a">`, `<input name="b" disabled>`, `<input type="radio" name="c" value="x">`, `<input type="radio" name="c" value="y" checked>`, `<input type="checkbox" name="d">` (unchecked), `<input id="e">` (no name). Which keys/values are submitted? Does `id="e"` help?

**E8 (Ch4).** Why doesn't `controls="false"` disable video controls? How do you actually disable them? Is POST secure?

**E9 (Ch5).** For the HTML below, say exactly what each selector matches:
```html
<section class="card"><p class="note">A</p><div><p class="note">B</p></div></section><p class="note">C</p>
```
Selectors: `section p`, `section > p`, `.note`, `body > p`, `section, p`.

**E10 (Ch5).** Root `font-size:16px`, parent `.box` `font-size:20px`, child `font-size:1.2rem; padding:2em`. Compute both in pixels. Then set the root to 20px and recompute.

<details>
<summary>Exercise answers</summary>

**E1** 5 requests (1 HTML + 1 CSS + 1 JS + 2 images). Before the first request: enter URL → DNS resolves hostname → browser sends HTTP request → server replies → browser parses HTML and discovers the other four resources.

**E2**
```html
<h1>My profile</h1>
<ul>
  <li>Subjects
    <ul><li>HTML</li><li>CSS</li></ul>
  </li>
</ul>
<p><a href="#contact">Contact</a></p>
<section id="contact"><h2>Contact</h2></section>
<p>To write a heading, use &lt;h1&gt;Title&lt;/h1&gt;.</p>
<p><a href="mailto:me@example.com">Email me</a></p>
```
The inner `<ul>` must be inside the parent `<li>`.

**E3** `br` is a void element — it has no content, so no end tag. The optional slash is tolerated in HTML but doesn't make it XML self-closing. `href="google.com"` is a relative path from the current document; an external URL needs a scheme, e.g. `https://google.com`.

**E4** `III`, `VII`, `VIII`. `type="I"` = uppercase Roman, `start="3"` begins at III, `li value="7"` restarts at VII, then the following item is VIII.

**E5** Two cells written in the second row, three occupied column slots. The `rowspan="2"` cell continues from the first row:
```html
<tr><td rowspan="2">Ali</td><td>HTML</td><td>80</td></tr>
<tr><td>CSS</td><td>90</td></tr>
```

**E6**
```html
<img src="campus.png" width="600" height="400" alt="Campus plan" usemap="#campus">
<map name="campus">
  <area shape="rect" coords="20,30,180,120" href="library.html" alt="Library">
  <area shape="circle" coords="300,150,40" href="lab.html" alt="Laboratory">
  <area shape="poly" coords="400,50,500,50,450,130" href="hall.html" alt="Main hall">
</map>
```
`usemap="#campus"` and `<map name="campus">` must match exactly. Coordinates are measured from the upper-left corner.

**E7** Submitted: `a` (whatever typed), `c=y` (only the checked radio), and **no `d`** because an unchecked checkbox is not submitted. `b` is excluded because it is disabled. `e` is excluded because it has no `name`; its `id` only helps labels/JS/CSS, not submission.

**E8** `controls` is a Boolean attribute — presence means true, so `controls="false"` still enables controls. Remove the attribute entirely to hide them. POST only changes where data is sent; HTTPS provides encryption. A password field only masks display.

**E9** `section p` → A and B. `section > p` → A only. `.note` → A, B, C. `body > p` → C only. `section, p` → the section plus A, B, C.

**E10** Root 16px: `1.2rem` = 19.2px; `padding:2em` = 2 × element's own font size = 38.4px. Root 20px: `1.2rem` = 24px; `padding` = 48px.

</details>

---

# PART C — QUIZ (10 questions, answers hidden)

1. Name the three front-end layers and the job of each.
2. In `https://example.com:443/courses/web.html?chapter=2#links`, name the five parts and say which one is **not** sent to the server.
3. Where does session data usually live, and what is typically stored in the cookie? Should a password be stored in an ordinary cookie?
4. List five void elements. Why is `</br>` invalid?
5. You are in `index.html`. Write the `href` for a file in `images/`, one in the parent folder, and one from the site root.
6. What are the three markers produced by `<ol type="I" start="3">` with `<li value="7">` on the second item?
7. `colspan` vs `rowspan` — and in a 3-column table with `rowspan="2"` on the first cell, how many cells do you write in the second row?
8. What does `controls="false"` do on a `<video>`? What does POST guarantee about security?
9. In a form, what is the difference between `name` and `id`? Which is submitted? Which controls are excluded?
10. With `p{color:black} .note{color:blue} #special{color:red}` and `<p id="special" class="note">Hi</p>`: what colour? Then with inline `style="color:green"`? Then with `.note{color:purple !important}`?

<details>
<summary>Quiz answers</summary>

1. HTML = structure/content. CSS = presentation/layout. JavaScript = behaviour, calculation and DOM changes.
2. Scheme `https`, hostname `example.com`, port `443`, path `/courses/web.html`, query `chapter=2`, fragment `links`. The **fragment** is not sent to the server.
3. The server keeps session data; the cookie normally holds an identifier. No — passwords should not be stored in ordinary cookies.
4. `br`, `hr`, `img`, `input`, `meta`, `link` — any five. They have no content, so they have no end tag; `<br />` is tolerated but the slash is meaningless in HTML.
5. `images/logo.png`; `../index.html`; `/contact`.
6. `III`, `VII`, `VIII`.
7. `colspan` merges across columns in one row; `rowspan` spans rows in one column. Row 2: **two** written cells, three occupied slots.
8. It still enables controls (Boolean attribute). POST sends data in the request body; it guarantees no encryption — HTTPS does that.
9. `name` is the submitted key; `id` is the unique handle for labels, JS, CSS and fragments. Excluded: controls without `name`, disabled controls, and unchecked checkboxes (unselected radios too).
10. Red (ID beats class beats type). Inline green beats ordinary stylesheet rules. Author `!important` purple beats the ordinary inline declaration.

</details>

---

## Score guide

- 9–10 correct → move on to Chapter 6.
- 6–8 → redo the missed exercises, then retake the quiz.
- Below 6 → reread the missed lesson section and ask me to explain it.
