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
