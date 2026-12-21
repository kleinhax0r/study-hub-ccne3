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
---

# 3. Control Flow

## 3.1 Branching

```python
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C"

# Expression form (ternary) -- a value, not a statement
label = "pass" if score >= 50 else "fail"

# Chained comparison
if 0 <= index < len(items):
    ...
```

`elif` is not a nested `else: if`; it is one construct, so a long chain stays flat. Python has no
`switch` statement before 3.10 — use `match` or a dict dispatch table instead.

### `match` / `case` (3.10+)

Structural pattern matching. It is **not** a C-style switch: patterns can destructure sequences,
mappings, and objects, and bind names.

```python
def handle(command: str) -> None:
    match command.split():
        case ["go", direction]:                 # sequence pattern with capture
            print(f"moving {direction}")
        case ["look"] | ["l"]:                  # or-pattern
            print("looking around")
        case ["take", item, *rest]:             # star pattern captures the tail
            print(f"taking {item}, plus {len(rest)}")
        case {"action": action, **extra}:       # mapping pattern
            print(action, extra)
        case str() as text if text.startswith("!"):   # class pattern + guard
            print("command", text)
        case _:                                  # wildcard, must be last
            print("unknown")
```

Rules that trip people up:

- A bare name is a **capture**, never a comparison. `case RED:` binds anything to `RED`.
  Use `case Color.RED:` or a dotted name to compare.
- `case _:` and `case _x:` (underscore-prefixed) do not bind.
- Patterns are checked top to bottom; the first match wins, and there is no fall-through.
- Use `match` when the *shape* of the data matters. For a simple value → result mapping, a dict
  lookup is clearer and faster.

## 3.2 Loops

```python
for item in iterable:          # any iterable: list, str, dict, file, generator
    ...

for i, value in enumerate(items, start=1):   # index + value
    ...

for a, b in zip(xs, ys):       # pairwise, stops at the shorter
    ...

for key, value in mapping.items():
    ...

for i in range(0, 10, 2):      # 0, 2, 4, 6, 8
    ...

while condition:
    ...
```

| Construct | Notes |
|---|---|
| `for ... else` | `else` runs only if the loop finished without `break` — a clean "search failed" idiom |
| `while ... else` | Same rule |
| `break` | Exit the innermost loop immediately |
| `continue` | Skip to the next iteration |
| `pass` | Do nothing; a syntactic placeholder |
| `else` on `try` | Runs only if no exception occurred |

```python
for candidate in candidates:
    if candidate.is_valid():
        winner = candidate
        break
else:
    raise LookupError("no valid candidate")   # runs only when no break happened
```

**Do not mutate a list while iterating it.** Build a new list, or iterate over a copy:

```python
items = [x for x in items if x is not None]        # rebuild
for x in items[:]:                                  # iterate a copy
    if x < 0:
        items.remove(x)
```

`range` is lazy and supports `len()`, indexing, and membership in O(1): `range(0, 10**9)` costs
nothing until iterated. `enumerate`, `zip`, `reversed`, `sorted`, `map`, `filter` all return
iterators or new containers — see section 6.

## 3.3 `del`

`del` removes a **binding**, an item, or a slice. It does not free memory directly; it drops a
reference and lets the garbage collector reclaim the object if nothing else points to it.

```python
del variable
del mapping[key]
del items[2:5]
del obj.attribute
```

## 3.4 Exceptions as control flow

```python
try:
    value = int(raw)
except ValueError as exc:
    value = 0
    log.warning("bad input %r: %s", raw, exc)
except (TypeError, OverflowError):
    raise                      # re-raise the current exception unchanged
except Exception as exc:
    raise RuntimeError("conversion failed") from exc   # chain the cause
else:
    print("only runs if no exception")
finally:
    cleanup()                  # always runs, even on return/raise
```

Rules of thumb:

- Catch the **narrowest** exception you can actually handle. `except Exception: pass` hides bugs.
- `except` order matters: the first matching class wins, so put subclasses first.
- `raise ... from exc` preserves the causal chain; `raise ... from None` suppresses it.
- Bare `raise` re-raises the active exception with its original traceback.
- Prefer **EAFP** ("easier to ask forgiveness") over pre-checking when a check would race or
  duplicate work: `try: d[k]` instead of `if k in d: d[k]`.

`assert` is for developer invariants, not user input — it is removed entirely under `python -O`.
For validation, `raise ValueError(...)` explicitly.

Exception classes, `raise`, custom hierarchies, and `ExceptionGroup` are covered in section 14.

## 3.5 `with` — context managers

A `with` block guarantees cleanup: the object's `__exit__` runs even if the body raises. Use it for
files, locks, database transactions, temporary directories, and any acquire/release pair.

```python
with open("data.txt", encoding="utf-8") as f:
    text = f.read()

with threading.Lock():
    ...

with open("in.txt") as src, open("out.txt", "w") as dst:   # multiple managers
    dst.write(src.read())
```

Write your own with `contextlib.contextmanager` (section 8.10) or by defining
`__enter__`/`__exit__`. Never rely on `__del__` for cleanup; use `with` or `try/finally`.

---

# 4. Functions

## 4.1 Definition and calling

```python
def greet(name: str, greeting: str = "Hello") -> str:
    """Return a greeting. The docstring is the function's help text."""
    return f"{greeting}, {name}!"

greet("Ada")                       # positional
greet(name="Ada", greeting="Hi")   # keyword
greet("Ada", "Hi")
```

A function without `return` returns `None`. `return a, b` returns a tuple.

## 4.2 Parameter kinds (the full signature grammar)

```python
def f(pos_only, /, normal, *args, keyword_only, **kwargs):
    ...
```

| Syntax | Name | Behaviour |
|---|---|---|
| `a` | positional-or-keyword | Callable either way |
| `a, /` | positional-only | Cannot be passed by name (3.8+) |
| `*args` | variadic positional | Tuple of extra positional arguments |
| `*` | keyword-only marker | Everything after must be passed by keyword |
| `k=1` | default | Optional; evaluated **once** at definition time |
| `**kwargs` | variadic keyword | Dict of extra keyword arguments |

```python
def request(url, /, *, method="GET", timeout=30, **headers):
    ...

request("https://x", method="POST", accept="application/json")
# request(url="https://x")      -> TypeError: positional-only
```

Call-site unpacking mirrors it: `f(*items)`, `f(**mapping)`.

**The mutable-default trap** — defaults are evaluated once, at `def` time, not per call:

```python
def bad(item, bucket=[]):        # bucket is shared across every call
    bucket.append(item)
    return bucket

def good(item, bucket=None):     # sentinel pattern
    if bucket is None:
        bucket = []
    bucket.append(item)
    return bucket
```

## 4.3 Type annotations

Annotations document intent and power editors, `mypy`, `pyright`, and `pydantic`. They are **not
enforced at runtime** (except by libraries that inspect them).

```python
def mean(values: list[float], *, precision: int = 2) -> float:
    ...
```

Section 11 covers generics, `Protocol`, `TypedDict`, `Literal`, and the rest. For a quick script,
annotate public functions and skip the rest; consistency matters more than coverage.

## 4.4 Lambdas

A `lambda` is a single-expression anonymous function. It is not "better" than `def`; it is a
convenience for tiny callbacks passed inline.

```python
sorted(users, key=lambda u: (u.last_name, u.first_name))
pairs = list(map(lambda p: p[0] * p[1], points))
```

If the lambda needs a name, a conditional, or a second line, write a `def`. Assignment expressions
inside lambdas are allowed but hurt readability.

## 4.5 Closures and scope

A nested function captures variables from the enclosing scope. The capture is by **reference**, so
the value seen is the value at call time.

```python
def make_counter(start=0):
    count = start
    def increment(step=1):
        nonlocal count
        count += step
        return count
    return increment

c = make_counter(10)
c(), c(5)          # 11, 16
```

**Late-binding gotcha** in loops:

```python
funcs = [lambda: i for i in range(3)]
[x() for x in funcs]        # [2, 2, 2] -- all see the final i

funcs = [lambda i=i: i for i in range(3)]   # bind now via default argument
[x() for x in funcs]        # [0, 1, 2]
```

## 4.6 Recursion

Python has no tail-call optimization and a default recursion limit of 1000
(`sys.getrecursionlimit()`). Deep recursion raises `RecursionError`; convert to an explicit stack or
an iterative algorithm. `functools.lru_cache` turns naive recursive algorithms (Fibonacci,
memoized DP) into fast ones.

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)
```

## 4.7 Functions are objects

Functions are first-class values: pass them, store them, return them, decorate them.

```python
def apply(fn, value):
    return fn(value)

apply(str.upper, "hi")            # 'HI'
sorted(words, key=len)            # key functions take exactly one argument
```

`functools` is the toolbox for working with them:

| Tool | Use |
|---|---|
| `partial(f, *a, **k)` | Pre-fill arguments, producing a new callable |
| `reduce(f, it, init)` | Fold a sequence into one value |
| `lru_cache(maxsize=)` / `cache` | Memoize by arguments (`cache` = unbounded) |
| `cached_property` | Compute a property once per instance |
| `wraps(f)` | Preserve `__name__`, `__doc__` when writing decorators |
| `singledispatch` | Type-based dispatch to multiple implementations |
| `total_ordering` | Generate missing comparison methods from `__eq__` + one ordering |
| `cmp_to_key` | Adapt an old-style comparator to a `key=` function |

```python
from functools import partial, reduce, singledispatch

square = partial(pow, exp=2)                       # square(5) -> 25
reduce(lambda acc, x: acc * x, [1, 2, 3, 4], 1)   # 24

@singledispatch
def render(value):
    return str(value)

@render.register
def _(value: list):
    return ", ".join(map(str, value))

@render.register
def _(value: dict):
    return "; ".join(f"{k}={v}" for k, v in value.items())
```

## 4.8 Decorators

A decorator is a function that takes a function and returns a replacement. `@decorator` is just
syntax for `func = decorator(func)`.

```python
import functools, time

def timed(fn):
    @functools.wraps(fn)                 # keeps name/docstring/signature metadata
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return fn(*args, **kwargs)
        finally:
            elapsed = time.perf_counter() - start
            print(f"{fn.__name__} took {elapsed:.4f}s")
    return wrapper

@timed
def slow():
    time.sleep(0.1)
```

Decorators that take arguments need one more layer:

```python
def retry(times=3, exceptions=(Exception,)):
    def decorator(fn):
        @functools.wraps(fn)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return fn(*args, **kwargs)
                except exceptions:
                    if attempt == times:
                        raise
        return wrapper
    return decorator

@retry(times=5)
def fetch(): ...
```

Standard decorators you will meet: `@property`, `@staticmethod`, `@classmethod`,
`@functools.lru_cache`, `@contextlib.contextmanager`, `@dataclasses.dataclass`,
`@pytest.fixture`, `@typing.overload`, `@app.route` (Flask/FastAPI style).

## 4.9 Docstrings

The first string literal in a definition. Tools (`help`, Sphinx, pydoc, IDEs) read it.

```python
def parse_port(text: str, default: int = 8080) -> int:
    """Parse a TCP port from text.

    Args:
        text: Decimal port number, possibly with whitespace.
        default: Value returned when text is empty.

    Returns:
        The port as an integer in 0..65535.

    Raises:
        ValueError: If text is not a valid port number.
    """
```

Common conventions: Google style (above), NumPy style (underlined sections), reStructuredText
(`:param x:`). Pick one per project.

---

# 5. Object-Oriented Python

## 5.1 Classes and instances

```python
class Account:
    """A bank account with a balance in cents."""

    kind = "checking"                 # class attribute, shared

    def __init__(self, owner: str, balance: int = 0):
        self.owner = owner            # instance attribute
        self.balance = balance

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("amount must be positive")
        self.balance += amount

    def __repr__(self) -> str:
        return f"Account(owner={self.owner!r}, balance={self.balance})"
```

`self` is explicit and conventional (not a keyword). `__init__` initialises an already-created
instance; `__new__` creates it and is rarely needed.

## 5.2 Instance, class, and static methods

| Decorator | First argument | Can touch instance | Can touch class | Use for |
|---|---|---|---|---|
| (none) | `self` | yes | via `type(self)` | Normal behaviour |
| `@classmethod` | `cls` | no | yes | Alternative constructors, factories |
| `@staticmethod` | none | no | no | Namespaced helper; no state |

```python
class Temperature:
    def __init__(self, celsius: float):
        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, f: float) -> "Temperature":
        return cls((f - 32) * 5 / 9)

    @staticmethod
    def is_freezing(c: float) -> bool:
        return c <= 0
```

Use `"Temperature"` (or `from __future__ import annotations`) for forward references in older code;
Python 3.11+ allows `Self` from `typing`.

## 5.3 Properties

`@property` turns a method into a computed attribute with optional validation, keeping the public
API attribute-like.

```python
class Circle:
    def __init__(self, radius: float):
        self.radius = radius          # goes through the setter below

    @property
    def radius(self) -> float:
        return self._radius

    @radius.setter
    def radius(self, value: float) -> None:
        if value < 0:
            raise ValueError("radius cannot be negative")
        self._radius = value

    @property
    def area(self) -> float:          # read-only computed attribute
        return 3.141592653589793 * self._radius ** 2
```

`@cached_property` (from `functools`) computes once and stores the result on the instance.

## 5.4 Inheritance, `super`, and MRO

```python
class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        return "..."

class Dog(Animal):
    def __init__(self, name: str, breed: str):
        super().__init__(name)        # cooperative initialisation
        self.breed = breed

    def speak(self) -> str:
        return "Woof"
```

Python supports multiple inheritance. The **MRO** (method resolution order) is computed by C3
linearisation; `Cls.__mro__` shows it and `super()` follows it, not just "the parent". Diamond
hierarchies are resolvable as long as every class calls `super().__init__(...)`.

```python
class A: ...
class B(A): ...
class C(A): ...
class D(B, C): ...
D.__mro__      # (D, B, C, A, object)
```

Prefer **composition over inheritance** when the relationship is "has a" rather than "is a". Use
`abc.ABC` + `@abstractmethod` when a base class must not be instantiated directly.

```python
from abc import ABC, abstractmethod

class Repository(ABC):
    @abstractmethod
    def get(self, key: str) -> dict: ...

    @abstractmethod
    def put(self, key: str, value: dict) -> None: ...
```

## 5.5 Dunder (magic) methods

Double-underscore methods are the hooks the language calls for you. You almost never call them
directly; you implement them to make your objects behave like built-ins.

| Dunder | Triggered by | Purpose |
|---|---|---|
| `__init__` | `Cls(...)` | Initialise instance |
| `__new__` | `Cls(...)` | Allocate/create (immutable subclasses, singletons) |
| `__del__` | garbage collection | Finaliser — avoid; use `with` |
| `__repr__` | `repr(x)`, REPL | Unambiguous debug text |
| `__str__` | `str(x)`, `print` | Readable text |
| `__format__` | `format(x, spec)`, f-strings | Custom format spec |
| `__eq__` / `__ne__` | `==`, `!=` | Value equality |
| `__lt__` `__le__` `__gt__` `__ge__` | comparisons, `sort` | Ordering |
| `__hash__` | `hash()`, dict/set keys | Must agree with `__eq__` |
| `__bool__` | `if x`, `bool(x)` | Truthiness |
| `__len__` | `len(x)` | Size; also fallback truthiness |
| `__getitem__` / `__setitem__` / `__delitem__` | `x[k]`, slicing | Container protocol |
| `__contains__` | `k in x` | Membership |
| `__iter__` / `__next__` | `for`, `iter()` | Iterator protocol |
| `__reversed__` | `reversed(x)` | Reverse iteration |
| `__enter__` / `__exit__` | `with x:` | Context manager |
| `__call__` | `x(...)` | Make instances callable |
| `__getattr__` / `__getattribute__` / `__setattr__` | attribute access | Dynamic attributes (use sparingly) |
| `__get__` / `__set__` / `__set_name__` | class attribute access | Descriptors |
| `__add__` `__sub__` `__mul__` `__truediv__` … | `+ - * /` | Arithmetic; reflected forms are `__radd__`, etc. |
| `__iadd__` … | `+=` | In-place operations |
| `__neg__` `__abs__` `__invert__` | `-x`, `abs(x)`, `~x` | Unary operators |
| `__copy__` / `__deepcopy__` | `copy.copy` / `copy.deepcopy` | Custom copying |
| `__slots__` | class creation | Fixed attribute set, less memory |
| `__init_subclass__` | subclassing | Hook when a subclass is defined |
| `__class_getitem__` | `Cls[int]` | Generic aliases without `Generic` |
| `__await__` / `__aiter__` / `__anext__` / `__aenter__` / `__aexit__` | `await`, `async for`, `async with` | Async protocols |

```python
class Vector:
    __slots__ = ("x", "y")            # no __dict__, lower memory, typo-proof

    def __init__(self, x: float, y: float):
        self.x, self.y = x, y

    def __repr__(self) -> str:
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self) -> int:
        return hash((self.x, self.y))

    def __add__(self, other: "Vector") -> "Vector":
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __abs__(self) -> float:
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __len__(self) -> int:
        return 2
```

Defining `__eq__` sets `__hash__` to `None` unless you define it — that is what makes instances
unhashable by default.

## 5.6 `dataclasses` — records without boilerplate

`@dataclass` generates `__init__`, `__repr__`, and `__eq__` from annotated fields.

```python
from dataclasses import dataclass, field, asdict, replace

@dataclass(frozen=True, slots=True, order=True)
class Point:
    x: float
    y: float
    label: str = "origin"
    tags: list[str] = field(default_factory=list)   # never use a mutable default directly

p = Point(1.0, 2.0)
p2 = replace(p, y=3.0)          # copy with one field changed
asdict(p)                        # {'x': 1.0, 'y': 2.0, ...}
```

| Option | Effect |
|---|---|
| `frozen=True` | Immutable, hashable instances |
| `slots=True` | Memory-efficient, no dynamic attributes (3.10+) |
| `order=True` | Generates `<`, `<=`, `>`, `>=` |
| `kw_only=True` | All fields keyword-only |
| `eq=False` | Keep identity equality |
| `field(default_factory=...)` | Per-instance mutable default |
| `field(repr=False, compare=False)` | Exclude from repr / comparison |

`typing.NamedTuple` is the lighter alternative for immutable tuples with names; `attrs` and
`pydantic` are the third-party options when you need validation or converters.

## 5.7 Enumerations

```python
from enum import Enum, IntEnum, StrEnum, Flag, auto

class Status(Enum):
    PENDING = auto()
    ACTIVE = "active"
    DONE = 3

Status.ACTIVE.value        # 'active'
Status("active")           # Status.ACTIVE
list(Status)               # all members, in definition order

class Permission(Flag):
    READ = auto()
    WRITE = auto()
    EXEC = auto()

Permission.READ | Permission.WRITE
```

Use `StrEnum` (3.11+) when members must compare equal to their string values (JSON, CLI flags).
`IntEnum` does the same for integers.

## 5.8 `__slots__`, memory, and `copy`

Without `__slots__`, every instance carries a `__dict__` (fast, flexible, memory-heavy). With
`__slots__`, attributes are stored in fixed slots: less memory and faster attribute access, but no
new attributes and no multiple-inheritance from non-slotted bases.

`copy.copy()` is shallow (new outer object, shared inner objects); `copy.deepcopy()` recursively
copies. The same distinction applies to `list.copy()` and `dict.copy()`.

```python
import copy
grid = [[0] * 3 for _ in range(3)]   # correct: independent rows
wrong = [[0] * 3] * 3                # three references to ONE row
clone = copy.deepcopy(grid)
```

## 5.9 Protocols and duck typing

"Pythonic" polymorphism is structural: if it has `.read()`, it is file-like. `typing.Protocol`
formalises that for the type checker without requiring inheritance.

```python
from typing import Protocol

class SupportsClose(Protocol):
    def close(self) -> None: ...

def shutdown(resource: SupportsClose) -> None:
    resource.close()
```

Any object with a compatible `close` satisfies the annotation. This is the typed version of "if it
quacks like a duck".

---

# 6. Iteration, Comprehensions, and Generators

## 6.1 The iterator protocol

`iter(obj)` returns an iterator; `next(it)` yields the next item or raises `StopIteration`. A
`for` loop is exactly that dance. Any object with `__iter__` (returning an iterator) is iterable;
any object with `__next__` is an iterator.

```python
it = iter([1, 2])
next(it)      # 1
next(it)      # 2
next(it)      # StopIteration
next(it, "done")   # 'done' -- sentinel form, no exception
```

## 6.2 Comprehensions

A comprehension builds a container in one expression. It is faster and clearer than
`append` in a loop.

```python
squares = [x * x for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]
pairs = [(x, y) for x in "ab" for y in range(2)]     # nested loops, left to right
matrix = [[row[i] for row in grid] for i in range(3)]  # transpose
lookup = {name: len(name) for name in ["a", "bb"]}
unique = {x.lower() for x in words}
```

| Form | Result |
|---|---|
| `[expr for x in it if cond]` | `list` (eager) |
| `{k: v for k, v in it}` | `dict` |
| `{expr for x in it}` | `set` |
| `(expr for x in it)` | **generator** (lazy, one pass) |

Comprehensions have their own scope; the loop variable does not leak (Python 3). Readability rule:
one `for` and at most one `if` is fine; deeper nesting becomes a normal loop.

## 6.3 Generators

A function containing `yield` returns a generator: it produces values lazily, one at a time,
keeping its local state between calls. Memory stays constant regardless of sequence length.

```python
def countdown(n: int):
    while n > 0:
        yield n
        n -= 1

for value in countdown(3):
    print(value)         # 3, 2, 1

def read_lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:            # file objects are already lazy iterators
            yield line.rstrip("\n")

def pipeline(rows):
    yield from (r for r in rows if r)      # delegate to another iterable
```

| Concept | Explanation |
|---|---|
| `yield value` | Pause and emit; resume on next `next()` |
| `yield from it` | Delegate iteration, forwarding `send`/`throw` |
| `.send(v)` | Resume and make `yield` evaluate to `v` |
| `.throw(exc)` | Raise inside the generator at the pause point |
| `.close()` | Raise `GeneratorExit`; run `finally` blocks |
| Exhaustion | Raises `StopIteration`; `for` swallows it |

Generators are single-use. If you need to iterate twice, materialise with `list(...)` or use
`itertools.tee`. Generator expressions `(x for x in it)` are the inline form.

## 6.4 `itertools` — the lazy toolkit

| Function | What it does |
|---|---|
| `count(start, step)` | Infinite arithmetic progression |
| `cycle(it)` | Repeat a sequence forever |
| `repeat(x, n)` | `x` repeated `n` times (or forever) |
| `accumulate(it, func, initial=)` | Running totals (default `+`; 3.8+ `initial`) |
| `chain(*its)` / `chain.from_iterable(its)` | Concatenate lazily |
| `compress(data, selectors)` | Filter by boolean mask |
| `dropwhile(pred, it)` / `takewhile(pred, it)` | Skip / take a prefix |
| `filterfalse(pred, it)` | Keep items where predicate is false |
| `groupby(it, key)` | Consecutive groups — **sort by the key first** |
| `islice(it, start, stop, step)` | Slice a lazy iterator |
| `starmap(f, it)` | `f(*args)` for each tuple |
| `tee(it, n)` | `n` independent iterators over one source |
| `zip_longest(*its, fillvalue=)` | Zip to the longest |
| `product(*its, repeat=)` | Cartesian product |
| `permutations(it, r)` | Ordered arrangements |
| `combinations(it, r)` / `combinations_with_replacement` | Unordered selections |
| `pairwise(it)` | `(a, b), (b, c), ...` (3.10+) |
| `batched(it, n)` | Tuples of size `n` (3.12+) |

```python
from itertools import groupby, islice, chain, batched

rows = sorted(records, key=lambda r: r["dept"])
for dept, group in groupby(rows, key=lambda r: r["dept"]):
    print(dept, sum(r["hours"] for r in group))

first_ten = list(islice(infinite_stream(), 10))
```

---

# 7. Modules, Packages, and Environments

## 7.1 Import forms

```python
import json                      # module object, namespaced access
import numpy as np               # alias
from pathlib import Path         # specific names into the current namespace
from . import sibling            # relative import (inside a package)
from ..pkg.module import thing

if __name__ == "__main__":       # module is both importable and executable
    ...
```

Import rules that prevent pain:

- Imports run the **whole module** once and cache it in `sys.modules`. A second import is a lookup.
- Circular imports usually mean your module boundaries are wrong; move shared code to a third
  module, or import inside the function.
- Avoid `from module import *` — it hides names and breaks static analysis.
- Put imports at the top, standard library first, then third-party, then local, separated by blank
  lines (PEP 8). Local imports inside functions are acceptable to break cycles or defer cost.
- A directory becomes a package with `__init__.py` (namespace packages work without it, but the
  explicit file is clearer). `__init__.py` runs on import; keep it light.

```text
project/
├── pyproject.toml
├── src/
│   └── myapp/
│       ├── __init__.py        # package marker, maybe re-exports
│       ├── __main__.py        # enables `python -m myapp`
│       ├── cli.py
│       └── core/
│           ├── __init__.py
│           └── models.py
└── tests/
    └── test_models.py
```

## 7.2 `sys.path` and where imports come from

`sys.path` is a list of directories searched in order: the script's directory (or `''` for the
REPL), then `PYTHONPATH`, then the standard library, then `site-packages`. Print it to debug
"module not found". Never rely on editing `sys.path` in application code; install the package or
run with `python -m`.

## 7.3 Virtual environments and `pip`

A virtual environment isolates dependencies per project. Always use one.

```bash
python -m venv .venv                 # create
.venv\Scripts\activate               # Windows (PowerShell)
source .venv/bin/activate            # macOS / Linux

python -m pip install requests       # install
python -m pip install -r requirements.txt
python -m pip list                   # installed packages
python -m pip freeze > requirements.txt
python -m pip show requests          # metadata, location
python -m pip uninstall requests
python -m pip install -e .           # editable install of the current project
```

| Command | Purpose |
|---|---|
| `python -m pip install pkg==1.2.3` | Exact version |
| `python -m pip install "pkg>=1.2,<2"` | Version range |
| `python -m pip install --upgrade pkg` | Upgrade |
| `python -m pip download` | Fetch wheels without installing |
| `python -m pip check` | Verify dependency consistency |

`uv` and `poetry` are faster/more structured alternatives; they still read `pyproject.toml`.

## 7.4 Packaging with `pyproject.toml`

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "myapp"
version = "0.1.0"
description = "Example application"
readme = "README.md"
requires-python = ">=3.10"
dependencies = ["requests>=2.31", "click>=8"]

[project.optional-dependencies]
dev = ["pytest", "ruff", "mypy"]

[project.scripts]
myapp = "myapp.cli:main"

[tool.pytest.ini_options]
testpaths = ["tests"]

[tool.ruff]
line-length = 100
```

```bash
python -m build          # sdist + wheel into dist/
python -m twine upload dist/*
```

## 7.5 The module attributes worth knowing

| Attribute | Meaning |
|---|---|
| `__name__` | Module name; `"__main__"` when run directly |
| `__file__` | Path to the source file (may be absent in frozen apps) |
| `__doc__` | Module docstring |
| `__dict__` | Module namespace |
| `__all__` | Names exported by `from module import *` |
| `__package__` | Package name for relative imports |
| `__version__` | Conventional version string (set it yourself) |
---

# 8. Standard Library Tour

The standard library is the reason Python ships with "batteries included". The tables below group
modules by **task**, not alphabet, and list the calls you will actually use.

## 8.1 Text processing

### `re` — regular expressions

| Call | Purpose |
|---|---|
| `re.search(p, s)` | First match anywhere → `Match` or `None` |
| `re.match(p, s)` | Match only at the start |
| `re.fullmatch(p, s)` | The whole string must match |
| `re.findall(p, s)` | List of all matches (strings or tuples) |
| `re.finditer(p, s)` | Iterator of `Match` objects (positions, groups) |
| `re.sub(p, repl, s, count=0)` | Replace; `repl` may be a function |
| `re.subn(...)` | `(new_string, number_of_subs)` |
| `re.split(p, s)` | Split on a pattern |
| `re.compile(p, flags)` | Pre-compile for reuse and readability |
| `re.escape(text)` | Escape metacharacters for a literal match |

```python
import re

pattern = re.compile(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})")
m = pattern.search("released 2026-12-03")
if m:
    m.group(0)        # '2026-12-03'  whole match
    m.group("year")   # '2026'
    m.groups()        # ('2026', '12', '03')
    m.groupdict()     # {'year': '2026', ...}
    m.start(), m.end()  # 9, 19
```

| Syntax | Meaning |
|---|---|
| `.` | Any character except newline (unless `DOTALL`) |
| `^` `$` | Start / end of string (or line with `MULTILINE`) |
| `\d \D` | Digit / non-digit |
| `\w \W` | Word char `[A-Za-z0-9_]` / non-word |
| `\s \S` | Whitespace / non-whitespace |
| `\b \B` | Word boundary / non-boundary |
| `[abc]` `[^abc]` `[a-z]` | Character class, negation, range |
| `*` `+` `?` `{m,n}` | 0+, 1+, 0/1, explicit repetition (greedy) |
| `*?` `+?` `??` | Non-greedy variants |
| `(...)` | Capturing group |
| `(?:...)` | Non-capturing group |
| `(?P<name>...)` | Named group |
| `(?=...)` `(?!...)` | Lookahead |
| `(?<=...)` `(?<!...)` | Lookbehind |
| `A or B` | Alternation (written with a vertical bar) |

Flags: `re.IGNORECASE` (`I`), `re.MULTILINE` (`M`), `re.DOTALL` (`S`), `re.VERBOSE` (`X`),
`re.ASCII` (`A`). Combine with `re.I | re.M`.

```python
text = "Ada: 36, Grace: 45"
pairs = re.findall(r"(\w+): (\d+)", text)      # [('Ada', '36'), ('Grace', '45')]
clean = re.sub(r"\s+", " ", text).strip()
words = re.split(r"[,;]\s*", "a, b; c")
```

Prefer plain `str` methods (`split`, `startswith`, `replace`) when they suffice — regexes are for
patterns, and they are slower and harder to read.

### Other text modules

| Module | Use |
|---|---|
| `string` | `string.ascii_letters`, `digits`, `punctuation`, `Template` for safe substitution |
| `textwrap` | `wrap`, `fill`, `dedent`, `indent`, `shorten` — docstrings and CLI output |
| `difflib` | `SequenceMatcher`, `get_close_matches` (fuzzy suggestions), unified diffs |
| `unicodedata` | `normalize("NFKC", s)`, `category(c)`, `name(c)` — accents, identifiers |
| `fnmatch` | Shell-style wildcard matching (`*.txt`) |
| `csv` | Delimited text — see 9.5 |
| `json` | Structured text — see 9.5 |

```python
import textwrap
print(textwrap.fill("long prose ...", width=72))
print(textwrap.dedent("""\
    line one
    line two
"""))
```

## 8.2 Numbers, statistics, and randomness

| Module | Key calls |
|---|---|
| `math` | `sqrt`, `cbrt`, `pow`, `log`, `log2`, `log10`, `exp`, `sin`, `cos`, `tan`, `asin`, `atan2`, `degrees`, `radians`, `ceil`, `floor`, `trunc`, `fabs`, `fmod`, `gcd`, `lcm`, `isqrt`, `factorial`, `comb`, `perm`, `hypot`, `inf`, `nan`, `pi`, `e`, `tau`, `isclose`, `dist`, `prod`, `sumprod` (3.12) |
| `statistics` | `mean`, `fmean`, `median`, `median_low/high`, `mode`, `multimode`, `variance`, `stdev`, `pstdev`, `quantiles`, `correlation`, `linear_regression` |
| `random` | `random`, `uniform`, `randint`, `randrange`, `choice`, `choices`, `sample`, `shuffle`, `seed`, `gauss`, `betavariate` |
| `secrets` | `token_hex`, `token_urlsafe`, `randbelow`, `choice` — **cryptographically secure** |
| `decimal` | `Decimal`, contexts, `quantize`, `ROUND_HALF_UP` |
| `fractions` | `Fraction` exact rational arithmetic |
| `numbers` | Abstract base classes `Number`, `Integral`, `Real` for `isinstance` checks |
| `cmath` | Complex-aware `sqrt`, `phase`, `polar`, `rect` |

```python
import random, secrets, statistics

random.seed(42)                       # reproducible experiments only
random.choice(["red", "green"])
random.sample(range(100), k=5)        # without replacement
random.shuffle(deck)
statistics.mean([1, 2, 3, 4])         # 2.5
statistics.median_low([1, 2, 3, 4])   # 2

secrets.token_hex(16)                 # password reset tokens, API keys
secrets.token_urlsafe(32)             # URL-safe random string
```

Never use `random` for passwords, tokens, or anything security-related — use `secrets`.

## 8.3 Dates and times

| Type | Meaning |
|---|---|
| `datetime.datetime` | Date + time (+ optional `tzinfo`) |
| `datetime.date` | Calendar date |
| `datetime.time` | Time of day |
| `datetime.timedelta` | Duration / difference between datetimes |
| `datetime.timezone` | Fixed UTC offset |
| `zoneinfo.ZoneInfo` | IANA time zone database (3.9+) |

```python
from datetime import datetime, date, time, timedelta, timezone
from zoneinfo import ZoneInfo

now = datetime.now()                                   # naive local time
utc = datetime.now(timezone.utc)                      # aware, correct for storage
tokyo = datetime.now(ZoneInfo("Asia/Tokyo"))

iso = utc.isoformat()                                 # '2026-12-03T10:15:30+00:00'
parsed = datetime.fromisoformat(iso)                  # round-trips ISO 8601
stamp = datetime.strptime("03/12/2026", "%d/%m/%Y")   # parse custom format
label = stamp.strftime("%A, %d %B %Y")                # format custom
utc.timestamp()                                       # POSIX seconds (float)
datetime.fromtimestamp(0, timezone.utc)               # epoch

tomorrow = date.today() + timedelta(days=1)
age = (datetime.now(timezone.utc) - utc).days
```

| Format code | Meaning | Format code | Meaning |
|---|---|---|---|
| `%Y` `%y` | 2026 / 26 | `%H` `%I` | 24h / 12h |
| `%m` | Month 01–12 | `%M` `%S` | Minute, second |
| `%d` | Day 01–31 | `%f` | Microseconds |
| `%b` `%B` | Dec / December | `%p` | AM/PM |
| `%a` `%A` | Thu / Thursday | `%z` `%Z` | Offset / zone name |
| `%j` | Day of year | `%U` `%W` | Week number |

Rules: store UTC, convert for display; keep datetimes **aware** (with `tzinfo`) or consistently
naive, never mixed; use `timedelta` for arithmetic, not manual seconds. `calendar` provides
`monthrange`, `calendar.month()`, and `is_leap`.

## 8.4 Collections and algorithms

### `collections`

| Type | Purpose |
|---|---|
| `deque` | Double-ended queue; O(1) `append`/`appendleft`/`popleft`; `maxlen` ring buffer |
| `Counter` | Multiset / frequency table; `most_common(n)`, `+`, `-`, `&`, `total()` |
| `defaultdict(factory)` | Dict that inserts a default on missing key access |
| `OrderedDict` | Insertion-ordered dict with `move_to_end`, `popitem(last=False)` |
| `namedtuple` | Tuple subclass with named fields; `_asdict()`, `_replace()` |
| `ChainMap(*maps)` | Layered lookup (CLI args over config over defaults) |
| `UserDict` / `UserList` / `UserString` | Subclassable wrappers around built-ins |

```python
from collections import Counter, defaultdict, deque, namedtuple

counts = Counter("mississippi")
counts.most_common(2)          # [('i', 4), ('s', 4)]

groups = defaultdict(list)
for word in words:
    groups[word[0]].append(word)

recent = deque(maxlen=3)
recent.extend([1, 2, 3, 4])    # deque([2, 3, 4], maxlen=3)

Point = namedtuple("Point", "x y")
p = Point(1, 2)
p.x, p._asdict(), p._replace(x=5)
```

### `heapq`, `bisect`, `array`

| Module | Use |
|---|---|
| `heapq` | Min-heap on a plain list: `heappush`, `heappop`, `heapify`, `nsmallest`, `nlargest`, `heappushpop` |
| `bisect` | Binary search on a sorted list: `bisect_left`, `bisect_right`, `insort` |
| `array` | Compact homogeneous numeric arrays (`array("d", ...)`) |
| `queue` | Thread-safe `Queue`, `LifoQueue`, `PriorityQueue` |

```python
import heapq, bisect

heap = [5, 1, 3]
heapq.heapify(heap)
heapq.heappush(heap, 2)
heapq.heappop(heap)                 # 1
heapq.nlargest(2, [10, 4, 7])       # [10, 7]

sorted_ids = [1, 3, 5, 7]
bisect.bisect_left(sorted_ids, 4)   # 2  insertion index
```

For top-N use `heapq.nlargest(n, it)` rather than sorting everything. For priority queues of
tuples, the first element is the priority; add a monotonic counter to break ties between
incomparable objects.

## 8.5 Files, paths, and the operating system

### `pathlib` — the modern path API

```python
from pathlib import Path

root = Path.cwd()
data = root / "data" / "input.csv"      # the / operator joins
data.exists(), data.is_file(), data.is_dir()
data.name, data.stem, data.suffix, data.suffixes
data.parent, list(data.parents)
data.resolve()                           # absolute, symlinks resolved
data.with_suffix(".json")                # swap extension
data.with_name("other.csv")

data.read_text(encoding="utf-8")
data.write_text("hello", encoding="utf-8")
data.read_bytes()
data.write_bytes(b"\x00")

for path in root.glob("**/*.py"):        # recursive glob
    ...
for path in root.rglob("*.md"):
    ...
root.mkdir(parents=True, exist_ok=True)
data.unlink(missing_ok=True)
data.rename(target)
data.stat().st_size
```

| Method | Purpose |
|---|---|
| `Path.cwd()` / `Path.home()` | Current directory / user home |
| `iterdir()` | Iterate directory entries |
| `glob(pat)` / `rglob(pat)` | Pattern search (recursive with `rglob`) |
| `walk()` | Recursive iteration (3.12) |
| `touch()` | Create empty file / update mtime |
| `open(mode)` | Same as built-in `open` |
| `is_symlink()`, `is_absolute()` | Path predicates |
| `relative_to(other)` | Compute a relative path |
| `as_posix()` | Forward-slash string for URLs/logs |

`os.path` still works and is fine in legacy code: `join`, `basename`, `dirname`, `splitext`,
`exists`, `isfile`, `isdir`, `abspath`, `expanduser`. Prefer `pathlib` in new code.

### `os` and `shutil`

| Call | Purpose |
|---|---|
| `os.getcwd()` / `os.chdir(p)` | Working directory |
| `os.listdir(p)` | Entry names (prefer `Path.iterdir`) |
| `os.makedirs(p, exist_ok=True)` | Recursive mkdir |
| `os.remove` / `os.rmdir` / `os.renames` | Delete file / empty dir / rename |
| `os.walk(top)` | Recursive `(dirpath, dirnames, filenames)` |
| `os.environ` / `os.getenv(k, d)` | Environment variables |
| `os.stat(p)` | Metadata (size, mtime, mode) |
| `os.cpu_count()` | Logical CPUs |
| `os.urandom(n)` | Secure random bytes |
| `os.sep` / `os.linesep` | Platform separators |
| `shutil.copy` / `copy2` | Copy file (copy2 preserves metadata) |
| `shutil.copytree` / `rmtree` | Copy/remove directory trees |
| `shutil.move` | Move file or directory |
| `shutil.which(cmd)` | Locate an executable on `PATH` |
| `shutil.disk_usage(p)` | Total/used/free bytes |
| `shutil.make_archive` / `unpack_archive` | Zip/tar archives |

```python
import os, shutil
from pathlib import Path

for dirpath, dirnames, filenames in os.walk("."):
    dirnames[:] = [d for d in dirnames if d != ".git"]   # prune in place
    for name in filenames:
        if name.endswith(".log"):
            os.remove(os.path.join(dirpath, name))

shutil.copy2("a.csv", "backup/a.csv")
shutil.rmtree("build", ignore_errors=True)
```

### `tempfile` and `glob`

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    path = Path(tmp) / "scratch.txt"
    path.write_text("temp", encoding="utf-8")

fd, name = tempfile.mkstemp(suffix=".csv")   # caller must close/remove
handle = tempfile.NamedTemporaryFile("w+", delete=False, encoding="utf-8")
```

`glob.glob("**/*.py", recursive=True)` exists, but `Path.glob`/`rglob` is cleaner.

## 8.6 Serialization, config, and persistence

| Module | Format | Use |
|---|---|---|
| `json` | Text, universal | APIs, config, logs |
| `csv` | Tabular text | Spreadsheets, exports |
| `pickle` | Python binary | Caching trusted objects; **never** untrusted input |
| `sqlite3` | Embedded SQL database | Local persistence, tests |
| `configparser` | INI | Legacy app config |
| `tomllib` | TOML (read-only, 3.11+) | `pyproject.toml` |
| `struct` | Binary packing | Protocols, file headers |
| `shelve` / `dbm` | Key-value files | Simple persistent dicts |

```python
import json

with open("config.json", encoding="utf-8") as f:
    config = json.load(f)

json.dump(config, open("out.json", "w", encoding="utf-8"), indent=2)
text = json.dumps({"a": 1}, separators=(",", ":"))
obj = json.loads(text)

# Custom types
class Point:
    def __init__(self, x, y): self.x, self.y = x, y

json.dumps(Point(1, 2), default=lambda o: o.__dict__)
```

`json` handles `dict`, `list`, `str`, `int`, `float`, `bool`, `None`; keys become strings; tuples
become lists; `NaN`/`Infinity` are emitted non-standard unless `allow_nan=False`.

```python
import csv

with open("rows.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row["name"], row["email"])

with open("out.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "score"])
    writer.writerows([("Ada", 97), ("Grace", 95)])
```

```python
import sqlite3

with sqlite3.connect("app.db") as conn:        # commits on success, rolls back on error
    conn.execute("CREATE TABLE IF NOT EXISTS note (id INTEGER PRIMARY KEY, body TEXT)")
    conn.execute("INSERT INTO note (body) VALUES (?)", ("hello",))   # parameterised
    rows = conn.execute("SELECT id, body FROM note").fetchall()
```

Always use `?` placeholders — string-formatted SQL is an injection vulnerability. `sqlite3` is
synchronous; for concurrency use a connection per thread or a wrapper library.

## 8.7 Archives, compression, and hashing

| Module | Purpose |
|---|---|
| `zipfile` | Read/write `.zip` |
| `tarfile` | Read/write `.tar`, `.tar.gz`, `.tar.bz2`, `.tar.xz` |
| `gzip` / `bz2` / `lzma` | Single-file compression streams |
| `zlib` | Raw DEFLATE primitives |
| `compression.zstd` | Zstandard (3.14+) |
| `hashlib` | SHA-256, SHA-1, MD5, BLAKE2 — digests |
| `hmac` | Keyed message authentication |
| `base64` | Binary to ASCII (email, data URLs, tokens) |
| `uuid` | `uuid4()` random, `uuid1()` time-based |

```python
import hashlib, hmac, zipfile, shutil

digest = hashlib.sha256(b"payload").hexdigest()
hmac.new(b"key", b"msg", hashlib.sha256).hexdigest()
hashlib.file_digest(open("big.bin", "rb"), "sha256").hexdigest()   # 3.11+

with zipfile.ZipFile("out.zip", "w", zipfile.ZIP_DEFLATED) as zf:
    zf.write("report.pdf", arcname="report.pdf")

shutil.make_archive("backup", "zip", "data/")     # whole tree
```

MD5 and SHA-1 are broken for security; use SHA-256 or BLAKE2. For passwords, use `hashlib.scrypt`
or a dedicated library (argon2), never a plain hash.

## 8.8 Command-line interfaces

```python
import argparse

parser = argparse.ArgumentParser(prog="myapp", description="Process files.")
parser.add_argument("inputs", nargs="+", help="files to process")
parser.add_argument("-o", "--output", default="out.txt")
parser.add_argument("-v", "--verbose", action="count", default=0)
parser.add_argument("--format", choices=["text", "json"], default="text")
parser.add_argument("--dry-run", action="store_true")

args = parser.parse_args()
if args.verbose:
    print(args)
```

| `argparse` feature | Use |
|---|---|
| `nargs="?"` / `"*"` / `"+"` | Optional / any / one-or-more positionals |
| `action="store_true"` / `"count"` | Flags |
| `type=int` / `type=Path` | Automatic conversion, errors handled |
| `choices=[...]` | Validate allowed values |
| `default=` / `required=` | Defaults and required options |
| `parser.add_subparsers()` | `git commit` style commands |
| `--help` | Generated automatically |

Alternatives: `click`, `typer`, `docopt`. For tiny scripts, `sys.argv[1:]` is enough.

## 8.9 Networking and the web

| Module | Purpose |
|---|---|
| `urllib.request` | Fetch URLs with the stdlib |
| `urllib.parse` | `urlparse`, `urlencode`, `quote`, `parse_qs`, `urljoin` |
| `http.client` | Low-level HTTP |
| `http.server` | Instant static file server (`python -m http.server 8000`) |
| `socket` | TCP/UDP sockets |
| `ssl` | TLS contexts |
| `smtplib` + `email` | Send mail |
| `json` | API payloads |
| `asyncio` | Async networking — section 12 |

```python
from urllib.parse import urlencode, urlparse, parse_qs
from urllib.request import urlopen

query = urlencode({"q": "python", "page": 2})
with urlopen(f"https://example.com/search?{query}", timeout=10) as resp:
    body = resp.read().decode("utf-8")
    status = resp.status

parts = urlparse("https://example.com/a/b?x=1#frag")
parts.scheme, parts.netloc, parts.path, parse_qs(parts.query)
```

For real HTTP work use `requests` or `httpx`; they handle sessions, retries, JSON, and redirects
with far less code.

## 8.10 Context and utility modules

| Module | Key calls |
|---|---|
| `contextlib` | `contextmanager`, `suppress`, `closing`, `ExitStack`, `redirect_stdout`, `nullcontext`, `asynccontextmanager` |
| `copy` | `copy`, `deepcopy` |
| `pprint` | `pprint`, `pformat` — readable nested structures |
| `inspect` | `signature`, `getsource`, `getmembers`, `isfunction`, `iscoroutine`, `get_annotations` |
| `traceback` | `format_exc`, `print_exc`, `format_exception` |
| `warnings` | `warn`, `filterwarnings`, `simplefilter` |
| `atexit` | Register shutdown callbacks |
| `signal` | Handle SIGINT/SIGTERM (Unix-centric) |
| `platform` | `system`, `release`, `python_version`, `machine` |
| `getpass` | Prompt without echo |
| `shlex` | Shell-like argument splitting/quoting |
| `dataclasses` | Covered in 5.6 |
| `enum` | Covered in 5.7 |

```python
from contextlib import contextmanager, suppress

@contextmanager
def transaction(conn):
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise

with suppress(FileNotFoundError):
    Path("cache.json").unlink()

with open("log.txt", "w") as f, contextlib.redirect_stdout(f):
    print("captured")
```

---

# 9. Files, I/O, and Encodings

## 9.1 `open()` in full

```python
open(file, mode="r", buffering=-1, encoding=None, errors=None,
     newline=None, closefd=True, opener=None)
```

| Argument | Meaning |
|---|---|
| `mode` | `r` read, `w` truncate/write, `a` append, `x` exclusive create, `+` update, `b` binary, `t` text (default) |
| `encoding` | Text codec; **always set it** (`"utf-8"`) for portability |
| `errors` | `"strict"` (default), `"ignore"`, `"replace"`, `"backslashreplace"` |
| `newline` | `None` universal, `""` no translation, `"\n"` explicit |
| `buffering` | `-1` default, `0` unbuffered (binary only), `>1` size |

| Mode | Reads | Writes | Creates | Truncates |
|---|---|---|---|---|
| `r` | yes | no | no | no |
| `w` | no | yes | yes | yes |
| `a` | no | yes (append) | yes | no |
| `x` | no | yes | yes | fails if exists |
| `r+` | yes | yes | no | no |

Always use `with`; without it, files close on garbage collection, which is not deterministic and
leaks descriptors in long-running processes.

## 9.2 Reading and writing patterns

```python
# Whole file
text = Path("notes.txt").read_text(encoding="utf-8")
Path("copy.txt").write_text(text, encoding="utf-8")

# Line by line -- memory-efficient
with open("big.log", encoding="utf-8") as f:
    for line in f:
        process(line.rstrip("\n"))

# Chunks (binary)
with open("video.mp4", "rb") as src, open("copy.mp4", "wb") as dst:
    while chunk := src.read(1024 * 1024):
        dst.write(chunk)

# CSV/JSON: use the modules, not manual splitting
```

`read()` returns the whole remainder; `read(n)` at most `n` characters/bytes; `readline()`;
`readlines()` (avoid for large files). `writelines()` does not add newlines.

## 9.3 Encodings — the short version

Text is Unicode; files and sockets are bytes. `encode()`/`decode()` convert. UTF-8 is the default in
most of the world and the only sane choice for new files. On Windows, the legacy default is
`cp1252`, so an unqualified `open()` can fail on accented text — pass `encoding="utf-8"` explicitly.

```python
"café".encode("utf-8")            # b'caf\xc3\xa9'
b"caf\xc3\xa9".decode("utf-8")    # 'café'
open("f.txt", encoding="utf-8", errors="replace")
```

`sys.stdout.reconfigure(encoding="utf-8")` fixes console output on legacy Windows terminals.
For normalization (é as one code point vs two), use `unicodedata.normalize("NFC", s)`.

## 9.4 Binary vs text

| Text mode | Binary mode |
|---|---|
| Returns `str`, accepts `str` | Returns `bytes`, accepts bytes-like |
| Applies an encoding | No encoding |
| Translates newlines | No translation |
| Use for `.txt`, `.csv`, `.json` | Use for images, archives, executables, protocols |

`struct` packs fixed binary records:

```python
import struct
packed = struct.pack("<I2s", 42, b"hi")   # little-endian uint + 2-byte string
value, tag = struct.unpack("<I2s", packed)
```

## 9.5 JSON, CSV, SQLite — practical notes

- `json.loads` accepts `str`/`bytes`; `json.load` takes a file object.
- `indent=` pretty-prints; `sort_keys=True` stabilises diffs; `ensure_ascii=False` keeps accents.
- CSV dialects vary: `csv.reader(f, delimiter=";")`, `csv.Sniffer().sniff(sample)`.
- Open CSV files with `newline=""` to avoid doubled line endings on Windows.
- SQLite: one connection per thread, `conn.row_factory = sqlite3.Row` for dict-like rows,
  `executemany` for bulk inserts, wrap bulk writes in a transaction.

```python
import sqlite3
conn = sqlite3.connect("app.db")
conn.row_factory = sqlite3.Row
with conn:
    conn.executemany("INSERT INTO t (a, b) VALUES (?, ?)", [(1, "x"), (2, "y")])
for row in conn.execute("SELECT * FROM t"):
    print(row["a"], row["b"])
```

## 9.6 `sys.stdin`, `stdout`, `stderr`

```python
import sys

for line in sys.stdin:                 # pipe-friendly
    print(line.rstrip(), file=sys.stderr)
sys.exit(1)                            # status code to the shell
```

Use `print(..., file=sys.stderr)` for diagnostics so that piped stdout stays clean. `sys.exit(0)`
means success; any non-zero value is an error, visible as `$?` / `%ERRORLEVEL%`.
---

# 10. Every Built-in Function

These seventy-odd names are always available, no import required. That is why shadowing them
(`list = []`) is so damaging: you lose the function for the rest of the scope.

## 10.1 Numbers and math

| Function | What it does |
|---|---|
| `abs(x)` | Absolute value; calls `__abs__` |
| `divmod(a, b)` | `(a // b, a % b)` in one pass |
| `pow(base, exp, mod=None)` | Power; with `mod`, fast modular exponentiation |
| `round(number, ndigits=None)` | Round to `ndigits`; banker's rounding at .5; no digits → `int` |
| `bin(x)` `oct(x)` `hex(x)` | Prefixed base-2/8/16 strings |
| `int(x=0)` `int(x, base=10)` | Integer conversion / parsing |
| `float(x=0.0)` | Float conversion; accepts `"inf"`, `"nan"`, `"1e-3"` |
| `complex(real=0, imag=0)` | Complex number |
| `bool(x=False)` | Truthiness as `True`/`False` |
| `sum(iterable, start=0)` | Sum; use `math.fsum` for accurate floats |
| `min(...)` `max(...)` | Smallest/largest; accept `key=`, `default=` for one iterable |
| `hash(obj)` | Hash value; equal objects must hash equally |
| `chr(i)` / `ord(c)` | Code point ↔ one-character string |

```python
max(words, key=len)
min(readings, default=0)
sum(row[1] for row in rows)
pow(2, 100, 1_000_000_007)      # modular exponent, exact and fast
```

## 10.2 Sequences, iteration, and collections

| Function | What it does |
|---|---|
| `len(s)` | Number of items; calls `__len__` |
| `iter(obj[, sentinel])` | Get an iterator; sentinel form calls until it matches |
| `next(it[, default])` | Advance one step; `StopIteration` or default |
| `aiter(async_it)` / `anext(async_it)` | Async equivalents (3.10+) |
| `enumerate(it, start=0)` | `(index, item)` pairs |
| `zip(*its, strict=False)` | Parallel iteration; `strict=True` errors on length mismatch (3.10+) |
| `reversed(seq)` | Reverse iterator (needs `__reversed__` or sequence protocol) |
| `sorted(it, *, key=None, reverse=False)` | New sorted list; stable |
| `list([it])` `tuple([it])` `set([it])` `frozenset([it])` | Constructors / materialisers |
| `dict(...)` | From mapping, pairs, or keywords |
| `range(stop)` / `range(start, stop[, step])` | Lazy integer sequence |
| `slice(start, stop[, step])` | Slice object for `obj[slice(...)]` |
| `all(it)` / `any(it)` | Universal / existential truth test (short-circuits) |
| `map(f, *its)` / `filter(pred, it)` | Lazy transforms (comprehensions usually read better) |
| `sum`, `min`, `max` | Folds (above) |
| `memoryview(obj)` | Zero-copy view of a buffer |

```python
all(x > 0 for x in values)       # every value positive
any(x is None for x in values)   # at least one None
list(zip([1, 2], "ab", strict=True))
```

`all([])` is `True` and `any([])` is `False` — vacuous truth, and a frequent source of surprise.

## 10.3 Objects, attributes, and classes

| Function | What it does |
|---|---|
| `type(obj)` | Class of an object; `type(name, bases, dict)` creates a class dynamically |
| `isinstance(obj, cls_or_tuple)` | Includes subclasses; preferred over `type(x) is T` |
| `issubclass(cls, cls_or_tuple)` | Subclass test |
| `object()` | Base object; also a unique sentinel |
| `getattr(obj, name[, default])` | Attribute by name; `getattr` with default avoids `AttributeError` |
| `setattr(obj, name, value)` | Set attribute by name |
| `hasattr(obj, name)` | `True` if attribute access succeeds |
| `delattr(obj, name)` | Delete attribute |
| `property(fget, fset, fdel, doc)` | Create a property / `@property` |
| `classmethod(fn)` / `staticmethod(fn)` | Method descriptors |
| `super([type[, obj]])` | Next class in the MRO |
| `callable(obj)` | Whether `obj()` is legal |
| `vars([obj])` | `__dict__` of a module/class/instance |
| `dir([obj])` | Attribute names (mostly for exploration) |
| `id(obj)` | Identity (memory address in CPython) |
| `repr(obj)` / `ascii(obj)` | Unambiguous text; `ascii` escapes non-ASCII |

## 10.4 Input, output, and execution

| Function | What it does |
|---|---|
| `print(*objs, sep=" ", end="\n", file=sys.stdout, flush=False)` | Write to a stream |
| `input([prompt])` | Read a line from stdin, returns `str` |
| `open(...)` | Open a file (section 9.1) |
| `format(value, spec="")` | Apply a format spec |
| `compile(src, file, mode)` | Pre-compile source to a code object |
| `eval(expr, globals, locals)` | Evaluate a string expression — **never on untrusted input** |
| `exec(code, globals, locals)` | Execute statements — same warning |
| `globals()` / `locals()` | Current namespace dictionaries |
| `breakpoint()` | Enter `pdb` (respects `PYTHONBREAKPOINT`) |
| `help([obj])` | Interactive documentation |
| `__import__(name, ...)` | Low-level import (use `importlib` instead) |

```python
print("a", "b", sep=", ", end="!\n")
print(f"{3.14159:>8.2f}")

answer = eval("2 + 3")           # okay for a calculator toy
exec("x = 10")                   # injects into the namespace
```

`eval`/`exec` on user input is remote code execution. There is no safe sandbox in the standard
library.

## 10.5 Functional and numeric helpers

| Function | What it does |
|---|---|
| `map` / `filter` | Lazy element-wise transform / selection |
| `sorted` | Stable ordering with `key` |
| `sum` / `min` / `max` | Aggregation |
| `abs` / `round` / `pow` / `divmod` | Arithmetic |
| `zip` / `enumerate` | Pairing and indexing |
| `iter` / `next` | Manual iteration |

## 10.6 Table of built-in constants

`True`, `False`, `None`, `NotImplemented`, `Ellipsis` (`...`), plus `__debug__` (False under `-O`).
`NotImplemented` is not an error value — return it from a dunder when your type cannot handle the
other operand and Python should try the reflected operation.

---

# 11. Type Hints and Static Typing

Type hints are optional metadata, checked by external tools (`mypy`, `pyright`, IDEs) and used at
runtime by frameworks such as FastAPI and pydantic. CPython itself ignores them (with one caveat:
annotations on local variables are never evaluated).

```python
from typing import Optional, Union

def find_user(user_id: int) -> Optional[dict[str, str]]:
    ...

# 3.10+ union syntax
def find_user(user_id: int) -> dict[str, str] | None:
    ...
```

| Annotation | Meaning |
|---|---|
| `int`, `str`, `bool` | Exact usable types |
| `list[int]`, `dict[str, int]`, `set[str]`, `tuple[int, ...]` | Parameterised containers (3.9+) |
| `tuple[int, str]` | Fixed-length, per-position types |
| `X \| None` / `Optional[X]` | May be missing |
| `Union[A, B]` / `A \| B` | Either type |
| `Any` | Opt out of checking |
| `Callable[[int, str], bool]` | Function signature |
| `Iterable[T]`, `Sequence[T]`, `Mapping[K, V]` | Read-only interfaces (prefer over concrete types) |
| `Iterator[T]`, `Generator[Y, S, R]` | Lazy protocols |
| `Literal["a", "b"]` | Exact values |
| `Final` / `ClassVar` | Cannot be reassigned / belongs to the class |
| `TypedDict` | Dict with a fixed set of typed keys |
| `Protocol` | Structural interface |
| `TypeVar` / `Generic[T]` | Parametric polymorphism |
| `Self` | The instance's own type (3.11+) |
| `Annotated[T, meta]` | Attach metadata (validation, units) |
| `cast(T, value)` | Assert a type to the checker (no runtime effect) |
| `TYPE_CHECKING` | Imports only needed by the checker |

```python
from typing import TYPE_CHECKING, Literal, TypedDict, TypeVar, Protocol

class Movie(TypedDict):
    title: str
    year: int
    rating: float

Mode = Literal["r", "w", "a"]

T = TypeVar("T")

def first(items: list[T]) -> T:
    return items[0]

class Comparable(Protocol):
    def __lt__(self, other: object) -> bool: ...

if TYPE_CHECKING:                 # avoids a circular import at runtime
    from .models import User
```

**3.12 generic syntax** removes most `TypeVar` boilerplate:

```python
def first[T](items: list[T]) -> T:
    return items[0]

class Box[T]:
    def __init__(self, value: T) -> None:
        self.value = value
```

Practical advice: annotate public functions and data structures; let local variables infer. Run
`mypy --strict` on a small module before adopting it project-wide, and use `# type: ignore[code]`
sparingly and specifically. `from __future__ import annotations` (default in 3.14) makes
annotations strings, which removes most forward-reference and import-cycle pain.

---

# 12. Concurrency and Parallelism

## 12.1 The three models

| Model | Module | Best for | Limit |
|---|---|---|---|
| Threads | `threading`, `concurrent.futures.ThreadPoolExecutor` | Blocking I/O, legacy APIs | GIL: no parallel CPU-bound Python |
| Processes | `multiprocessing`, `ProcessPoolExecutor` | CPU-bound work | Startup cost, pickling, memory |
| Async | `asyncio` | Huge numbers of network I/O operations | Must be async all the way down |

The **GIL** (global interpreter lock) means only one thread executes Python bytecode at a time in
standard CPython. Threads still overlap during I/O (the lock is released), which is why they help
network/disk work but not `for` loops. Python 3.13 ships an experimental free-threaded build
(`python3.13t`) and 3.14 makes it officially supported (PEP 779), but the ecosystem is still
adapting — do not assume no GIL by default.

## 12.2 `asyncio`

```python
import asyncio

async def fetch(url: str) -> str:
    await asyncio.sleep(0.1)          # stand-in for real I/O
    return url.upper()

async def main() -> None:
    results = await asyncio.gather(fetch("a"), fetch("b"))   # concurrent
    async with asyncio.TaskGroup() as tg:                     # structured (3.11+)
        t1 = tg.create_task(fetch("c"))
        t2 = tg.create_task(fetch("d"))
    print(results, t1.result(), t2.result())

asyncio.run(main())                   # the entry point; one per program
```

| API | Purpose |
|---|---|
| `asyncio.run(coro)` | Create an event loop, run one coroutine, clean up |
| `await coro` | Suspend until the coroutine finishes |
| `asyncio.create_task(coro)` | Schedule concurrently; keep a reference |
| `asyncio.gather(*aws)` | Await many; collects results or first exception |
| `asyncio.TaskGroup()` | Structured concurrency; cancels siblings on error (3.11+) |
| `asyncio.sleep(s)` | Non-blocking delay |
| `asyncio.wait_for(aw, timeout)` | Timeout a single awaitable |
| `asyncio.timeout(s)` | Context-manager timeout (3.11+) |
| `asyncio.to_thread(fn, *a)` | Run blocking code in a thread pool |
| `loop.run_in_executor(ex, fn)` | Custom executor |
| `asyncio.Queue()` | Producer/consumer handoff |
| `asyncio.Lock/Event/Semaphore/Condition` | Async synchronisation primitives |
| `asyncio.shield(aw)` | Protect from cancellation |
| `asyncio.as_completed(aws)` | Yield results as they finish |
| `asyncio.current_task()` / `all_tasks()` | Introspection |

```python
async def bounded(urls, limit=10):
    sem = asyncio.Semaphore(limit)
    async def one(url):
        async with sem:
            return await fetch(url)
    return await asyncio.gather(*(one(u) for u in urls))

# CPU-bound or legacy blocking call inside async code
data = await asyncio.to_thread(Path("big.csv").read_text, encoding="utf-8")
```

Rules: never call `time.sleep`, `requests`, or blocking file I/O inside a coroutine — it stalls the
whole loop. Never call `asyncio.run` inside a running loop. Keep a reference to every task you
create, or it may be garbage-collected mid-flight.

## 12.3 Threads

```python
from concurrent.futures import ThreadPoolExecutor
import threading

with ThreadPoolExecutor(max_workers=8) as pool:
    results = list(pool.map(fetch, urls))       # ordered
    futures = [pool.submit(fetch, u) for u in urls]
    for f in futures:
        print(f.result(timeout=5))

lock = threading.Lock()
with lock:
    shared += 1

t = threading.Thread(target=worker, args=(1,), daemon=True)
t.start()
t.join()
```

`ThreadPoolExecutor.map` preserves input order; `as_completed(futures)` yields as they finish.
`threading.local()` gives per-thread storage. For CPU-bound work, `ProcessPoolExecutor` has the same
API with real parallelism — but arguments and results must be picklable, and each process imports
your module from scratch.

## 12.4 `multiprocessing` and `subprocess`

```python
from concurrent.futures import ProcessPoolExecutor

if __name__ == "__main__":                 # required on Windows
    with ProcessPoolExecutor() as pool:
        total = sum(pool.map(heavy, chunks))
```

`subprocess` is for running **other programs**, not Python code:

```python
import subprocess

result = subprocess.run(
    ["git", "status", "--short"],
    capture_output=True, text=True, check=True, timeout=30,
)
print(result.stdout)

subprocess.run(["cmd", "/c", "dir"], shell=False)   # list form avoids shell injection
```

Use `shell=True` only with a trusted, static string; a list of arguments is safer and avoids
quoting bugs. `check=True` raises `CalledProcessError` on a non-zero exit.

---

# 13. Testing, Debugging, and Observability

## 13.1 `pytest` — the default choice

```python
# tests/test_math.py
import pytest
from myapp.math import divide

def test_divide():
    assert divide(6, 3) == 2

@pytest.mark.parametrize("a, b, expected", [
    (6, 3, 2), (5, 2, 2.5),
])
def test_divide_table(a, b, expected):
    assert divide(a, b) == expected

def test_zero_division():
    with pytest.raises(ZeroDivisionError, match="division by zero"):
        divide(1, 0)

@pytest.fixture
def sample_rows():
    return [{"id": 1}, {"id": 2}]

def test_rows(sample_rows, tmp_path):
    assert len(sample_rows) == 2
    (tmp_path / "x.txt").write_text("ok", encoding="utf-8")
```

```bash
python -m pytest                     # discover tests/test_*.py
python -m pytest -q                  # quiet
python -m pytest -k "divide and not slow"
python -m pytest --maxfail=1 -x
python -m pytest --cov=myapp --cov-report=term-missing
```

| Feature | Use |
|---|---|
| `assert` | Plain asserts; pytest rewrites them for readable failures |
| `pytest.raises(E, match=...)` | Expected exceptions (regex match) |
| `@pytest.mark.parametrize` | Table-driven tests |
| `@pytest.fixture` | Setup/teardown with dependency injection; `yield` for teardown |
| `tmp_path` | Per-test temporary directory |
| `monkeypatch` | Patch env vars, attributes, `sys.path`, functions |
| `capsys` / `caplog` | Capture stdout/stderr / log records |
| `@pytest.mark.skip` / `xfail` | Skip / expected failure |
| `conftest.py` | Shared fixtures, no imports needed |

`unittest` is the stdlib alternative (`TestCase`, `assertEqual`, `assertRaises`, `setUp`,
`tearDown`, `subTest`, `mock.patch`). It integrates with pytest, but pytest's plain functions and
fixtures are usually less ceremony.

## 13.2 `pdb` — the debugger

```python
breakpoint()          # drops into pdb (3.7+); set PYTHONBREAKPOINT=0 to disable
```

| Command | Action |
|---|---|
| `n` (next) | Execute the current line, step over calls |
| `s` (step) | Step into a call |
| `r` (return) | Run until the current function returns |
| `c` (continue) | Resume until the next breakpoint |
| `l` (list) | Show source around the current line |
| `p expr` | Print an expression |
| `pp expr` | Pretty-print |
| `w` (where) | Stack trace |
| `u` / `d` | Move up/down the stack |
| `b file:line` / `b func` | Set a breakpoint |
| `cl` | Clear breakpoints |
| `q` (quit) | Abort execution |

```bash
python -m pdb script.py
python -m pdb -c continue -c "b mymodule.py:42" script.py
```

VS Code and PyCharm give the same information graphically; `pdb` is what exists on a bare server.

## 13.3 Profiling and timing

```python
import timeit, cProfile, pstats

timeit.timeit("sum(range(100))", number=10_000)

cProfile.run("main()", "profile.out")
pstats.Stats("profile.out").sort_stats("cumulative").print_stats(20)
```

```bash
python -m cProfile -s cumtime script.py
python -X importtime script.py          # import cost
python -m timeit -s "setup" "statement"
```

| Tool | Answers |
|---|---|
| `timeit` | How fast is this snippet? |
| `cProfile` / `pstats` | Which functions dominate runtime? |
| `tracemalloc` | Where is memory allocated? (line-level snapshots) |
| `sys.getsizeof` | Shallow size of one object |
| `resource` / `psutil` | Process memory, CPU |
| `line_profiler`, `py-spy`, `scalene` | Line-level and sampling profilers (third-party) |

Measure before optimising. The usual wins are algorithmic (a set instead of a list scan, a dict
lookup, avoiding repeated I/O), not micro-tweaks.

## 13.4 `logging`

```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
)
log = logging.getLogger(__name__)

log.debug("details only when diagnosing")
log.info("user %s logged in", user_id)       # lazy %-formatting
log.warning("retrying in %ss", delay)
log.error("failed: %s", exc)
log.exception("failed with traceback")       # inside except blocks
```

| Level | Numeric | Use |
|---|---|---|
| `DEBUG` | 10 | Diagnostic detail |
| `INFO` | 20 | Normal milestones |
| `WARNING` | 30 | Unexpected but recoverable |
| `ERROR` | 40 | Operation failed |
| `CRITICAL` | 50 | Process cannot continue |

Loggers form a hierarchy by dotted name (`myapp.db` inherits `myapp`). Handlers decide *where*
(console, file, syslog); formatters decide *how*. Use `dictConfig` or `fileConfig` for real
applications, and `RotatingFileHandler` to bound file size. Pass arguments separately
(`log.info("x=%s", x)`) so formatting is skipped when the level is disabled.
---

# 14. Exceptions, Idioms, and Pitfalls

## 14.1 The exception hierarchy

All exceptions derive from `BaseException`. Catch `Exception` for application errors; leave
`BaseException` alone so `Ctrl-C` and `sys.exit()` still work.

```text
BaseException
├── SystemExit                 sys.exit()
├── KeyboardInterrupt          Ctrl-C
├── GeneratorExit              generator.close()
└── Exception
    ├── ArithmeticError
    │   ├── ZeroDivisionError
    │   ├── OverflowError
    │   └── FloatingPointError
    ├── AssertionError           failed assert
    ├── AttributeError           missing attribute
    ├── BufferError
    ├── EOFError                 input() at EOF
    ├── ImportError
    │   └── ModuleNotFoundError
    ├── LookupError
    │   ├── IndexError           sequence index out of range
    │   └── KeyError             missing dict key
    ├── MemoryError
    ├── NameError
    │   └── UnboundLocalError
    ├── OSError                  I/O, files, sockets
    │   ├── FileNotFoundError
    │   ├── FileExistsError
    │   ├── PermissionError
    │   ├── IsADirectoryError / NotADirectoryError
    │   ├── TimeoutError
    │   └── ConnectionError
    │       ├── BrokenPipeError
    │       ├── ConnectionResetError
    │       ├── ConnectionAbortedError
    │       └── ConnectionRefusedError
    ├── ReferenceError
    ├── RuntimeError
    │   ├── RecursionError
    │   └── NotImplementedError
    ├── StopIteration / StopAsyncIteration
    ├── SyntaxError
    │   └── IndentationError
    │       └── TabError
    ├── SystemError
    ├── TypeError                wrong type
    ├── ValueError               right type, bad value
    │   └── UnicodeError
    │       ├── UnicodeDecodeError
    │       ├── UnicodeEncodeError
    │       └── UnicodeTranslateError
    └── Warning
        ├── DeprecationWarning
        ├── UserWarning
        ├── RuntimeWarning
        └── FutureWarning
```

`OSError` is the parent of file and socket errors and carries `errno`, `strerror`, and `filename`.
`ExceptionGroup` (3.11+) holds several exceptions at once and is handled with `except*`.

## 14.2 Custom exceptions

```python
class AppError(Exception):
    """Base class for this application's errors."""

class ValidationError(AppError):
    def __init__(self, field: str, message: str):
        super().__init__(f"{field}: {message}")
        self.field = field

try:
    raise ValidationError("email", "missing @")
except ValidationError as exc:
    print(exc.field, exc)          # 'email' 'email: missing @'
```

Design rules: one base exception per package; subclass `ValueError`/`TypeError` only when you want
callers to keep catching the built-in; never raise bare `Exception`; keep messages actionable and
free of secrets; attach structured context as attributes rather than stuffing it into the string.

## 14.3 Exception groups and `except*` (3.11+)

```python
try:
    raise ExceptionGroup("batch failed", [
        ValueError("bad id"),
        TimeoutError("slow"),
    ])
except* ValueError as group:
    print("value errors:", group.exceptions)
except* TimeoutError:
    print("timeouts handled separately")
```

`except*` runs the matching handler for each subgroup, so one `try` can handle heterogeneous
failures — designed for `TaskGroup` and concurrent work.

## 14.4 Idioms worth adopting

| Task | Idiomatic Python |
|---|---|
| Swap values | `a, b = b, a` |
| Loop with index | `for i, x in enumerate(xs):` |
| Loop over two lists | `for a, b in zip(xs, ys):` |
| Build a string | `"".join(parts)` |
| Default value | `value = d.get(key, default)` |
| Count occurrences | `Counter(items)` |
| Group by key | sort, then `itertools.groupby`; or `defaultdict(list)` |
| Flatten one level | `[x for row in rows for x in row]` |
| Membership in many items | `set(items)` |
| Test for `None` | `if x is None:` |
| Test emptiness | `if not items:` |
| Read a file | `Path(p).read_text(encoding="utf-8")` |
| Conditional value | `x if cond else y` |
| Bind and test | `if (m := pattern.search(s)) is not None:` |
| Multiple returns | `return q, r` then `q, r = f()` |
| Sentinel default | `def f(x, *, _missing=object())` |
| Iterate in reverse | `for x in reversed(xs):` |
| Sort by attribute | `sorted(users, key=lambda u: u.name)` |
| Sort by several keys | `sorted(rows, key=lambda r: (r.dept, -r.score))` |
| Top N | `heapq.nlargest(n, xs, key=...)` |
| Cache a pure function | `@functools.cache` |
| Ensure cleanup | `with ...:` |
| Atomic file write | write to `tmp`, then `Path.replace()` |

## 14.5 Pitfalls that bite in production

**Mutable default arguments**

```python
def bad(x, acc=[]):        # shared across calls
    acc.append(x); return acc

def good(x, acc=None):
    acc = [] if acc is None else acc
    return acc
```

**`is` vs `==`** — `is` compares identity. It works for `None`, `True`, `False`, and sentinels; it
is wrong for numbers and strings, where small-value caching makes it *sometimes* pass.

```python
a = 1000; b = 1000
a is b            # implementation detail, do not rely on it
a == b            # True -- this is what you mean
```

**Shallow copies** — `list.copy()`, `dict.copy()`, `copy.copy()` duplicate the container but share
the elements. Nested mutation leaks through; use `copy.deepcopy` for trees.

**`[[0] * 3] * 3`** creates one row referenced three times. Use a comprehension.

**Modifying a collection while iterating** — rebuild it or iterate a copy.

**Integer division surprise** — `/` always returns `float`, even for exact division; `//` floors
toward negative infinity (`-7 // 2 == -4`); `%` follows the divisor's sign.

**Float equality** — `0.1 + 0.2 != 0.3`. Compare with `math.isclose`, or use `Decimal` for money.

**Late-binding closures in loops** — bind the loop variable with a default argument or `partial`.

**Shadowing built-ins** — naming a variable `list`, `dict`, `id`, `type`, `input`, or `sum` breaks
everything downstream in that scope.

**Catching too broadly** — `except Exception: pass` swallows `KeyboardInterrupt`-adjacent bugs and
makes failures invisible. Catch, log with `log.exception`, and either recover or re-raise.

**Using `assert` for validation** — assertions vanish under `-O`. Validate with explicit `raise`.

**Relying on `__del__`** — finalisers may run late, never, or during interpreter shutdown. Use
`with`, `try/finally`, or `atexit`.

**Encoding assumptions** — `open()` without `encoding=` uses the platform default. On Windows that
is often `cp1252`; on Linux, UTF-8. Always be explicit.

**Import-time side effects** — top-level code runs on import. Guard executables with
`if __name__ == "__main__":`, and keep `__init__.py` light.

**String concatenation in loops** — quadratic. Collect and `join`.

**`+` on lists in loops** — also quadratic; use `extend` or a comprehension.

**Deep recursion** — the limit is 1000; rewrite iteratively or raise it deliberately.

**The GIL is not a lock you own** — `x += 1` from threads is not atomic. Use a `Lock` or a
thread-safe structure.

**Time zone mixing** — naive and aware datetimes cannot be compared; store UTC, display local.

**Silent `except` around imports** — hides `ModuleNotFoundError` typos and makes dependency
problems look like logic bugs.

---

# 15. Versions, Cheat Sheet, and Resources

## 15.1 What each modern version added

| Version | Headline features |
|---|---|
| 3.8 | Walrus `:=`, positional-only `/`, f-string `=`, `functools.cached_property` |
| 3.9 | `dict` merge `\|`, built-in generics `list[int]`, `str.removeprefix/removesuffix`, `zoneinfo` |
| 3.10 | `match`/`case`, `X \| Y` unions, `zip(strict=)`, `itertools.pairwise`, better error messages |
| 3.11 | `ExceptionGroup` + `except*`, `TaskGroup`, `tomllib`, `Self`, 10–60% faster CPython, `asyncio.timeout` |
| 3.12 | PEP 695 generics (`class Box[T]`), f-string grammar cleanup, `itertools.batched`, `Path.walk`, `override` |
| 3.13 | New REPL, experimental JIT, experimental free-threaded build, improved error messages, `copy.replace` |
| 3.14 | Deferred annotations (PEP 649), t-strings (PEP 750), free-threading officially supported, `compression.zstd`, `Path.copy/move` |

Practical stance: target the oldest version you must support; use `match`, `|` unions, and
`tomllib` freely if that is 3.11+. Check `python --version` before assuming syntax works.

## 15.2 Cheat sheet — the patterns you use weekly

```python
# --- files ---------------------------------------------------------------
from pathlib import Path
text  = Path("in.txt").read_text(encoding="utf-8")
Path("out.txt").write_text(text.upper(), encoding="utf-8")
for p in Path(".").rglob("*.py"):
    print(p, p.stat().st_size)

# --- json ----------------------------------------------------------------
import json
data = json.loads(Path("c.json").read_text(encoding="utf-8"))
Path("c.json").write_text(json.dumps(data, indent=2), encoding="utf-8")

# --- collections ---------------------------------------------------------
from collections import Counter, defaultdict
freq = Counter(words).most_common(10)
groups = defaultdict(list)
for row in rows:
    groups[row["dept"]].append(row)

# --- comprehensions ------------------------------------------------------
squares = [x * x for x in range(10)]
by_id   = {u.id: u for u in users}
unique  = {w.lower() for w in words}
total   = sum(x.price for x in items if x.active)

# --- sorting -------------------------------------------------------------
sorted(users, key=lambda u: (u.last, u.first))
sorted(scores.items(), key=lambda kv: kv[1], reverse=True)

# --- functions -----------------------------------------------------------
def f(a: int, b: int = 0, *args, flag: bool = False, **kwargs) -> int:
    return a + b

# --- classes -------------------------------------------------------------
from dataclasses import dataclass, field

@dataclass(frozen=True, slots=True)
class Item:
    name: str
    price: float
    tags: list[str] = field(default_factory=list)

# --- errors --------------------------------------------------------------
try:
    risky()
except (ValueError, KeyError) as exc:
    log.warning("bad input: %s", exc)
except Exception:
    log.exception("unexpected")
    raise

# --- text ----------------------------------------------------------------
import re
m = re.search(r"(?P<user>[\w.]+)@(?P<host>[\w.]+)", email)
if m:
    print(m["user"], m["host"])

# --- subprocess ----------------------------------------------------------
import subprocess
out = subprocess.run(["git", "rev-parse", "HEAD"],
                     capture_output=True, text=True, check=True).stdout.strip()

# --- environment / CLI ---------------------------------------------------
import os, sys
debug = os.getenv("DEBUG") == "1"
if len(sys.argv) < 2:
    sys.exit("usage: prog FILE")

# --- time ----------------------------------------------------------------
from datetime import datetime, timezone
now = datetime.now(timezone.utc)
print(now.isoformat(timespec="seconds"))
```

## 15.3 Project checklist

| Area | Minimum viable setup |
|---|---|
| Environment | `python -m venv .venv`, activate, pin dependencies |
| Layout | `src/` package + `tests/` + `pyproject.toml` |
| Formatting | `ruff format` (or `black`) |
| Linting | `ruff check` with a curated rule set |
| Types | `mypy` or `pyright`, at least on the core package |
| Tests | `pytest` + coverage, run in CI |
| Logging | `logging` configured once at startup |
| Errors | One custom base exception, explicit messages, no bare `except` |
| Docs | Docstrings on public APIs, a README that runs |
| Security | No `eval`/`exec` on input, parameterised SQL, `secrets` for tokens |

## 15.4 Official and high-value references

| Resource | Why |
|---|---|
| <https://docs.python.org/3/> | The language reference and library reference — authoritative |
| <https://docs.python.org/3/library/index.html> | Every stdlib module, one page each |
| <https://docs.python.org/3/reference/datamodel.html> | Dunder methods, truthiness, descriptors |
| PEP 8 — <https://peps.python.org/pep-0008/> | Style |
| PEP 20 — <https://peps.python.org/pep-0020/> | The Zen of Python (`import this`) |
| PEP 484 / 526 / 695 | Type hints and generics |
| <https://realpython.com/> | Long-form tutorials with runnable examples |
| <https://docs.pytest.org/> | Testing |
| <https://docs.astral.sh/ruff/> | Linting and formatting |
| <https://mypy.readthedocs.io/> | Static typing |

```python
import this        # The Zen of Python
import antigravity # you know you want to
```

---

*End of reference. Sections 1–7 are the language; 8–13 are the library; 14–15 are judgment.
When in doubt, read the docstring (`help(obj)`), measure instead of guessing, and prefer the
simplest construct that a colleague can read at 2 a.m.*
