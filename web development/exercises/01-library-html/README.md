# Exercise 01 — "The Local Library" (HTML only)

Solution file: [`index.html`](./index.html)

Open it directly in a browser, or validate it at <https://validator.w3.org/>.

## Requirement → where it lives

| Requirement | Location in `index.html` |
|---|---|
| Doctype, `lang`, charset, viewport, description | lines 1–9 |
| `<header>` + single `<h1>` | `id="home"` |
| `<nav>` with 4 list links | `<nav aria-label="Main">` |
| `<main>` with 2+ sections | 5 `<section>`s + 1 `<article>` |
| Article with heading + paragraphs | `#about` |
| `<figure>` / `<img>` / `<figcaption>` | inside `#about` |
| `<blockquote>` + `<cite>` | inside `#about` |
| `<abbr>`, `<time>`, `<mark>` | inside `#about` |
| Nested `<ul>` | `#catalogue` |
| `<dl>` (bonus) | `#catalogue` → "Library glossary" |
| Table with caption/thead/tbody/scoped `th` | `#hours` |
| `<details>` / `<summary>` | `#events` (3 events) |
| `<video>` + `<source>` + `<track>` (bonus) | `#media` |
| `<picture>` + `<source>` (bonus) | `#media` |
| `<progress>` / `<meter>` (bonus) | `#media` |
| Inline `<svg>` with `<title>` (bonus) | `#media` |
| `<dialog>` (bonus) | end of `#contact` |
| Form + `fieldset` + `legend` | `#contact` |
| text, email, tel, date, number, radio, checkbox, select+optgroup, textarea | `#contact` |
| `required`, `pattern`, `min`/`max`, `placeholder` | name/email/phone/date/books/textarea |
| `<datalist>` | branch input |
| Submit button | "Join the library" |
| Footer + `<address>` + `mailto:` | `<footer>` |

## Notes

- No CSS, no JavaScript, no `style=""` anywhere — only browser defaults.
- `loading="lazy"` and the placeholder image URLs (`placehold.co`) are optional
  conveniences; swap in local files if you prefer.
- The `<video>`/`<track>` sources are placeholders on purpose so the markup is complete.
- The `<cite>` is placed just after the `<blockquote>` rather than inside it — that is the
  recommended pattern (attribution should not be part of the quoted text).
- Heading levels: `h1` → `h2` → `h3`, never skipped.

## Things to try after comparing

1. Change the placeholder images to real local files and update `alt` text.
2. Add `<img usemap>` + `<map>`/`<area>` to the reading-room image.
3. Add a second `<nav>` in the footer and give both distinct `aria-label`s.
4. Run the page through a screen reader (Windows Narrator: `Ctrl + Win + Enter`) and tab through it.
