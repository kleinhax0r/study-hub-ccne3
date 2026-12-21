# HTML Reference — Elements, Attributes, and What They Do

> **Important:** HTML is a *markup* language, not a programming language. It has **no functions**.
> What HTML "has" is **elements** (tags) that describe content, plus **attributes** that configure them.
> This file lists the HTML Living Standard elements and the attributes you'll actually use.

---

## 1. Document Structure

| Element | What it does |
|---|---|
| `<!DOCTYPE html>` | Declares the document as HTML5. Must be the first line. |
| `<html>` | Root element. `lang="en"` sets document language. |
| `<head>` | Holds metadata not shown in the page body. |
| `<body>` | Everything visible on the page. |
| `<title>` | Browser tab / bookmark / SEO title. |
| `<base href target>` | Sets base URL and default target for relative links. |
| `<link>` | Links external resources (CSS, icons, fonts, canonical URLs). |
| `<meta>` | Metadata: charset, viewport, description, Open Graph, etc. |
| `<style>` | Embeds CSS directly in the document. |
| `<script>` | Embeds or loads JavaScript (`defer`, `async`, `type="module"`). |
| `<noscript>` | Fallback content when JavaScript is disabled. |

## 2. Sectioning / Page Layout

| Element | What it does |
|---|---|
| `<header>` | Introductory content for the page or a section (logo, nav, headings). |
| `<nav>` | Block of navigation links. |
| `<main>` | The single main content area of the document. |
| `<section>` | Thematic grouping, usually with a heading. |
| `<article>` | Self-contained content (blog post, card, comment). |
| `<aside>` | Sidebar / tangentially related content. |
| `<footer>` | Footer for the page or a section. |
| `<address>` | Contact information for its nearest article/body. |
| `<h1>`–`<h6>` | Headings, levels 1 (most important) to 6. |
| `<hgroup>` | Groups a heading with its subtitle/tagline. |

## 3. Grouping Content

| Element | What it does |
|---|---|
| `<p>` | Paragraph. |
| `<div>` | Generic block container with no semantic meaning. |
| `<hr>` | Thematic break (horizontal rule). |
| `<pre>` | Preformatted text; preserves whitespace and line breaks. |
| `<blockquote cite>` | Long quotation from another source. |
| `<ol>` | Ordered (numbered) list. |
| `<ul>` | Unordered (bulleted) list. |
| `<menu>` | Toolbar / list of commands (behaves like `<ul>`). |
| `<li>` | List item for `ol`, `ul`, `menu`. |
| `<dl>` | Description list. |
| `<dt>` | Term in a description list. |
| `<dd>` | Description/definition of the preceding `<dt>`. |
| `<figure>` | Self-contained figure (image, code, diagram) with optional caption. |
| `<figcaption>` | Caption for a `<figure>`. |

## 4. Text-Level (Inline) Semantics

| Element | What it does |
|---|---|
| `<a href>` | Hyperlink. Also makes email (`mailto:`), phone (`tel:`), downloads. |
| `<em>` | Stress emphasis (usually italic). |
| `<strong>` | Strong importance (usually bold). |
| `<b>` | Stylistically offset text with no extra importance. |
| `<i>` | Alternate voice/idiomatic text (foreign words, technical terms). |
| `<u>` | Unarticulated annotation (spelling errors, proper nouns). |
| `<s>` | No longer accurate content (strikethrough). |
| `<small>` | Side comments, legal fine print. |
| `<mark>` | Highlighted / marked text for reference. |
| `<cite>` | Title of a creative work. |
| `<q cite>` | Short inline quotation (browser adds quotes). |
| `<dfn>` | Term being defined. |
| `<abbr title>` | Abbreviation or acronym with expansion. |
| `<code>` | Fragment of computer code. |
| `<var>` | Variable in math or programming. |
| `<samp>` | Sample output from a program. |
| `<kbd>` | User keyboard input. |
| `<sub>` / `<sup>` | Subscript / superscript. |
| `<time datetime>` | Machine-readable date/time. |
| `<data value>` | Machine-readable value paired with human text. |
| `<span>` | Generic inline container. |
| `<br>` | Line break. |
| `<wbr>` | Optional word-break opportunity. |
| `<bdi>` | Isolates text whose direction may differ (user names). |
| `<bdo dir>` | Overrides text direction. |
| `<ruby>` | Ruby annotation container (East Asian pronunciation). |
| `<rt>` | Ruby text (the pronunciation). |
| `<rp>` | Fallback parentheses for browsers without ruby. |
| `<ins cite datetime>` | Inserted content (tracked changes). |
| `<del cite datetime>` | Deleted content (tracked changes). |

## 5. Images & Embedded Content

| Element | What it does |
|---|---|
| `<img src alt width height loading>` | Embeds an image. `alt` is mandatory for accessibility. |
| `<picture>` | Container for responsive/art-directed images. |
| `<source srcset media type>` | Alternative source for `<picture>`, `<video>`, `<audio>`. |
| `<figure>` | Semantic wrapper for media + caption. |
| `<iframe src srcdoc sandbox allow>` | Embeds another HTML page. |
| `<embed src type>` | Embeds external content/plugin. |
| `<object data type>` | Embeds external resource (PDF, SVG, Flash historically). |
| `<param>` | Parameter for `<object>`. |
| `<video src controls poster>` | Video player. |
| `<audio src controls>` | Audio player. |
| `<track src kind srclang>` | Subtitles/captions/chapters for media. |
| `<map name>` | Image map container. |
| `<area shape coords href>` | Clickable region inside an image map. |
| `<canvas>` | Bitmap drawing surface driven by JS (`getContext('2d')`). |
| `<svg>` | Inline Scalable Vector Graphics. |
| `<math>` | Inline MathML. |

## 6. Tables

| Element | What it does |
|---|---|
| `<table>` | Table container. |
| `<caption>` | Table title/caption. |
| `<colgroup>` | Group of columns for styling. |
| `<col span>` | A single column definition. |
| `<thead>` | Header rows. |
| `<tbody>` | Body rows. |
| `<tfoot>` | Footer rows (totals). |
| `<tr>` | Table row. |
| `<th scope colspan rowspan>` | Header cell. |
| `<td colspan rowspan headers>` | Data cell. |

## 7. Forms

| Element | What it does |
|---|---|
| `<form action method enctype>` | Groups inputs and sends data to a server. |
| `<label for>` | Caption tied to a control (click-to-focus, accessibility). |
| `<input>` | The universal control — behaviour depends on `type` (see below). |
| `<button type>` | Clickable button (`submit`, `reset`, `button`). |
| `<select>` | Dropdown list. |
| `<option value>` | Item in a `select`/`datalist`. |
| `<optgroup label>` | Groups options. |
| `<datalist>` | Autocomplete suggestions for an input. |
| `<textarea rows cols>` | Multi-line text input. |
| `<output for>` | Result of a calculation. |
| `<progress value max>` | Task progress bar. |
| `<meter value min max>` | Scalar measurement (disk usage, score). |
| `<fieldset>` | Groups related controls. |
| `<legend>` | Title for a `fieldset`. |

### `<input type="...">` values

`text`, `password`, `email`, `url`, `tel`, `search`, `number`, `range`, `date`, `time`,
`datetime-local`, `month`, `week`, `color`, `checkbox`, `radio`, `file`, `hidden`,
`submit`, `reset`, `button`, `image`.

### Most-used input attributes

| Attribute | What it does |
|---|---|
| `name` | Key sent to the server. |
| `value` | Default/current value. |
| `placeholder` | Ghost hint text. |
| `required` | Must be filled before submit. |
| `disabled` / `readonly` | Not editable / not editable but submitted. |
| `min` `max` `step` | Range and increments (numbers, dates). |
| `minlength` `maxlength` | Text length limits. |
| `pattern` | Regex validation. |
| `multiple` | Allow many values/files/emails. |
| `accept` | File types for `type="file"`. |
| `checked` | Default state for checkbox/radio. |
| `autocomplete` | Browser autofill hints. |
| `list` | ID of a `<datalist>`. |
| `form` | Associates the control with a form elsewhere in the DOM. |
| `formaction` `formmethod` `formenctype` `formnovalidate` `formtarget` | Per-button form overrides. |

### Form attributes
`action`, `method` (`get`/`post`/`dialog`), `enctype` (`application/x-www-form-urlencoded`,
`multipart/form-data`, `text/plain`), `target`, `novalidate`, `autocomplete`, `name`, `rel`.

## 8. Interactive Elements

| Element | What it does |
|---|---|
| `<details open>` | Collapsible disclosure widget. |
| `<summary>` | Always-visible heading of a `<details>`. |
| `<dialog open>` | Modal or non-modal dialog (`showModal()`, `show()`, `close()`). |
| `<popover>` attribute | Native popover (with `popovertarget` on a button). |

## 9. Scripting & Templates

| Element | What it does |
|---|---|
| `<script>` | JavaScript: inline, external, `type="module"`, `defer`, `async`, `integrity`. |
| `<noscript>` | Content shown when scripting is off. |
| `<template>` | Inert HTML cloned later by JS (`content` fragment). |
| `<slot name>` | Insertion point inside a shadow DOM. |
| `<canvas>` | Scriptable drawing area. |

## 10. Web Components

| Concept | What it does |
|---|---|
| Custom elements | `class X extends HTMLElement` + `customElements.define('x-tag', X)`. |
| Shadow DOM | `element.attachShadow({mode:'open'})` for encapsulated markup/style. |
| `<template>` / `<slot>` | Reusable markup and content projection. |
| `:host`, `::slotted()` | CSS hooks into shadow trees. |

## 11. Global Attributes (usable on any element)

| Attribute | What it does |
|---|---|
| `id` | Unique identifier. |
| `class` | Space-separated styling hooks. |
| `style` | Inline CSS. |
| `title` | Tooltip / advisory info. |
| `lang` | Language of the content. |
| `dir` | Text direction: `ltr`, `rtl`, `auto`. |
| `hidden` | Hides the element (`hidden="until-found"` for searchable hidden). |
| `tabindex` | Keyboard focus order. |
| `accesskey` | Keyboard shortcut. |
| `contenteditable` | Makes content editable in the browser. |
| `draggable` / `dropzone` | Drag-and-drop participation. |
| `spellcheck` | Enable/disable spell checking. |
| `translate` | Whether to localize the text. |
| `autofocus` | Focus on page load. |
| `inert` | Disables interaction and removes from a11y tree. |
| `data-*` | Custom data attributes read via `dataset`. |
| `aria-*` | Accessibility semantics (`aria-label`, `aria-hidden`, ...). |
| `role` | ARIA role. |
| `is` | Upgrades a built-in element to a customized built-in element. |
| `popover` / `popovertarget` | Native popover control. |
| `nonce` | CSP allow-list token for scripts/styles. |

## 12. `<link rel="...">` values

`stylesheet`, `icon`, `apple-touch-icon`, `manifest`, `canonical`, `alternate`,
`preload`, `modulepreload`, `prefetch`, `preconnect`, `dns-prefetch`, `prerender`,
`author`, `license`, `help`, `search`, `next`, `prev`, `me`, `nofollow`, `noopener`,
`noreferrer`, `no-referrer`, `opener`.

## 13. `<meta>` patterns

```html
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="...">
<meta name="theme-color" content="#111">
<meta name="robots" content="index,follow">
<meta property="og:title" content="..."> <!-- Open Graph -->
<meta property="og:image" content="...">
<meta name="twitter:card" content="summary_large_image">
<meta http-equiv="refresh" content="5;url=/next">
```

## 14. Common ARIA roles

`banner`, `navigation`, `main`, `complementary`, `contentinfo`, `search`, `form`,
`region`, `article`, `heading`, `list`, `listitem`, `button`, `link`, `checkbox`,
`radio`, `switch`, `textbox`, `combobox`, `dialog`, `alert`, `status`, `progressbar`,
`tab`, `tablist`, `tabpanel`, `menu`, `menuitem`, `tooltip`, `tree`, `grid`, `table`.

> Rule of thumb: use the real element first (`<button>`, `<nav>`); ARIA only fills gaps.

## 15. Obsolete elements (don't use)

`<acronym>`, `<applet>`, `<basefont>`, `<bgsound>`, `<big>`, `<blink>`, `<center>`,
`<dir>`, `<font>`, `<frame>`, `<frameset>`, `<marquee>`, `<noframes>`, `<plaintext>`,
`<rb>`, `<rtc>`, `<spacer>`, `<strike>`, `<tt>`, `<xmp>`.

Use CSS (`text-align:center`, `font-*`, `text-decoration`) and modern layout instead.
