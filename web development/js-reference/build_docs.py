"""Build the JavaScript reference as DOCX, PDF, and HTML from one Markdown source."""
from __future__ import annotations

import html
import io
import re
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

BASE = Path(__file__).resolve().parent
SRC = BASE / "JavaScript-Complete-Reference.md"
DOCX_OUT = BASE / "JavaScript-Complete-Reference.docx"
PDF_OUT = BASE / "JavaScript-Complete-Reference.pdf"
HTML_OUT = BASE / "JavaScript-Complete-Reference.html"

NAVY = "12263F"
BLUE = "1D5F9E"
TEAL = "0F8B8D"
GRAY = "5C6F82"
LIGHT = "E8EEF4"
CODE_BG = "F5F7FA"

EDGE = Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe")


# --------------------------------------------------------------------------
# Parsing
# --------------------------------------------------------------------------

def inline_tokens(text: str):
    """Yield (text, bold, code, italic) tuples for a subset of Markdown."""
    i = 0
    buf: list[str] = []

    def flush():
        if buf:
            yield ("".join(buf), False, False, False)
            buf.clear()

    while i < len(text):
        ch = text[i]
        if ch == "`":
            j = text.find("`", i + 1)
            if j != -1:
                yield from flush()
                yield (text[i + 1:j], False, True, False)
                i = j + 1
                continue
        if text.startswith("**", i):
            j = text.find("**", i + 2)
            if j != -1:
                yield from flush()
                for t, _, c, _ in inline_tokens(text[i + 2:j]):
                    yield (t, True, c, False)
                i = j + 2
                continue
        if ch == "*":
            j = text.find("*", i + 1)
            if j != -1:
                yield from flush()
                for t, b, c, _ in inline_tokens(text[i + 1:j]):
                    yield (t, b, c, True)
                i = j + 1
                continue
        buf.append(ch)
        i += 1
    yield from flush()


def inline_html(text: str) -> str:
    out = []
    for chunk, bold, code, italic in inline_tokens(text):
        piece = html.escape(chunk)
        if code:
            piece = f"<code>{piece}</code>"
        if bold:
            piece = f"<strong>{piece}</strong>"
        if italic:
            piece = f"<em>{piece}</em>"
        out.append(piece)
    return "".join(out)


def plain(text: str) -> str:
    return "".join(chunk for chunk, *_ in inline_tokens(text)).strip()


BLOCK_START = re.compile(r"^(#{1,3}\s|```|\||>\s|-\s|\d+\.\s|---\s*$)")


def split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    line = line.replace(r"\|", "\u0000PIPE\u0000")
    cells = [c.strip().replace("\u0000PIPE\u0000", "|") for c in line.split("|")]
    return cells


def parse_table(lines: list[str]):
    rows = [split_row(line) for line in lines]
    rows = [r for r in rows if not all(re.fullmatch(r":?-{2,}:?", c or "") for c in r)]
    return rows


def parse_markdown(md: str):
    lines = md.splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            lang = line[3:].strip()
            i += 1
            buf = []
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            blocks.append({"type": "code", "lang": lang, "text": "\n".join(buf)})
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", line)
        if m:
            blocks.append({"type": f"h{len(m.group(1))}", "text": m.group(2).strip()})
            i += 1
            continue
        if line.startswith("|"):
            buf = []
            while i < len(lines) and lines[i].startswith("|"):
                buf.append(lines[i])
                i += 1
            blocks.append({"type": "table", "rows": parse_table(buf)})
            continue
        if line.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i][1:].strip())
                i += 1
            blocks.append({"type": "quote", "text": " ".join(buf)})
            continue
        if re.match(r"^\d+\.\s+", line):
            items = []
            while i < len(lines) and re.match(r"^\d+\.\s+", lines[i]):
                items.append(re.sub(r"^\d+\.\s+", "", lines[i]))
                i += 1
            blocks.append({"type": "ol", "items": items})
            continue
        if line.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(lines[i][2:].strip())
                i += 1
            blocks.append({"type": "ul", "items": items})
            continue
        if line.strip() == "" or re.fullmatch(r"-{3,}", line.strip()):
            i += 1
            continue
        buf = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not BLOCK_START.match(lines[i]):
            buf.append(lines[i].strip())
            i += 1
        blocks.append({"type": "p", "text": " ".join(buf)})
    return blocks


# --------------------------------------------------------------------------
# HTML
# --------------------------------------------------------------------------

CSS = """
@page { size: A4; margin: 16mm 15mm 18mm 15mm; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: Georgia, "Times New Roman", serif;
       font-size: 10.2pt; line-height: 1.52; color: #1b1b1b; }
h1, h2, h3 { font-family: "Segoe UI", Arial, sans-serif; color: #12263f; }
h1.part { font-size: 20pt; line-height: 1.2; margin: 0 0 16pt 0;
          padding-bottom: 7pt; border-bottom: 2.2pt solid #12263f;
          break-before: page; break-after: avoid; }
h2 { font-size: 14.2pt; line-height: 1.25; margin: 20pt 0 6pt 0;
     color: #1d5f9e; break-after: avoid; }
h3 { font-size: 11pt; line-height: 1.3; margin: 13pt 0 4pt 0;
     color: #12395c; break-after: avoid; }
p { margin: 0 0 7pt 0; text-align: justify; }
ul, ol { margin: 0 0 9pt 0; padding-left: 17pt; }
li { margin: 0 0 3.2pt 0; }
strong { color: #0f2b47; }
code { font-family: Consolas, "Courier New", monospace; font-size: 8.7pt;
       background: #eef2f6; color: #0b3d62; padding: 0.5pt 2.5pt;
       border-radius: 2pt; }
pre { font-family: Consolas, "Courier New", monospace; font-size: 8.15pt;
      line-height: 1.45; background: #f6f8fa; border-left: 3pt solid #0f8b8d;
      padding: 7pt 9pt; margin: 7pt 0 10pt 0; white-space: pre-wrap;
      overflow-wrap: break-word; break-inside: avoid; }
pre code { background: none; padding: 0; font-size: inherit; color: #1a1a1a; }
table { width: 100%; border-collapse: collapse; margin: 5pt 0 12pt 0;
        font-family: "Segoe UI", Arial, sans-serif; font-size: 8.4pt;
        line-height: 1.35; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th { background: #12263f; color: #ffffff; text-align: left;
     padding: 4pt 5pt; font-weight: 600; }
td { border-bottom: 0.5pt solid #d7dee6; padding: 3.4pt 5pt;
     vertical-align: top; }
tbody tr:nth-child(even) td { background: #f4f7fa; }
td code, th code { font-size: 7.8pt; background: rgba(255,255,255,0.12); }
td code { background: #e9eff5; }
blockquote { margin: 9pt 0; padding: 7pt 11pt; background: #eef4f7;
             border-left: 3pt solid #1d5f9e; font-size: 9.7pt;
             break-inside: avoid; }
blockquote p { margin: 0; }
hr { display: none; }

/* Cover */
.cover { height: 259mm; display: flex; flex-direction: column;
         justify-content: space-between; break-after: page; padding-top: 6mm; }
.kicker { font-family: "Segoe UI", Arial, sans-serif; font-size: 9pt;
          letter-spacing: 3.2pt; color: #0f8b8d; font-weight: 600; }
.cover-title { font-family: Georgia, serif; font-size: 56pt; line-height: 1;
               margin: 0; color: #12263f; letter-spacing: -1.2pt; }
.cover-rule { width: 54mm; height: 2.4pt; background: #0f8b8d;
              margin: 10pt 0 12pt 0; }
.cover-sub { font-family: "Segoe UI", Arial, sans-serif; font-size: 21pt;
             color: #1d5f9e; margin: 0 0 8pt 0; font-weight: 300; }
.cover-line { font-family: "Segoe UI", Arial, sans-serif; font-size: 9.6pt;
              color: #5c6f82; margin: 0; letter-spacing: 0.2pt; }
.cover-meta { font-family: "Segoe UI", Arial, sans-serif; font-size: 9pt;
              color: #12263f; font-weight: 600; margin: 0 0 5pt 0;
              letter-spacing: 0.6pt; }
.cover-blurb { font-family: Georgia, serif; font-size: 10pt; color: #4a5a6a;
               margin: 0; max-width: 128mm; line-height: 1.55; text-align: left; }
.cover-bottom { border-top: 0.8pt solid #cfd9e2; padding-top: 9pt; }

/* Contents */
.toc { break-after: page; }
.toc h2 { margin-top: 0; font-size: 20pt; color: #12263f; }
.toc ol { columns: 2; column-gap: 14mm; list-style: none;
          padding-left: 0; margin-top: 14pt;
          font-family: "Segoe UI", Arial, sans-serif; font-size: 9.2pt; }
.toc li { margin: 0 0 6.5pt 0; color: #24425f; break-inside: avoid; }
.toc li span.n { color: #0f8b8d; font-weight: 600; display: inline-block;
                 width: 8mm; }
"""


def build_html(blocks, cover, toc):
    parts = []
    parts.append("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>")
    parts.append("<title>JavaScript — The Complete Reference</title>")
    parts.append(f"<style>{CSS}</style></head><body>")

    # Cover
    parts.append("<section class='cover'>")
    parts.append("<div class='cover-top'><span class='kicker'>REFERENCE MANUAL</span></div>")
    parts.append("<div class='cover-mid'>")
    parts.append("<h1 class='cover-title'>JavaScript</h1>")
    parts.append("<div class='cover-rule'></div>")
    parts.append("<p class='cover-sub'>The Complete Reference</p>")
    parts.append("<p class='cover-line'>Language core &middot; data structures &middot; "
                 "asynchronous patterns &middot; browser platform</p>")
    parts.append("</div>")
    parts.append("<div class='cover-bottom'>")
    parts.append("<p class='cover-meta'>EDITION 1.0 &nbsp;&middot;&nbsp; DECEMBER 2026</p>")
    parts.append("<p class='cover-blurb'>A working handbook of the language, its runtime, "
                 "and the platform &mdash; every construct explained with its behavior, "
                 "its idiomatic use, and the traps that catch experienced developers.</p>")
    parts.append("</div></section>")

    # TOC
    parts.append("<section class='toc'><h2>Contents</h2><ol>")
    for n, title in toc:
        parts.append(f"<li><span class='n'>{n}</span>{html.escape(title)}</li>")
    parts.append("</ol></section>")

    for b in blocks:
        t = b["type"]
        if t == "h1":
            parts.append(f"<h1 class='part'>{inline_html(b['text'])}</h1>")
        elif t == "h2":
            parts.append(f"<h2>{inline_html(b['text'])}</h2>")
        elif t == "h3":
            parts.append(f"<h3>{inline_html(b['text'])}</h3>")
        elif t == "p":
            parts.append(f"<p>{inline_html(b['text'])}</p>")
        elif t == "quote":
            parts.append(f"<blockquote><p>{inline_html(b['text'])}</p></blockquote>")
        elif t == "ul":
            parts.append("<ul>" + "".join(f"<li>{inline_html(x)}</li>" for x in b["items"]) + "</ul>")
        elif t == "ol":
            parts.append("<ol>" + "".join(f"<li>{inline_html(x)}</li>" for x in b["items"]) + "</ol>")
        elif t == "code":
            lang = f" class='language-{b['lang']}'" if b["lang"] else ""
            parts.append(f"<pre><code{lang}>{html.escape(b['text'])}</code></pre>")
        elif t == "table":
            rows = b["rows"]
            if not rows:
                continue
            parts.append("<table><thead><tr>")
            parts.extend(f"<th>{inline_html(c)}</th>" for c in rows[0])
            parts.append("</tr></thead><tbody>")
            for row in rows[1:]:
                parts.append("<tr>" + "".join(f"<td>{inline_html(c)}</td>" for c in row) + "</tr>")
            parts.append("</tbody></table>")

    parts.append("</body></html>")
    HTML_OUT.write_text("\n".join(parts), encoding="utf-8")


# --------------------------------------------------------------------------
# DOCX helpers
# --------------------------------------------------------------------------

AFTER_SHD = (
    "w:noWrap", "w:tcMar", "w:textDirection", "w:tcFitText",
    "w:vAlign", "w:hideMark",
)
AFTER_PBDR = (
    "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:kinsoku", "w:wordWrap",
    "w:overflowPunct", "w:topLinePunct", "w:autoSpaceDE", "w:autoSpaceDN",
    "w:bidi", "w:adjustRightInd", "w:snapToGrid", "w:spacing", "w:ind",
    "w:contextualSpacing", "w:mirrorIndents", "w:suppressOverlap", "w:jc",
    "w:textDirection", "w:textAlignment", "w:textboxTightWrap",
    "w:outlineLvl", "w:divId", "w:cnfStyle", "w:rPr", "w:sectPr",
)


def set_cell_shading(cell, color: str):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    tcPr.insert_element_before(shd, *AFTER_SHD)


def set_para_shading(paragraph, color: str):
    pPr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    pPr.insert_element_before(shd, *AFTER_PBDR)


def set_para_border(paragraph, side="left", color=TEAL, size=18, space=6):
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = pPr.find(qn("w:pBdr"))
    if pBdr is None:
        pBdr = OxmlElement("w:pBdr")
        pPr.insert_element_before(pBdr, *AFTER_PBDR)
    el = OxmlElement(f"w:{side}")
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), str(size))
    el.set(qn("w:space"), str(space))
    el.set(qn("w:color"), color)
    pBdr.append(el)


def add_field(paragraph, instr: str):
    run = paragraph.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr_el = OxmlElement("w:instrText")
    instr_el.set(qn("xml:space"), "preserve")
    instr_el.text = f" {instr} "
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    placeholder = OxmlElement("w:t")
    placeholder.text = "1"
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_begin)
    run._r.append(instr_el)
    run._r.append(fld_sep)
    run._r.append(placeholder)
    run._r.append(fld_end)


def add_runs(paragraph, text: str, size=None, color=None, font=None):
    for chunk, bold, code, italic in inline_tokens(text):
        run = paragraph.add_run(chunk)
        run.bold = bold or None
        run.italic = italic or None
        if code:
            run.font.name = "Consolas"
            run._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
            if size:
                run.font.size = Pt(size - 1.2)
            else:
                run.font.size = Pt(9.2)
            run.font.color.rgb = RGBColor(0x0B, 0x3D, 0x62)
        else:
            if font:
                run.font.name = font
                run._element.rPr.rFonts.set(qn("w:eastAsia"), font)
            if size:
                run.font.size = Pt(size)
            if color:
                run.font.color.rgb = RGBColor.from_string(color)
    return paragraph


def set_style_font(style, name: str):
    """Set a style font and drop theme-font attributes that would override it."""
    style.font.name = name
    rPr = style.element.get_or_add_rPr()
    rFonts = getattr(rPr, "rFonts", None)
    if rFonts is None:
        return
    for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        key = qn(f"w:{attr}")
        if key in rFonts.attrib:
            del rFonts.attrib[key]


# --------------------------------------------------------------------------
# DOCX
# --------------------------------------------------------------------------

def build_docx(blocks, toc):
    doc = Document()

    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(2.0)
    section.right_margin = Cm(2.0)
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(1.9)

    styles = doc.styles
    normal = styles["Normal"]
    set_style_font(normal, "Cambria")
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor(0x1B, 0x1B, 0x1B)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.12

    for name, size, color, before, after in (
        ("Heading 1", 19, NAVY, 0, 10),
        ("Heading 2", 14, BLUE, 16, 5),
        ("Heading 3", 11, "12395C", 10, 3),
    ):
        st = styles[name]
        set_style_font(st, "Segoe UI")
        st.element.rPr.rFonts.set(qn("w:eastAsia"), "Segoe UI")
        st.font.size = Pt(size)
        st.font.bold = True
        st.font.color.rgb = RGBColor.from_string(color)
        st.paragraph_format.space_before = Pt(before)
        st.paragraph_format.space_after = Pt(after)
        st.paragraph_format.keep_with_next = True

    # ---- Cover ----
    for _ in range(2):
        doc.add_paragraph()
    p = doc.add_paragraph()
    r = p.add_run("REFERENCE MANUAL")
    r.font.name = "Segoe UI"
    r.font.size = Pt(9)
    r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(TEAL)
    r.font.all_caps = True

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(26)
    r = p.add_run("JavaScript")
    r.font.name = "Georgia"
    r.font.size = Pt(44)
    r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(NAVY)

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    set_para_border(p, "bottom", TEAL, size=24, space=8)
    p.paragraph_format.space_after = Pt(18)

    p = doc.add_paragraph()
    r = p.add_run("The Complete Reference")
    r.font.name = "Segoe UI"
    r.font.size = Pt(21)
    r.font.color.rgb = RGBColor.from_string(BLUE)

    p = doc.add_paragraph()
    r = p.add_run("Language core  ·  data structures  ·  asynchronous patterns  ·  browser platform")
    r.font.name = "Segoe UI"
    r.font.size = Pt(9.5)
    r.font.color.rgb = RGBColor.from_string(GRAY)

    for _ in range(9):
        doc.add_paragraph()
    p = doc.add_paragraph()
    set_para_border(p, "top", "CFD9E2", size=8, space=8)
    r = p.add_run("EDITION 1.0  ·  DECEMBER 2026")
    r.font.name = "Segoe UI"
    r.font.size = Pt(9)
    r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(NAVY)

    p = doc.add_paragraph()
    p.paragraph_format.right_indent = Cm(2.5)
    r = p.add_run("A working handbook of the language, its runtime, and the platform — "
                  "every construct explained with its behavior, its idiomatic use, and "
                  "the traps that catch experienced developers.")
    r.font.name = "Cambria"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor.from_string("4A5A6A")
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT

    doc.add_page_break()

    # ---- Contents ----
    h = doc.add_heading("Contents", level=2)
    h.paragraph_format.space_before = Pt(0)
    for n, title in toc:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.left_indent = Cm(0.2)
        r = p.add_run(f"{n:>2}   ")
        r.font.name = "Consolas"
        r.font.size = Pt(9)
        r.font.bold = True
        r.font.color.rgb = RGBColor.from_string(TEAL)
        r = p.add_run(title)
        r.font.name = "Segoe UI"
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor.from_string("24425F")

    doc.add_page_break()

    # ---- Body ----
    first_part = True
    for b in blocks:
        t = b["type"]

        if t == "h1":
            h = doc.add_heading(level=1)
            if not first_part:
                h.paragraph_format.page_break_before = True
            first_part = False
            add_runs(h, b["text"])
            # bottom rule
            set_para_border(h, "bottom", NAVY, size=16, space=6)

        elif t == "h2":
            add_runs(doc.add_heading(level=2), b["text"])

        elif t == "h3":
            add_runs(doc.add_heading(level=3), b["text"])

        elif t == "p":
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            add_runs(p, b["text"], size=10.5, font="Cambria")

        elif t == "quote":
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.35)
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(10)
            p.paragraph_format.keep_together = True
            set_para_shading(p, "EEF4F7")
            set_para_border(p, "left", BLUE, size=18, space=8)
            add_runs(p, b["text"], size=9.8, color="33475B", font="Cambria")

        elif t == "ul":
            for item in b["items"]:
                p = doc.add_paragraph(style="List Bullet")
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.left_indent = Cm(0.7)
                add_runs(p, item, size=10.5, font="Cambria")

        elif t == "ol":
            for item in b["items"]:
                p = doc.add_paragraph(style="List Number")
                p.paragraph_format.space_after = Pt(3)
                add_runs(p, item, size=10.5, font="Cambria")

        elif t == "code":
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.15)
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(9)
            p.paragraph_format.line_spacing = 1.0
            p.paragraph_format.keep_together = b["text"].count("\n") < 26
            set_para_shading(p, CODE_BG)
            set_para_border(p, "left", TEAL, size=18, space=8)
            lines = b["text"].split("\n")
            for idx, line in enumerate(lines):
                run = p.add_run(line if line else " ")
                run.font.name = "Consolas"
                run._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
                run.font.size = Pt(8.3)
                run.font.color.rgb = RGBColor(0x1A, 0x1A, 0x1A)
                if idx < len(lines) - 1:
                    run.add_break()

        elif t == "table":
            rows = b["rows"]
            if not rows:
                continue
            ncols = max(len(r) for r in rows)
            rows = [r + [""] * (ncols - len(r)) for r in rows]
            table = doc.add_table(rows=len(rows), cols=ncols)
            table.style = "Table Grid"
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            table.autofit = False

            total = 17.0
            if ncols == 2:
                widths = [5.2, 11.8]
            elif ncols == 3:
                widths = [4.9, 5.9, 6.2]
            elif ncols == 4:
                widths = [4.2, 5.2, 4.6, 3.0]
            elif ncols == 5:
                widths = [2.8, 4.4, 3.0, 3.0, 3.8]
            else:
                widths = [total / ncols] * ncols

            for j, w in enumerate(widths):
                table.columns[j].width = Cm(w)

            for ri, row in enumerate(rows):
                tr = table.rows[ri]
                tr._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
                for ci, cell_text in enumerate(row):
                    cell = tr.cells[ci]
                    cell.width = Cm(widths[ci])
                    cell.paragraphs[0].paragraph_format.space_after = Pt(1)
                    cell.paragraphs[0].paragraph_format.line_spacing = 1.0
                    if ri == 0:
                        set_cell_shading(cell, NAVY)
                        for chunk, bold, code, italic in inline_tokens(row[ci]):
                            run = cell.paragraphs[0].add_run(chunk)
                            run.font.name = "Consolas" if code else "Segoe UI"
                            run.font.size = Pt(7.4 if code else 8.3)
                            run.font.bold = True
                            run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                    else:
                        if ri % 2 == 0:
                            set_cell_shading(cell, "F4F7FA")
                        for chunk, bold, code, italic in inline_tokens(row[ci]):
                            run = cell.paragraphs[0].add_run(chunk)
                            run.font.name = "Consolas" if code else "Segoe UI"
                            run.font.size = Pt(7.6 if code else 8.5)
                            run.font.color.rgb = RGBColor(0x1A, 0x2E, 0x44)
                            run.bold = bold or None

            if rows:
                table.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
            doc.add_paragraph().paragraph_format.space_after = Pt(0)

    # ---- Footer ----
    footer = section.footer
    fp = footer.paragraphs[0]
    fp.text = ""
    fp.paragraph_format.tab_stops.add_tab_stop(Cm(17.0), WD_TAB_ALIGNMENT.RIGHT)
    r = fp.add_run("JavaScript — The Complete Reference")
    r.font.name = "Segoe UI"
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor.from_string(GRAY)
    fp.add_run("\t")
    r = fp.add_run("Page ")
    r.font.name = "Segoe UI"
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor.from_string(GRAY)
    add_field(fp, "PAGE")
    r = fp.add_run(" of ")
    r.font.name = "Segoe UI"
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor.from_string(GRAY)
    add_field(fp, "NUMPAGES")
    for run in fp.runs:
        run.font.name = "Segoe UI"
        run.font.size = Pt(8)
        run.font.color.rgb = RGBColor.from_string(GRAY)

    doc.core_properties.title = "JavaScript — The Complete Reference"
    doc.core_properties.subject = "Language, runtime, browser platform, and modern patterns"
    doc.core_properties.author = "Reference Handbook"

    # Ask Word to refresh PAGE / NUMPAGES fields when the document opens.
    settings = doc.settings.element
    if settings.find(qn("w:updateFields")) is None:
        update = OxmlElement("w:updateFields")
        update.set(qn("w:val"), "true")
        settings.append(update)

    doc.save(str(DOCX_OUT))
    return DOCX_OUT


# --------------------------------------------------------------------------
# PDF
# --------------------------------------------------------------------------

def build_pdf():
    if not EDGE.exists():
        raise SystemExit("Microsoft Edge not found; cannot render PDF.")
    url = HTML_OUT.resolve().as_uri()
    cmd = [
        str(EDGE),
        "--headless",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--disable-extensions",
        f"--print-to-pdf={PDF_OUT.resolve()}",
        url,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if not PDF_OUT.exists():
        print(proc.stdout, proc.stderr, file=sys.stderr)
        raise SystemExit("Edge did not produce a PDF.")

    from pypdf import PdfReader, PdfWriter
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.pdfgen import canvas

    reader = PdfReader(str(PDF_OUT))
    total = len(reader.pages)
    writer = PdfWriter(clone_from=str(PDF_OUT))

    for index, page in enumerate(writer.pages):
        if index > 0:
            buf = io.BytesIO()
            c = canvas.Canvas(buf, pagesize=A4)
            w, h = A4
            c.setStrokeColorRGB(0.85, 0.89, 0.93)
            c.setLineWidth(0.6)
            c.line(15 * mm, 13.5 * mm, w - 15 * mm, 13.5 * mm)
            c.setFont("Helvetica", 7.6)
            c.setFillColorRGB(0.36, 0.43, 0.51)
            c.drawString(15 * mm, 10 * mm, "JavaScript — The Complete Reference")
            c.drawRightString(w - 15 * mm, 10 * mm, f"Page {index + 1} of {total}")
            c.save()
            buf.seek(0)
            overlay = PdfReader(buf).pages[0]
            page.merge_page(overlay)

    writer.add_metadata({
        "/Title": "JavaScript — The Complete Reference",
        "/Author": "Reference Handbook",
        "/Subject": "Language core, data structures, asynchronous patterns, browser platform",
        "/Keywords": "JavaScript, ECMAScript, reference, DOM, async, promises, modules",
    })
    with open(PDF_OUT, "wb") as fh:
        writer.write(fh)
    return PDF_OUT, total


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def main():
    raw = SRC.read_text(encoding="utf-8")

    # Contents list is authored in the markdown; extract it for the cover TOC.
    toc = []
    toc_zone = raw[raw.index("## Contents"):raw.index("# Part I")]
    for m in re.finditer(r"^(\d+)\.\s+(.+)$", toc_zone, re.M):
        toc.append((int(m.group(1)), m.group(2).strip()))

    body_start = raw.index("## Contents")
    body = raw[body_start:]
    blocks = parse_markdown(body)

    # Drop the authored Contents heading/list; the TOC is rendered separately.
    cleaned = []
    skipping = False
    for b in blocks:
        if b["type"] == "h2" and plain(b["text"]) == "Contents":
            skipping = True
            continue
        if skipping:
            if b["type"] == "h1":
                skipping = False
            elif b["type"] in ("ol", "ul", "p"):
                continue
            else:
                skipping = False
        cleaned.append(b)

    build_html(cleaned, None, toc)
    docx_path = build_docx(cleaned, toc)
    pdf_path, pages = build_pdf()
    print(f"DOCX: {docx_path} ({docx_path.stat().st_size // 1024} KB)")
    print(f"PDF : {pdf_path} ({pages} pages, {pdf_path.stat().st_size // 1024} KB)")
    print(f"HTML: {HTML_OUT} ({HTML_OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
