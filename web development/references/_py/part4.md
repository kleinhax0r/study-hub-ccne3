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
