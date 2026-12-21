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
