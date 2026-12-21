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
