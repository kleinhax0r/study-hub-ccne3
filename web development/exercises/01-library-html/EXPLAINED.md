# Every element and attribute in `index.html`, explained

> HTML has **no commands**. It has **elements** (a start tag, content, an end tag) and
> **attributes** (name/value pairs on the start tag). This file walks through the solution
> top to bottom and explains every tag, every attribute, and why it is there.

Line numbers refer to [`index.html`](./index.html).

---

## 0. The four ideas you need first

| Idea | Meaning |
|---|---|
| **Element** | `<p>Hello</p>` — start tag + content + end tag. |
| **Void element** | Cannot have content, so no end tag: `<meta>`, `<img>`, `<br>`, `<input>`, `<source>`, `<track>`, `<hr>`, `<link>`. |
| **Attribute** | A setting on the start tag: `src="photo.jpg"`. Some are mandatory (`alt` on `img`), most are optional. |
| **Boolean attribute** | Presence means true; the value is irrelevant. `required`, `checked`, `controls`, `default`, `disabled`. `required=""` and `required="required"` mean the same as `required`. |

---

## 1. Document skeleton — lines 1–9

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="...">
  <title>...</title>
</head>
<body>
```

| Item | What it does |
|---|---|
| `<!DOCTYPE html>` | Not an element. Tells the browser "use modern standards mode", not the 1990s quirks mode. Always first. |
| `<html lang="en">` | Root element. `lang` tells screen readers which voice/pronunciation rules to use, and browsers how to hyphenate and spell-check. |
| `<head>` | Container for information **about** the page — nothing in here is displayed. |
| `<meta charset="utf-8">` | Character encoding. Without it, `—`, `é`, `…` can render as garbage. Must be in the first 1024 bytes. |
| `<meta name="viewport" content="...">` | Mobile rendering. `width=device-width` says "match the phone's width"; `initial-scale=1` says "don't zoom out". Without this, phones render at ~980 px wide and shrink the page. |
| `<meta name="description" content="...">` | The grey summary Google/Bing show under your title. Not a ranking factor by itself, but it affects click-through. |
| `<title>` | Browser tab text, bookmark name, search-result headline. `&amp;` is the escape for `&` — a bare `&` can start an entity. |
| `<body>` | Everything the user sees. |

---

## 2. Skip link, header, nav — lines 11–26

```html
<a href="#main-content">Skip to content</a>
<header id="home"> ... <nav aria-label="Main"> <ul> <li><a href="#..."> ... </nav> </header>
```

| Item | What it does |
|---|---|
| `<a href="...">` | Anchor = hyperlink. `href` is the destination. |
| `href="#main-content"` | **Fragment link**: scrolls to the element whose `id` is `main-content`. Used here as a skip link — first focusable thing on the page, so keyboard users can jump past the menu. |
| `<header>` | Introductory block for the page (or a section). When it is a direct child of `<body>` it becomes the `banner` landmark, which screen readers can jump to. |
| `<h1>` | The one top-level heading. Exactly one per page. |
| `<p>` | Paragraph. |
| `<nav>` | Marks a block of **major** navigation links. Do not wrap every random link in one. |
| `aria-label="Main"` | Gives the landmark an accessible name. With two or more `<nav>`s, a screen reader announces "Main navigation" vs "Footer navigation". |
| `<ul>` / `<li>` | Unordered list / list item. Screen readers announce "list, 4 items", which is why the standard nav pattern is a list of links. |
| `id="home"` | A unique name for that element. Targets: fragment links, `label for`, CSS `#home`, and JS `getElementById`. |

---

## 3. Main and article — lines 28–58

| Item | What it does |
|---|---|
| `<main id="main-content">` | The page's unique main content. Only **one** per page. This is the skip link's target and the `main` landmark. |
| `<article id="about">` | Self-contained content that would still make sense on its own (a blog post, a news story). |
| `<h2>` | Heading level 2 — child of the page's `h1`. Levels must not be skipped. |
| `<time datetime="2019-03-02">March 2019</time>` | Visible text + machine-readable `datetime` in ISO 8601. Search engines, calendars, and screen readers can parse the date even though the human sees "March 2019". |
| `<abbr title="International Standard Book Number">ISBN</abbr>` | Abbreviation. `title` is the expansion, shown on hover and announced by assistive tech. |
| `<mark>` | Highlights text as *relevant to the current context* (like a search hit), not just "yellow". |
| `<figure>` | A self-contained illustration, diagram, code block, or quote, optionally with a caption. |
| `<img src alt width height loading>` | Embeds a bitmap image. **Void element.** |
| `src` | Image URL. |
| `alt` | Alternative text. Required. Describe the *content/purpose*, not "image of". Use `alt=""` for purely decorative images so screen readers skip them. |
| `width` / `height` | Intrinsic size in pixels. Browsers reserve the space before the image loads, preventing layout shift (CLS). |
| `loading="lazy"` | Not boolean — values are `eager` (default) and `lazy`. Defers offscreen images until the user scrolls near them. |
| `<figcaption>` | The figure's caption. Must be the first or last child of `<figure>`. |
| `<blockquote cite="...">` | Block-level quotation. `cite` is the **URL of the source** — metadata only, browsers never display it. |
| `<cite>` | The title of a work being referenced. Placed after the quote here so the attribution is not part of the quoted text (that is the accessible pattern). |

---

## 4. Catalogue section — lines 60–85

| Item | What it does |
|---|---|
| `<section id="catalogue">` | A thematic grouping of content that normally starts with a heading. Unlike `<div>`, it means something. |
| `<ul>` inside `<li>` | Nested list. The inner `<ul>` must live **inside** an `<li>`, not next to it. Valid and announced as a sub-list. |
| `<h3>` | Level 3, under the section's `h2`. |
| `<dl>` | Description list: pairs of term + description. Used for glossaries, FAQs, metadata. |
| `<dt>` | Description term. One term can have several `<dd>`s. |
| `<dd>` | Description/definition of the preceding term. |

---

## 5. Opening-hours table — lines 87–113

| Item | What it does |
|---|---|
| `<table>` | Tabular **data** (rows and columns of related values). Never use it for page layout. |
| `<caption>` | The table's title. Must be the first child. Screen readers announce it before reading cells. |
| `<thead>` | Header rows, repeated if a long table splits across printed pages. |
| `<tbody>` | Body rows. Browsers insert it implicitly, but writing it makes structure explicit and lets you style/group it. |
| `<tr>` | Table row. |
| `<th scope="col">Day</th>` | Header **cell**. `scope="col"` says "I label the cells below me in this column". |
| `<th scope="row">Monday</th>` | Row header: "I label the cells to my right". This is what makes the table navigable by screen reader instead of just a wall of numbers. |
| `<td>09:00</td>` | Data cell. |
| `colspan="2"` | Merge this cell across 2 columns ("Closed" spans Opens + Closes). `rowspan` does the same vertically. |

---

## 6. Events — lines 115–133

| Item | What it does |
|---|---|
| `<details>` | Native collapsible widget. Closed by default; add `open` to start expanded. Works with **zero JavaScript**. |
| `<summary>` | The always-visible clickable label of a `<details>`. Must be its first child. |

---

## 7. Media — lines 135–174

| Item | What it does |
|---|---|
| `<video controls width poster>` | Video player. `controls` (boolean) shows play/pause/volume/timeline; `poster` is the still frame shown before playback. |
| `<source src type>` | Candidate media file. The browser plays the first `type` it supports — that is how you serve `.webm` to Chrome and `.mp4` to Safari. |
| `<track kind src srclang label default>` | Text track for the video. `kind="captions"` (includes sound effects), `src` is the `.vtt` file, `srclang`/`label` describe the language, `default` turns it on automatically. |
| Content inside `<video>` | Fallback for browsers that cannot play it. |
| `<picture>` | Container that lets you choose different images per screen size or format. |
| `<source media srcset>` | `media="(min-width: 700px)"` = only use this file on wide screens. `srcset` can also offer 1x/2x resolutions. |
| `<img>` inside `<picture>` | Mandatory fallback and the element that carries `alt`. Everything before it is a suggestion; this is what shows if none match. |
| `<label for="shelf">` | Text label tied to the control with `id="shelf"`. Clicking the label focuses the control, and screen readers read it. |
| `<progress max value>` | Task completion, e.g. "72 of 100". Omit `value` for an indeterminate spinner-style bar. |
| `<meter min max low high optimum value>` | A measurement inside a known range. The browser colours it green/amber/red based on `low`, `high`, and `optimum`. |
| `<svg xmlns viewBox width height role aria-labelledby>` | Inline vector graphic. `xmlns` is the SVG namespace (required in XML, harmless in HTML). `viewBox="0 0 120 60"` defines an internal coordinate system that scales. |
| `role="img"` + `aria-labelledby` | Treats the whole SVG as one image and names it from the element whose `id` is `book-icon-title`. Without this, screen readers may read each shape. |
| `<title>` (inside `<svg>`) | The SVG's accessible name — not the page title. |
| `<rect x y width height fill stroke stroke-width>` | Rectangle: position, size, fill colour, outline colour, outline thickness. |
| `<line x1 y1 x2 y2>` | Line from point (x1,y1) to (x2,y2). |

---

## 8. Membership form — lines 176–273

### The form element

| Item | What it does |
|---|---|
| `<form action="#" method="post">` | Groups controls and submits them. `action` is the URL that receives the data; `#` means "same page" (a placeholder for this exercise). `method="post"` sends data in the request body — use it for anything that changes state or contains private data. `method="get"` puts data in the URL (good for searches, bad for passwords). |
| `<fieldset>` | Groups related controls with a visual border. Nested fieldsets are allowed (used for the radio group). |
| `<legend>` | Names the fieldset. Screen readers announce it each time focus enters the group. |

### Inputs and their attributes

| Item | What it does |
|---|---|
| `<input type="text">` | Single-line text. |
| `id` | Unique page-wide name. The `label for` must match it exactly. |
| `name` | The **key sent to the server** (`name=Ada`). No `name` = the value is never submitted. `id` and `name` are separate things and often differ. |
| `autocomplete="name"` / `"email"` / `"tel"` | Hints that let browsers autofill correctly instead of guessing. |
| `placeholder` | Grey example text inside an empty field. **Not** a label — it disappears on typing and is not reliably announced. |
| `required` (boolean) | The form will not submit until this field is valid. |
| `type="email"` | Built-in format check + email keyboard on phones. |
| `type="tel"` | No validation (phone formats vary) but brings up the numeric keypad. |
| `pattern="[0-9+() -]{7,}"` | Regular expression the **entire** value must match. Here: at least 7 characters chosen from digits, `+`, parentheses, space, hyphen. |
| `type="date"` | Date picker. |
| `min="1900-01-01"` / `max="2026-12-31"` | Allowed range. On numbers these are values; on dates they are ISO dates. |
| `type="number"` | Numeric field with steppers. |
| `min="1" max="20" step="1"` | Lower bound, upper bound, increment. |
| `value="4"` | Initial/current value. |
| `list="branch-list"` | Attaches the suggestions from the `<datalist>` with that `id`. |
| `<datalist>` / `<option value="...">` | Suggestion menu. Unlike `<select>`, the user can type something not in the list. |
| `<select>` | Dropdown. |
| `<optgroup label="Fiction">` | Groups options under a non-selectable heading. |
| `<option value="">Choose one…</option>` | `value` is what gets submitted; the text is what the user sees. An empty value acts as "nothing chosen". |
| `type="radio"` | One-of-many. **All radios in a group share the same `name`** — that is what makes them mutually exclusive. |
| `value="email"` | The value submitted if this radio is chosen (radios have no typed text). |
| `checked` (boolean) | Pre-selected. On radios, only one can be checked. |
| `type="checkbox"` | Independent on/off. `required` on a checkbox means it must be ticked (used for the rules agreement). |
| `<textarea rows="4" cols="40">` | Multi-line text. **Its value is the text between the tags**, not a `value` attribute. `rows`/`cols` are visual hints, not limits. |
| `<button type="submit">` | Sends the form. Inside a form the default type is `submit`, but writing it explicitly prevents surprises. `type="button"` would do nothing without JavaScript. |
| `<dialog>` | Native dialog box. Hidden until it has the `open` attribute or something calls `show()` / `showModal()`. |

---

## 9. Footer — lines 276–284

| Item | What it does |
|---|---|
| `<footer>` | Footer for the page or section. Direct child of `<body>` = `contentinfo` landmark. |
| `<strong>` | Strong importance (bold by default, but the meaning is emphasis, not styling). |
| `<address>` | Contact information for the nearest `<article>` or `<body>`. Correct place for email/phone/postal address. |
| `<br>` | Line break inside the address. Do not use it to create spacing — that is CSS. |
| `href="mailto:..."` | Opens the user's mail client. |
| `href="tel:..."` | Dials on phones; no spaces or symbols in the number part. |
| `<small>` | Fine print / side comments (copyright lines). |
| `&copy;` | HTML entity for ©. Entities exist because `<`, `>`, `&` have special meaning. |
| `<!-- ... -->` | HTML comment. Ignored by the browser; useful for notes like "media files are placeholders". |

---

## 10. Attribute quick-reference (all used in this file)

| Attribute | Applies to | Meaning |
|---|---|---|
| `lang` | `html` | Content language. |
| `charset` | `meta` | Character encoding. |
| `name` | `meta`, `input`, `select`, `textarea` | Metadata type (in `meta`) or the submitted field key (in forms). |
| `content` | `meta` | The metadata value. |
| `href` | `a` | Link destination (URL, `#fragment`, `mailto:`, `tel:`). |
| `id` | any | Unique page-wide identifier. |
| `aria-label` / `aria-labelledby` | any | Accessible name / name taken from another element's id. |
| `role` | any | ARIA role (here: `img` on the SVG). |
| `title` | any | Advisory/expansion text. |
| `datetime` | `time` | Machine-readable date/time. |
| `cite` | `blockquote` | URL of the quotation's source. |
| `src` | `img`, `video`, `source`, `track` | Resource URL. |
| `srcset` | `source`, `img` | Candidate image URLs (with density/width descriptors). |
| `media` | `source` | Media query that must match for this source to be used. |
| `alt` | `img` | Alternative text (mandatory). |
| `width` / `height` | `img`, `video`, `svg` | Size in pixels / viewBox units. |
| `loading` | `img` | `lazy` or `eager`. |
| `controls`, `poster` | `video` | Show player UI / preview image. |
| `kind`, `srclang`, `label`, `default` | `track` | Track type, language, menu name, enable by default. |
| `type` | `input`, `button`, `source` | Control behaviour / MIME type. |
| `scope` | `th` | Which cells this header labels (`col` / `row`). |
| `colspan` / `rowspan` | `td`, `th` | Merge cells horizontally / vertically. |
| `for` | `label` | The `id` of the control being labelled. |
| `max`, `min`, `step`, `value`, `low`, `high`, `optimum` | `input`, `progress`, `meter` | Ranges, defaults and thresholds. |
| `pattern` | `input` | Regex the whole value must match. |
| `placeholder` | `input`, `textarea` | Hint text. |
| `required`, `checked`, `default` | form controls | Boolean flags. |
| `autocomplete` | form controls | Autofill hint. |
| `list` | `input` | `id` of a `<datalist>`. |
| `action`, `method` | `form` | Where and how to submit. |
| `rows`, `cols` | `textarea` | Visible size hints. |
| `xmlns`, `viewBox` | `svg` | Namespace and internal coordinate system. |
| `x`, `y`, `x1`, `y1`, `x2`, `y2`, `fill`, `stroke`, `stroke-width` | SVG shapes | Geometry and paint. |

---

## 11. Five rules this file follows

1. **One `h1` per page**, headings never skip a level (`h1 → h2 → h3`).
2. **Every form control has a label** — via `label for="id"`.
3. **`alt` on every image**, describing purpose rather than appearance.
4. **Semantic element before `div`** — the file uses no `<div>` or `<span>` at all.
5. **Structure, not looks** — there is no CSS or JavaScript anywhere, only browser defaults.

---

## 12. What is deliberately missing

| Missing | Why |
|---|---|
| `<style>` / `style=""` / `<link rel="stylesheet">` | The exercise is HTML only; visuals are not the point. |
| `<script>` | No behaviour is needed. `<details>`, `<dialog>`, `<progress>`, and form validation all work natively. |
| `<div>` / `<span>` | Every slot in this page has a more meaningful element. |
| Real media files | `media/library-tour.mp4` / `.webm` / `.vtt` are named but not included. The markup is complete; drop your own files in to make it play. |
