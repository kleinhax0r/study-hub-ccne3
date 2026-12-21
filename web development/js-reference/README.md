# JavaScript — The Complete Reference

A 25-chapter working handbook covering the language core, data structures, asynchronous
patterns, the browser platform, and practical engineering craft.

## Files

| File | What it is |
| --- | --- |
| `JavaScript-Complete-Reference.pdf` | Print-ready A4 edition, 53 pages, styled tables and code blocks |
| `JavaScript-Complete-Reference.docx` | Editable Word edition with heading styles and a navigable outline |
| `JavaScript-Complete-Reference.md` | Source Markdown, portable and version-control friendly |
| `JavaScript-Complete-Reference.html` | Self-contained web edition (opens in any browser, prints to PDF) |

## Contents

**Part I — The Language Kernel:** what JavaScript is; lexical structure; variables, scope, and
hoisting; types and coercion; operators; control flow; functions and closures; objects,
prototypes, and classes.

**Part II — Data and Iteration:** arrays; strings; numbers, `Math`, and `BigInt`; dates and
`Temporal`; `Map`/`Set`/weak collections; destructuring and spread; iterators and generators;
errors.

**Part III — The Platform:** asynchronous JavaScript (event loop, promises, `async/await`,
cancellation, retries); modules; regular expressions; the browser (DOM, events, storage,
`fetch`, observers, workers, security); advanced features (`Symbol`, `Proxy`, `Intl`, JSON,
`using`, decorators).

**Part IV — Craft:** patterns and architecture; pitfalls and performance; cheat sheets;
glossary and further reading.

## Rebuilding

Requires Python 3.10+, `python-docx`, `pypdf`, `reportlab`, and Microsoft Edge (for PDF
rendering).

```powershell
python build_docs.py
```

The script reads the Markdown source and regenerates the Word, PDF, and HTML editions.

## Notes

- Code comments show the value or output a line produces.
- The PDF has page numbers and a footer added after rendering.
- Word page numbers (`PAGE` / `NUMPAGES`) refresh automatically when the document opens.
- The HTML edition is fully self-contained: no external CSS, fonts, or scripts.
