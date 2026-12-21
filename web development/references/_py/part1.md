# Python Reference — Language, Standard Library, and Idioms

> Python is deliberately small as a *language* and deliberately large as a *library*.
> The syntax fits on a few pages; the power lives in built-in functions, type methods, and
> roughly 200 standard-library modules. This file is a working map of all three: syntax,
> the built-ins you actually call, and the modules that replace whole third-party stacks.
> Every entry states **what it does**, **how to call it**, and **when to reach for it**.

| | |
|---|---|
| **Baseline** | Python 3.12 — behaviour is stable across 3.10–3.14 unless marked |
| **Style** | PEP 8 naming, PEP 20 ("The Zen of Python"), PEP 484 type hints |
| **Audience** | Beginners who want the whole map, and working developers who want a lookup |
| **Companion** | `python-reference.pdf`, `python-reference.docx` |

---

## How to use this file

Read section 1–5 once, end to end: that is the language. After that, treat sections 6–14 as
a lookup table. Each section is organized by **what you are trying to do**, not alphabetically,
because you rarely think "I need `str.rpartition`" — you think "I need to split this path".

| Section | You will find |
|---|---|
| 1 | Execution model, syntax, names, operators, truthiness |
| 2 | Every built-in type and its methods, with edge cases |
| 3 | Control flow, pattern matching, exceptions |
| 4 | Functions, parameters, closures, `functools` |
| 5 | Classes, dunder methods, dataclasses, protocols |
| 6 | Iteration, comprehensions, generators, `itertools` |
| 7 | Modules, packages, imports, virtual environments, packaging |
| 8 | Standard library tour, grouped by task |
| 9 | Files, paths, text encodings, JSON/CSV/SQLite |
| 10 | Every built-in function, with signature and purpose |
| 11 | Type hints and static typing |
| 12 | Async, threads, processes, the GIL |
| 13 | Testing, debugging, profiling, logging |
| 14 | Idioms, pitfalls, and the "Pythonic" checklist |
| 15 | Version timeline, cheat sheet, official resources |

---

# 1. Language Fundamentals

## 1.1 How Python executes

CPython — the reference implementation — compiles your source to **bytecode** on import, caches it
in `__pycache__/*.pyc`, and runs it on a stack-based virtual machine. You rarely see this, but it
explains three things: why the first run is slower, why syntax errors appear before any code runs,
and why `import` is cheap the second time.

```text
source.py ──compile──> bytecode (.pyc) ──> CPython VM ──> output
```

| Way to run code | Invocation | Typical use |
|---|---|---|
| REPL | `python` | Experiments, quick checks, `help()` |
| Script | `python script.py` | Automation, one-off jobs |
| Module | `python -m package.module` | Anything with relative imports; `venv`, `http.server`, `pytest` |
| Inline | `python -c "print(1+1)"` | Shell one-liners |
| Stdin | `python < input.py` | Pipes |

Execution is **top to bottom**. There is no required `main()`. A module is simply a file that runs
when imported or executed, and the interpreter sets `__name__` to decide which:

```python
def main() -> None:
    print("running as a program")

if __name__ == "__main__":   # true only when executed directly, not when imported
    main()
```

`sys.argv` holds the command line (`argv[0]` is the script name). For anything beyond a couple of
flags, use `argparse` (section 8.9) instead of parsing `argv` by hand.

## 1.2 Syntax rules that are not optional

- **Indentation is the block structure.** Four spaces per level (PEP 8). Tabs are legal but mixing
  tabs and spaces raises `TabError`; configure your editor to insert spaces.
- **A newline ends a statement.** A semicolon may join statements (`a = 1; b = 2`) but is
  discouraged. Backslash `\` continues a logical line explicitly; brackets `() [] {}` continue it
  implicitly, which is why long calls are usually wrapped in parentheses.
- **Comments** start with `#` and run to end of line. There is no block comment; use a triple-quoted
  string as a *docstring* attached to a module, function, or class.
- **Docstrings** are the first statement in a definition. They become `__doc__` and are what
  `help(obj)` prints. They are not comments: they are retained at runtime.
- **Case matters.** `Name` and `name` are different. No `$`, no `;` terminator, no `{}` blocks.
- **Blank lines** are cosmetic; use two between top-level definitions, one inside a class.

```python
total = (1 + 2 + 3          # implicit continuation inside parentheses
         + 4)

if total > 5:               # colon opens a block
    print("big")            # four spaces of indentation
```

## 1.3 Names, binding, and typing

A Python variable is a **name bound to an object**, not a box that holds a value. Assignment
rebinds the name; it never copies the object. This single fact explains aliasing, argument passing,
and most "why did my list change?" bugs.

```python
a = [1, 2]
b = a            # same object, two names
b.append(3)
print(a)         # [1, 2, 3]  -- a and b are the same list
print(a is b)    # True
c = a.copy()     # new list, new object
print(a == c, a is c)   # True False
```

| Concept | Check | Meaning |
|---|---|---|
| Identity | `a is b` | Same object in memory (compare with `is None`) |
| Equality | `a == b` | Same value, via `__eq__` |
| Type | `type(a)`, `isinstance(a, T)` | Exact class vs "is a T or subclass" |
| Mutability | — | `list`, `dict`, `set`, `bytearray` change in place; `int`, `str`, `tuple` do not |
| Hashability | `hash(a)` | Only immutable-ish objects can be dict keys / set members |

Python is **dynamically typed** (types are checked at runtime, attached to objects) and **strongly
typed** (`"1" + 1` raises `TypeError`; it does not coerce). Type hints are metadata for tools and
humans — the interpreter does not enforce them at runtime.

**Scope follows LEGB**: Local, Enclosing, Global, Built-in. Assignment inside a function creates a
local unless you declare `global` or `nonlocal`. Reading a name before assignment in the same scope
raises `UnboundLocalError`.

```python
count = 0
def bump():
    global count      # without this, count += 1 would be a local read-before-write
    count += 1

def outer():
    n = 0
    def inner():
        nonlocal n    # rebind the enclosing function's variable
        n += 1
        return n
    return inner
```

**PEP 8 naming**, worth following because every Python codebase assumes it:

| Kind | Convention | Example |
|---|---|---|
| Variable / function / module | `snake_case` | `retry_count`, `parse_header`, `http_client` |
| Class / exception | `PascalCase` | `HttpClient`, `ValidationError` |
| Constant | `UPPER_SNAKE` | `MAX_RETRIES` |
| "Private" / internal | leading underscore | `_cache`, `_normalize()` |
| Name-mangled attribute | double leading underscore | `self.__secret` becomes `_Class__secret` |
| Avoid | shadowing built-ins | `list = []`, `id = 3`, `type = "x"` |

## 1.4 Reserved keywords

Thirty-five keywords are reserved; none can be used as an identifier. The table groups them by role
so the list is memorable rather than alphabetical.

| Group | Keywords | Purpose |
|---|---|---|
| Values | `True` `False` `None` | Singleton constants |
| Logic | `and` `or` `not` `if` `elif` `else` | Boolean short-circuit and branching |
| Loops | `for` `while` `break` `continue` `pass` | Iteration control |
| Functions | `def` `return` `lambda` `yield` | Define callables, produce values/generators |
| Classes | `class` `super` | Object definitions |
| Scope | `global` `nonlocal` `del` | Rebinding and unbinding names |
| Errors | `try` `except` `finally` `raise` `assert` | Exception handling and invariants |
| Imports | `import` `from` `as` | Module loading and aliasing |
| Context | `with` | Guaranteed cleanup via context managers |
| Async | `async` `await` | Coroutines and event-loop suspension |
| Membership | `in` `is` | Containment and identity tests |

**Soft keywords** are contextual and remain valid identifiers: `match`, `case`, `type`, `_`.
`_` also means "ignore this value" in unpacking and pattern matching.

## 1.5 Operators

| Category | Operators | Notes |
|---|---|---|
| Arithmetic | `+ - * / // % ** @` | `/` always yields `float`; `//` floors; `%` takes the sign of the divisor; `@` is matrix multiply |
| Comparison | `== != < <= > >=` | Chainable: `0 <= x < 10` means `0 <= x and x < 10` |
| Assignment | `= += -= *= /= //= %= **= &= \|= ^= >>= <<= @= :=` | `:=` is the walrus operator (assignment expression) |
| Boolean | `and or not` | Short-circuit; return an operand, not necessarily a `bool` |
| Bitwise | `& \| ^ ~ << >>` | Also set union/intersection/difference/symmetric difference on `set` |
| Membership | `in`, `not in` | `dict` tests keys; `str` tests substrings |
| Identity | `is`, `is not` | Object identity only; use for `None`, `True`, `False`, sentinels |
| Unary | `+ - ~` | Sign and bitwise NOT |
| Attribute / item | `obj.attr`, `obj[key]`, `obj[a:b]` | Calls `__getattr__`, `__getitem__` |
| Call | `f(args)` | Calls `__call__` |
| Conditional | `a if cond else b` | Expression-level if/else |
| Unpacking | `*iterable`, `**mapping` | In calls, literals, and assignment targets |

```python
7 / 2        # 3.5      true division
7 // 2       # 3        floor division
-7 // 2      # -4       floors toward negative infinity
-7 % 3       # 2        result has the divisor's sign
2 ** 10      # 1024
divmod(17, 5)  # (3, 2)

x = 5
if (n := len("hello")) > 4:   # bind and test in one expression
    print(n)                  # 5

name = input("Name: ")
label = name or "anonymous"    # `or` returns the first truthy operand
```

**Precedence**, highest to lowest — when in doubt, parenthesize:

```text
()  []  {}  .            grouping, literals, attribute access
f()                      calls
await x                  await
**                       exponent (right-associative)
+x  -x  ~x               unary
*  /  //  %  @           multiplicative
+  -                     additive
<<  >>                   shifts
&                        bitwise AND
^                        bitwise XOR
|                        bitwise OR
in  not in  is  is not  <  <=  >  >=  !=  ==    comparisons (chainable)
not x                    boolean NOT
and                      boolean AND
or                       boolean OR
a if c else b            conditional expression
lambda                   lambda
:=                       walrus
=  +=  -=  ...           assignment
```

## 1.6 Truthiness

Every object is truthy except a specific, small set. Custom classes can decide via `__bool__`
(falling back to `__len__`).

| Falsy | Truthy |
|---|---|
| `False`, `None` | Everything else, including `"0"`, `[0]`, `-1` |
| `0`, `0.0`, `0j`, `Decimal(0)`, `Fraction(0)` | Non-zero numbers |
| `""`, `b""` | Non-empty strings/bytes |
| `[]`, `()`, `{}`, `set()`, `frozenset()`, `range(0)` | Non-empty containers |

```python
if items:                 # preferred over `if len(items) > 0`
    process(items)

value = config.get("retries") or 3    # note: 0 also becomes 3
value = config["retries"] if "retries" in config else 3   # exact
```

---

# 2. Built-in Types

## 2.1 Numbers: `int`, `float`, `complex`, `bool`

`int` is **arbitrary precision** — it grows until memory runs out, so factorials and big-integer
cryptography work without a special library. `float` is a 64-bit IEEE-754 double, which means it
cannot represent most decimal fractions exactly.

```python
n = 1_000_000            # underscores are ignored in numeric literals
hex_mask = 0xFF_FF       # 65535
0b1010, 0o755, 0x1F      # 10, 493, 31

int("42"), int("ff", 16), int("0b1010", 0)   # 42, 255, 10 (base 0 auto-detects)

0.1 + 0.2                # 0.30000000000000004
round(0.1 + 0.2, 2)      # 0.3  (banker's rounding: round(2.5) == 2)
(0.1).is_integer()       # False
float("inf"), float("nan")

import math
math.isclose(0.1 + 0.2, 0.3, rel_tol=1e-9)   # True -- never compare floats with ==
```

| Method / attribute | Purpose |
|---|---|
| `int.bit_length()` | Bits needed to represent the value (without sign) |
| `int.bit_count()` | Number of set bits (3.10+) |
| `int.to_bytes(n, "big", signed=False)` | Fixed-width byte representation |
| `int.from_bytes(b, "big")` | Parse bytes back to an integer |
| `int.as_integer_ratio()` | `(n, 1)` — exact rational form |
| `float.as_integer_ratio()` | Exact fraction, e.g. `(3602879701896397, 36028797018963968)` |
| `float.hex()` | Lossless hex representation |
| `float.is_integer()` | Whether the fractional part is zero |
| `complex.real` / `.imag` | Components; use `cmath` for phase/abs of complex |

`bool` is a subclass of `int`: `True == 1`, `False == 0`, and `sum([True, False, True]) == 2`.

For **money** and exact decimal arithmetic use `decimal.Decimal`; for exact ratios use
`fractions.Fraction`. Both avoid binary floating-point error.

```python
from decimal import Decimal, ROUND_HALF_UP
price = Decimal("19.99")
tax = (price * Decimal("0.0825")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

from fractions import Fraction
Fraction(1, 3) + Fraction(1, 6)     # Fraction(1, 2)
```

## 2.2 Text: `str`

A `str` is an **immutable sequence of Unicode code points**. Indexing and `len()` count code
points, not visible characters — an emoji with a skin-tone modifier may be several code points, and
`"é"` may be one code point or two (e + combining accent).

```python
s = "Python"
s[0], s[-1]        # ('P', 'n')
s[1:4], s[::-1]    # ('yth', 'nohtyP')
len(s)             # 6
s.upper()          # 'PYTHON'  (new string; s is unchanged)
```

### Literals and escapes

| Form | Example | Meaning |
|---|---|---|
| Single / double quotes | `'a'`, `"a"` | Identical; choose to avoid escaping |
| Triple quotes | `"""multi\nline"""` | Spans lines; used for docstrings |
| Raw | `r"C:\temp"` | No escape processing (still cannot end with `\`) |
| f-string | `f"{x=:.2f}"` | Interpolates expressions at runtime (3.6+) |
| Byte string | `b"abc"` | `bytes`, not text |
| Concatenation | `"a" "b"` | Adjacent literals merge at compile time |

| Escape | Meaning | Escape | Meaning |
|---|---|---|---|
| `\n` | newline | `\\` | backslash |
| `\t` | tab | `\'` `\"` | quote |
| `\r` | carriage return | `\0` | NUL |
| `\xhh` | byte by hex | `\ooo` | byte by octal |
| `\uXXXX` | 16-bit code point | `\UXXXXXXXX` | 32-bit code point |
| `\N{NAME}` | Unicode name, e.g. `\N{GREEK SMALL LETTER PI}` | `\` at end of line | line continuation |

### f-strings (formatted string literals)

```python
name, score, ratio = "Ada", 97, 0.9123
f"{name} scored {score}"              # 'Ada scored 97'
f"{score=}"                           # 'score=97'  (debug form, 3.8+)
f"{ratio:.1%}"                        # '91.2%'
f"{name!r}"                           # "'Ada'"  repr conversion
f"{score:>6}|{name:<8}|"              # alignment and padding
f"{1234567:,}"                        # '1,234,567'
f"{255:#06x}"                         # '0x00ff'
f"{name=:>10}"                        # '      name=Ada'
```

### Format-spec mini-language

`format(value, spec)` and `f"{value:spec}"` share one grammar:

```text
[[fill]align][sign][z][#][0][width][,][.precision][type]
```

| Part | Values | Effect |
|---|---|---|
| fill / align | any char + `< > ^` | Pad left, right, centre (`*^10`) |
| sign | `+ - space` | Always show sign / only negative / space for positive |
| `#` | flag | Prefix `0b`, `0o`, `0x` for integers |
| `0` | flag | Zero-pad (equivalent to `0=` fill) |
| width | integer | Minimum field width |
| `,` / `_` | grouping | Thousands separator |
| `.precision` | integer | Digits after the point, or max string length |
| type | `b c d e f g o s x %` | Binary, char, decimal, exponent, fixed, general, octal, string, hex, percent |

### String methods (complete)

| Method | What it does |
|---|---|
| `capitalize()` | First char upper, rest lower |
| `casefold()` | Aggressive lowercase for caseless comparison (`"ß".casefold() == "ss"`) |
| `center(w, fill)` | Centre in width `w` |
| `count(sub)` | Non-overlapping occurrences |
| `encode(enc, errors)` | `str` to `bytes` (default UTF-8) |
| `endswith(suffix)` / `startswith(prefix)` | Accept a tuple of options |
| `expandtabs(size)` | Replace tabs with spaces |
| `find(sub)` / `rfind(sub)` | Index or `-1` |
| `index(sub)` / `rindex(sub)` | Index or `ValueError` |
| `format(*a, **k)` / `format_map(m)` | `{}` placeholder formatting |
| `isalnum()` `isalpha()` `isascii()` | Character-class tests |
| `isdecimal()` `isdigit()` `isnumeric()` | Progressively broader digit tests |
| `isidentifier()` | Valid Python identifier |
| `islower()` `isupper()` `istitle()` | Casing tests |
| `isprintable()` `isspace()` | Printable / whitespace-only |
| `join(iterable)` | Concatenate with separator — the fast way to build strings |
| `ljust(w)` `rjust(w)` `center(w)` | Padding |
| `lower()` `upper()` `swapcase()` `title()` | Case transforms |
| `lstrip()` `rstrip()` `strip(chars)` | Trim whitespace or given characters |
| `maketrans()` + `translate()` | Character mapping/deletion |
| `partition(sep)` / `rpartition(sep)` | `(before, sep, after)` — always 3 items |
| `removeprefix(p)` / `removesuffix(s)` | Safer than slicing (3.9+) |
| `replace(old, new, count)` | Substitution |
| `split(sep, maxsplit)` / `rsplit()` | Split into a list; no argument splits on whitespace |
| `splitlines(keepends)` | Split on line boundaries |
| `zfill(w)` | Zero-pad, keeping a leading sign |

```python
",".join(["a", "b", "c"])        # 'a,b,c'   -- use this, not += in a loop
"  padded  ".strip()             # 'padded'
"key=value=extra".partition("=") # ('key', '=', 'value=extra')
"report.pdf".removesuffix(".pdf")# 'report'
"a,b,,c".split(",")              # ['a', 'b', '', 'c']
"one  two".split()               # ['one', 'two']  (collapses whitespace)
"abc".translate(str.maketrans("abc", "xyz"))   # 'xyz'
```

Because strings are immutable, every method returns a new string. Building a large string with
`+=` in a loop is quadratic; collect parts in a list and `"".join(parts)`.

## 2.3 Binary data: `bytes`, `bytearray`, `memoryview`

`bytes` is an immutable sequence of integers 0–255; `bytearray` is its mutable twin; `memoryview`
exposes a zero-copy window into either (or into arrays). Use them for files, sockets, hashing, and
any non-text protocol.

```python
raw = b"\x00\x01hello"
raw[0]              # 0 (an int, not a one-char bytes)
raw.decode("utf-8") # '\x00\x01hello' (may raise UnicodeDecodeError)
"text".encode("utf-8")

buf = bytearray(b"abc")
buf[0] = 65         # b'Abc'
buf.extend(b"def")

with open("file.bin", "rb") as f:
    view = memoryview(f.read())
    view[0:4]       # slice without copying
```

Conversion: `bytes.fromhex("deadbeef")`, `b.hex()`, `int.from_bytes(...)`, `base64.b64encode(...)`.

## 2.4 Sequence types at a glance

| Type | Mutable | Ordered | Hashable | Literal | Best for |
|---|---|---|---|---|---|
| `list` | yes | yes | no | `[1, 2]` | General-purpose ordered collection |
| `tuple` | no | yes | yes, if contents are | `(1, 2)` | Fixed records, dict keys, multiple returns |
| `range` | no | yes | yes | `range(5)` | Lazy arithmetic sequences, loop counters |
| `str` | no | yes | yes | `"abc"` | Text |
| `bytes` | no | yes | yes | `b"abc"` | Raw binary |
| `bytearray` | yes | yes | no | `bytearray(3)` | Mutable buffers |
| `set` | yes | no | no | `{1, 2}` | Membership, deduplication |
| `frozenset` | no | no | yes | `frozenset({1})` | Set as dict key |
| `dict` | yes | insertion order | no | `{"a": 1}` | Key-value mapping |

## 2.5 `list`

```python
xs = [3, 1, 2]
xs.append(4)         # [3, 1, 2, 4]
xs.insert(0, 0)      # [0, 3, 1, 2, 4]
xs.extend([5, 6])    # concatenate another iterable (in place)
xs.pop()             # 6, removes last
xs.pop(0)            # 0, removes first -- O(n)
xs.remove(3)         # remove first value equal to 3 (ValueError if absent)
xs.sort(reverse=True)# in place, returns None
sorted(xs)           # returns a new sorted list
xs.reverse()
xs.index(2)          # first index of value
xs.count(2)
xs[1:3] = [9, 9]     # slice assignment can resize the list
```

| Method | Purpose | Complexity |
|---|---|---|
| `append(x)` | Add one item at the end | O(1) |
| `extend(it)` | Add all items from an iterable | O(k) |
| `insert(i, x)` | Insert at index | O(n) |
| `pop([i])` | Remove and return item (default last) | O(1) at end |
| `remove(x)` | Delete first occurrence of value | O(n) |
| `clear()` | Remove all items | O(n) |
| `index(x)` | First index of value, else `ValueError` | O(n) |
| `count(x)` | Occurrences | O(n) |
| `sort(key=, reverse=)` | In-place stable sort | O(n log n) |
| `reverse()` | In-place reversal | O(n) |
| `copy()` | Shallow copy | O(n) |

Slicing `xs[start:stop:step]` is O(k) and returns a new list. Negative indices count from the end;
`xs[:]` is a shallow copy.

## 2.6 `tuple`

An immutable sequence, and the idiomatic **record**. Tuple unpacking is one of Python's most-used
features.

```python
point = (3, 4)
x, y = point
x, *rest = (1, 2, 3, 4)     # x=1, rest=[2, 3, 4]
first, *middle, last = range(5)
(a, b), (c, d) = (1, 2), (3, 4)

def divmod_pair(a, b):
    return a // b, a % b     # returning a tuple

q, r = divmod_pair(17, 5)
```

The one-element tuple needs a comma: `(1,)`, not `(1)`. Methods are only `count()` and `index()`.
Use a tuple for heterogeneous fixed fields, a `list` for homogeneous growing collections, a
`dataclass`/`NamedTuple` when the record deserves field names.

## 2.7 `dict`

Mappings preserve **insertion order** (guaranteed since 3.7). Keys must be hashable. Lookup,
insert, and delete are average O(1).

```python
user = {"name": "Ada", "role": "admin"}
user["email"] = "ada@example.com"
user.get("phone", "n/a")          # default instead of KeyError
user.setdefault("active", True)   # get or insert
user.update({"role": "owner"})
role = user.pop("role")           # remove and return
k, v = user.popitem()             # remove and return last inserted pair

for key in user: ...              # iterates keys
for key, value in user.items(): ...
for value in user.values(): ...

"name" in user                    # membership tests KEYS
len(user)
merged = {**user, "extra": 1}     # 3.5+ unpacking
merged = user | {"extra": 1}      # 3.9+ merge, right side wins
user |= {"extra": 1}              # in-place merge
```

| Method | Purpose |
|---|---|
| `get(k, default=None)` | Value or default; never raises |
| `setdefault(k, default)` | Value if present, else insert default and return it |
| `pop(k[, default])` | Remove key and return value |
| `popitem()` | Remove and return a `(key, value)` pair (LIFO) |
| `keys()` / `values()` / `items()` | Live views; iterate without copying |
| `update(other)` | Merge mapping or iterable of pairs |
| `clear()` / `copy()` | Empty / shallow copy |
| `fromkeys(iterable, value)` | Class method building a dict from keys |

Views are **live**: if the dict changes, an existing view reflects it. Do not mutate a dict while
iterating it — iterate over `list(d.items())` if you must delete.

## 2.8 `set` and `frozenset`

Unordered collections of unique, hashable elements. Membership tests are average O(1) — that is the
reason to use a set even when order does not matter.

```python
tags = {"python", "cli", "python"}
len(tags)                  # 2

a, b = {1, 2, 3}, {3, 4}
a | b        # union        {1, 2, 3, 4}
a & b        # intersection {3}
a - b        # difference   {1, 2}
a ^ b        # symmetric difference {1, 2, 4}
a <= b       # subset test
a.isdisjoint(b)
```

Mutating methods: `add`, `discard` (no error), `remove` (raises `KeyError`), `pop` (arbitrary
element), `clear`, `update`, `intersection_update`, `difference_update`,
`symmetric_difference_update`. `frozenset` has the non-mutating operators only and can be a dict
key.

## 2.9 Singletons and sentinels

| Name | Meaning |
|---|---|
| `None` | Absence of a value; the implicit return of every function |
| `Ellipsis` (`...`) | Placeholder in stubs, `numpy` slicing, `match` bodies; a real singleton |
| `NotImplemented` | Returned by binary dunders to tell Python "try the other operand" |
| `object()` | A unique sentinel when `None` is a legitimate value |

```python
_MISSING = object()
def get_or_default(mapping, key, default=_MISSING):
    if key in mapping:
        return mapping[key]
    if default is _MISSING:
        raise KeyError(key)
    return default
```

## 2.10 Type conversion

| Call | Result | Example |
|---|---|---|
| `int(x)` | Integer, truncates floats | `int("12")`, `int(3.9)` → 3 |
| `float(x)` | Float | `float("1e3")` → 1000.0 |
| `complex(re, im)` | Complex | `complex(1, 2)` |
| `bool(x)` | Truthiness | `bool([])` → False |
| `str(x)` | Human-readable text (`__str__`) | `str(42)` |
| `repr(x)` | Debug representation (`__repr__`) | `repr("a")` → `"'a'"` |
| `list(it)` / `tuple(it)` / `set(it)` | Materialize an iterable | `list("abc")` |
| `dict(pairs)` / `dict(**kw)` | Mapping from pairs/keywords | `dict([("a", 1)])` |
| `frozenset(it)` | Immutable set | |
| `bytes(s, enc)` / `bytearray(n)` | Binary data | |
| `ord(c)` / `chr(n)` | Code point ↔ character | `ord("A")` → 65 |
| `bin/oct/hex(n)` | Prefixed string | `hex(255)` → `'0xff'` |
| `format(v, spec)` | Formatted string | `format(3.14159, ".2f")` |
| `json.dumps/loads` | JSON text ↔ objects | Not a type cast; see 9.5 |

`str()` is for users, `repr()` is for developers and debugging. Containers call `repr()` on their
elements, which is why `print(["a"])` shows quotes.
