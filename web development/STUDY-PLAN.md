# Web Development — study plan

Based on **`Web_Development_Complete_Study_Guide.pdf`** (CCNE, prepared for Mohammed Rammal, Lebanese University – Faculty of Technology, Saida; based on Dr. Zeinab Farhat's material).

The guide contains **11 lectures, 33 exercises with solutions, 5 worked applications**, revision tables, and a chapter that corrects errors in the original source files.

---

## Folder layout

```
study/web development/
├── Web_Development_Complete_Study_Guide.pdf   ← original
├── web-development-guide.txt                  ← same text, searchable with Ctrl+F
├── STUDY-PLAN.md                              ← this file
├── references/                                ← our cheat sheets
│   ├── html-reference.md
│   ├── css-reference.md
│   ├── javascript-reference.md
│   ├── php-reference.md
│   └── README.md
├── exercises/01-library-html/                 ← HTML exercise, answer, explanation
│   ├── index.html
│   ├── EXPLAINED.md
│   └── README.md
└── web-practice/                              ← your scratch files
    ├── index.html
    ├── style.css
    └── main.js
```

> The PDF text extractor can't render images/tables perfectly, but all explanations and code came through. Use the PDF for layout, the `.txt` for searching.

---

## Chapter map

| # | Chapter | Page | Pair it with |
|---|---|---|---|
| 1 | How the web works | 4 | — (concepts only) |
| 2 | HTML foundations, text, links, lists | 6 | `references/html-reference.md` |
| 3 | Tables, images, image maps | 9 | `references/html-reference.md` |
| 4 | Multimedia, semantic layout, forms, metadata | 12 | `exercises/01-library-html/` |
| 5 | CSS syntax, selectors, cascade, visual properties | 15 | `references/css-reference.md` |
| 6 | CSS box model, spacing, positioning | 18 | `references/css-reference.md` |
| 7 | CSS states, layout, animations | 21 | `references/css-reference.md` |
| 8 | JavaScript fundamentals, functions, arrays | 23 | `references/javascript-reference.md` |
| 9 | Objects, strings, dates, numbers, Booleans | 26 | `references/javascript-reference.md` |
| 10 | Browser Object Model and timers | 29 | `references/javascript-reference.md` |
| 11 | DOM, events, traversal, form validation | 31 | `references/javascript-reference.md` |
| 12 | Solved HTML and CSS exercises | 35 | `web-practice/` |
| 13 | Solved JavaScript exercises | 48 | `web-practice/` |
| 14 | Explained summary applications | 63 | build from scratch |
| 15 | Revision toolkit and source corrections | 70 | **read before exams** |
| 16 | Coverage and references | 73 | — |

---

## Four phases

### Phase 1 — HTML (chapters 1–4)
2 sessions. You already covered most of this with the library exercise — skim the chapters, focus on:
- void elements and correct nesting (`<strong><em>…</em></strong>`)
- relative paths (`images/logo.png`, `../index.html`, `/contact`)
- `colspan` / `rowspan` slot counting
- image maps: `usemap="#x"` + `<map name="x">` + `<area>`
- Boolean attributes (`controls="false"` still enables controls)
- forms: `name` is submitted, `id` is for labels/JS

**Checkpoint:** build the profile page + crossed table from §15.5 (questions 1–2).

### Phase 2 — CSS (chapters 5–7, then chapter 12)
3 sessions. Focus on:
- selector → cascade → computed style, in that order
- box model and `box-sizing`
- `display:none` vs `visibility:hidden`
- containing block before predicting `position:absolute`
- flex/grid, states (`:hover`, `:focus`), transitions/animations

**Checkpoint:** §15.5 question 3 (predict the colour with `p`, `.note`, `#special`, inline style, `!important`).

### Phase 3 — JavaScript (chapters 8–11, then chapter 13)
4 sessions. Focus on:
- write down input types before calculating; convert strings deliberately
- initialise counters/totals; indexes `0` to `length-1`
- mutating vs non-mutating array methods
- functions that **return** results are easier to test than ones that call `alert()`
- DOM order: find element → read/validate → compute → render
- use `textContent` for user text, not `innerHTML`
- handle the form's `submit` event, not just the button's `click`

**Checkpoint:** §15.5 questions 4–8.

### Phase 4 — Polish (chapters 14–16)
2 sessions. Rebuild the 5 summary applications without looking, then use chapter 15 as your exam sheet.

---

## Session routine (the guide's own advice)

1. Read **one** concept — 10 min.
2. Type the example yourself into `web-practice/index.html`.
3. **Predict** what it will do before opening the browser.
4. Open it in a browser, then change one value and observe.
5. For JavaScript, use the browser console (F12) to read messages and errors.
6. Do the exercise **before** looking at the solution.
7. Compare with the solution and write down why you differed.

The guide's page template is already in `web-practice/index.html`. Put CSS in `<style>` in the head, body markup in `<body>`, and JS in `<script>` just before `</body>` (so the elements exist when the script runs). For an external script in the head, use `<script src="main.js" defer></script>`.

---

## Exam traps from chapter 15 (do not memorize the wrong versions)

| Wrong idea | Correct |
|---|---|
| `POST` is secure | `POST` changes where data travels; **HTTPS** encrypts it |
| `absolute` is always screen coordinates | Relative to the **containing block** |
| Internal CSS always beats external CSS | Specificity and source order decide |
| `controls="false"` disables controls | Boolean attribute — its presence enables them |
| `const` array cannot change | `const` prevents reassignment, not mutation |
| `"10" + 2` → `12` | `"102"` (string concatenation) |
| `.sort()` sorts numerically | Lexicographic: `[2,10,1] → "1,10,2"`. Use `(a,b)=>a-b` |
| `Boolean("Failed")` is false | Nonempty string → `true` |
| `indexOf` returning 0 means not found | `0` is a successful match; `-1` means not found |
| `<html>` is the DOM's top node | The `Document` node contains `<html>` |
| `prompt(...).split(...)` is safe | Cancel returns `null` — check first |
| `getFullYears()`, `setDay()` | `getFullYear()`; use supported setters |
| `<=` written `=<`; `>=` written `=>` | `=<` is invalid; `=>` is an arrow function |
| `text-shadow: 20px` | Needs at least horizontal + vertical offsets |
| Use `innerHTML` for user text | Use `textContent` |

**The guide's original sources contain errors.** Chapter 15 lists the corrections — when a lecture example conflicts with chapter 15, chapter 15 wins.

---

## Where to start

You already did the HTML basics and the semantic HTML exercise, so the efficient route is:

1. Skim chapters 1–4 (30 min) and do §15.5 questions 1–2.
2. Start Phase 2 (CSS) — chapters 5–7.

If you'd rather be quizzed chapter by chapter, say which chapter and I'll run it like the Python lessons: short explanation → exercise → I grade your answer.
