# Chapters 1–5 — worked exercise solutions

Companion to `chapters-01-05-study-pack.md`. Type these yourself rather than copying — the point is building the code from the explanation.

---

## E1 — Counting requests (Chapter 1)

**Answer: 5 requests.**

Before the first request:
1. You enter the URL.
2. DNS resolves the hostname to an IP address.
3. The browser sends an HTTP request for the HTML document.
4. The server responds with status + the HTML.
5. The browser parses the HTML and discovers the other four files, then requests them.

```
1 GET index.html
2 GET style.css
3 GET main.js
4 GET photo1.jpg
5 GET photo2.jpg
```
Exact order after the HTML can vary — the browser requests resources as it discovers them.

---

## E2 — Page structure, nested list, bookmark, mailto, entity (Chapter 2)

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>My profile</title>
</head>
<body>
  <h1>My profile</h1>

  <ul>
    <li>Subjects
      <ul>
        <li>HTML</li>
        <li>CSS</li>
      </ul>
    </li>
  </ul>

  <p><a href="#contact">Jump to contact</a></p>

  <section id="contact">
    <h2>Contact</h2>
    <p><a href="mailto:me@example.com">me@example.com</a></p>
  </section>

  <p>To write a heading, type &lt;h1&gt;Title&lt;/h1&gt;.</p>
</body>
</html>
```

Why:
- The inner `<ul>` sits **inside** the parent `<li>` — otherwise it would be a second top-level list.
- `href="#contact"` and `id="contact"` match exactly, so the link scrolls to the section.
- `&lt;` and `&gt;` display `<` and `>` as text instead of creating a real tag.

---

## E3 — Void elements and relative paths (Chapter 2)

**`<br />` is accepted, `</br>` is wrong.**

`br` is a **void element**: it has no content, so it has no end tag. HTML tolerates a trailing slash as a spelling habit from XHTML, but the slash has no meaning in ordinary HTML. An end tag would imply content that cannot exist.

**`href="google.com"` is not Google.**

Without a scheme (`https://`), the browser treats it as a **relative path** from the current document — i.e. a file or folder called `google.com` next to your page. To open the website you need `href="https://google.com"`.

---

## E4 — Ordered list markers (Chapter 2)

```html
<ol type="I" start="3">
  <li>HTML</li>
  <li value="7">CSS</li>
  <li>JS</li>
</ol>
```

Output:
```
III.  HTML
VII.  CSS
VIII. JS
```

- `type="I"` → uppercase Roman numerals.
- `start="3"` → the first item is III.
- `value="7"` on the second item → that item is VII (nothing is skipped or moved).
- The third item continues from 7 → VIII.

---

## E5 — rowspan slot counting (Chapter 3)

```html
<table>
  <caption>Weekly report</caption>
  <thead>
    <tr>
      <th scope="col">Name</th>
      <th scope="col">Subject</th>
      <th scope="col">Mark</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row" rowspan="2">Ali</th>
      <td>HTML</td>
      <td>80</td>
    </tr>
    <tr>
      <td>CSS</td>
      <td>90</td>
    </tr>
  </tbody>
</table>
```

**You write 2 cells in the second row, but the row occupies 3 column slots.**

The `rowspan="2"` header continues from row 1 into row 2, so column 1 is already filled. If you wrote a third cell in row 2, the table would have an extra column and the layout would break.

---

## E6 — Image map (Chapter 3)

```html
<img src="campus.png" width="600" height="400" alt="Campus plan" usemap="#campus">

<map name="campus">
  <area shape="rect" coords="20,30,180,120"
        href="library.html" alt="Library building">

  <area shape="circle" coords="300,150,40"
        href="lab.html" alt="Computer laboratory">

  <area shape="poly" coords="400,50,500,50,450,130"
        href="hall.html" alt="Main hall">
</map>
```

- `usemap="#campus"` on the image matches `<map name="campus">` exactly.
- `rect` = `x1,y1,x2,y2` (top-left and bottom-right corners).
- `circle` = `center-x,center-y,radius`.
- `poly` = pairs of vertex coordinates.
- Coordinates are measured from the image's upper-left corner.
- Each `<area>` needs meaningful `alt`, because the text alternative is per clickable region.

---

## E7 — What a form submits (Chapter 4)

```html
<form action="#" method="post">
  <input name="a">
  <input name="b" disabled>

  <input type="radio" name="c" value="x">
  <input type="radio" name="c" value="y" checked>

  <input type="checkbox" name="d">
  <input id="e">
</form>
```

Submitted keys and values:

| Key | Value | Why |
|---|---|---|
| `a` | whatever the user typed | has a `name` |
| `c` | `y` | radios share `name`; only the checked one is sent |

Excluded:

| Control | Why excluded |
|---|---|
| `b` | `disabled` controls are never submitted |
| `d` | unchecked checkboxes are not submitted |
| `e` | no `name` — the `id` only helps labels, JS and CSS |

Note: `id` does **not** become a submitted key. That is `name`'s job.

---

## E8 — Boolean attributes and POST (Chapter 4)

**`controls="false"` still enables controls.**

`controls` is a Boolean attribute: its *presence* means true. The string `"false"` is just a value the browser ignores. To disable controls, remove the attribute entirely:

```html
<video src="lesson.mp4" width="600" poster="preview.jpg">
  Your browser cannot play this video.
</video>
```

**POST is not secure.**

`method="post"` sends values in the **request body** instead of the URL. That keeps them out of browser history and bookmarks, but it does not encrypt them. Only **HTTPS** (TLS) encrypts data in transit. A `type="password"` field only hides what is displayed on screen.

---

## E9 — Selector matching (Chapter 5)

```html
<section class="card">
  <p class="note">A</p>
  <div><p class="note">B</p></div>
</section>
<p class="note">C</p>
```

| Selector | Matches | Reason |
|---|---|---|
| `section p` | A, B | descendant — any `<p>` anywhere inside a section |
| `section > p` | A only | direct child — B is inside a `<div>` |
| `.note` | A, B, C | any element with that class |
| `body > p` | C only | direct child of body; the others are inside `<section>` |
| `section, p` | section + A, B, C | comma = two separate selectors |

---

## E10 — rem vs em (Chapter 5)

Given:
```css
html  { font-size: 16px; }
.box  { font-size: 20px; }
.box > p { font-size: 1.2rem; padding: 2em; }
```

**With root 16px:**
- `1.2rem` = 1.2 × root 16px = **19.2px**
- `padding: 2em` = 2 × the element's own font size (19.2px) = **38.4px**

**With root changed to 20px (parent still 20px):**
- `1.2rem` = 1.2 × root 20px = **24px**
- `padding: 2em` = 2 × 24px = **48px**

Key rule: `rem` always follows the **root** font size. `em` follows the **parent's** font size when used in `font-size`, but the **element's own** computed font size in properties like `padding`, `margin` and `width`.

---

## Next

Once these are typed into `web-practice/index.html` and opened in a browser, retake the five correction questions from the quiz feedback, then move to Chapter 6 (box model, spacing, positioning).
