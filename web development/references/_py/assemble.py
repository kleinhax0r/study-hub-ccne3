import pathlib, re, collections

base = pathlib.Path(__file__).resolve().parent.parent
parts = sorted((base / "_py").glob("part*.md"))
text = "\n".join(p.read_text(encoding="utf-8").rstrip("\n") for p in parts) + "\n"
out = base / "python-reference.md"
out.write_text(text, encoding="utf-8", newline="\n")

c = collections.Counter(ch for ch in text if ord(ch) > 127)
print("non-ascii:", ", ".join(f"U+{ord(ch):04X} x{n}" for ch, n in c.most_common(30)))
print("lines:", text.count("\n"), "bytes:", out.stat().st_size)

# table column check, ignoring escaped pipes
lines = text.splitlines()
bad = []
i = 0
while i < len(lines):
    if lines[i].startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1]):
        ncol = len(re.findall(r"(?<!\\)\|", lines[i])) - 1
        j = i + 2
        while j < len(lines) and lines[j].startswith("|"):
            c2 = len(re.findall(r"(?<!\\)\|", lines[j])) - 1
            if c2 != ncol:
                bad.append((j + 1, ncol, c2, lines[j][:80]))
            j += 1
        i = j
    else:
        i += 1
print("table mismatches:", bad[:10], "count:", len(bad))
