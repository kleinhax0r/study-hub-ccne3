# Python — 7-Day Fast Track

Built for someone who already knows the basics of HTML/JS. We skip the fluff and go straight to writing programs.

---

## 0. Setup (do this first)

Python is **not currently installed** on this machine. Pick one:

**Option A — winget (one command, recommended):**
```powershell
winget install Python.Python.3.12 --accept-package-agreements --accept-source-agreements
```

**Option B — download from <https://www.python.org/downloads/>**
- Check **"Add Python to PATH"** on the first screen.
- Click *Install Now*.

**Verify:** close and reopen PowerShell, then run:
```powershell
python --version
```
You should see `Python 3.12.x` (or similar).

**Editor:** VS Code + the official *Python* extension is ideal. You already have a `.vscode` folder in this workspace, so you're probably set.

**Run a file:**
```powershell
cd "C:\Users\WIMAX COMPUTECH\Documents\Default Project\python-fast-track"
python day-01-exercises.py
```

---

## 1. The 7-day plan

| Day | Topic | You'll be able to… |
|---|---|---|
| **1** | Variables, types, `input()`, f-strings | Ask a user for data and print formatted answers |
| **2** | `if` / `elif` / `else`, `for` / `while` | Make decisions and repeat work |
| **3** | Lists, dicts, tuples, sets, comprehensions | Store and transform collections of data |
| **4** | Functions, arguments, scope, modules | Write reusable code and split files |
| **5** | Files, CSV/JSON, exceptions | Read/write real data and survive errors |
| **6** | Classes and OOP basics | Model things with state and behaviour |
| **7** | Mini project | Ship something real, chosen for your goal |

Each day: **10 minutes reading, 30 minutes typing, 10 minutes breaking it.**

---

## 2. Rules for going fast

1. **Type every line yourself.** Do not copy-paste examples. Muscle memory is the whole game.
2. **Break things on purpose.** Change a number, delete a colon, see the error, fix it. Errors are the curriculum.
3. **No tutorials rabbit holes.** If a concept is fuzzy, write a 5-line experiment instead of watching a 40-minute video.
4. **Build something ugly that runs** before something clean that doesn't.
5. **Send me your answers.** I'll check them, explain mistakes, and give you the next day.

---

## 3. After Day 7 — pick a direction

| Goal | Next topics |
|---|---|
| Automation / scripting | `pathlib`, `requests`, `BeautifulSoup`, `openpyxl`, `schedule` |
| Data analysis | `pandas`, `matplotlib`, `csv`, `sqlite3`, Jupyter |
| Web backend | Flask or FastAPI, templates, forms, databases |
| AI / APIs | `numpy`, calling LLM APIs, `scikit-learn` basics |
| Games | `pygame`, then simple 2D loops and sprites |

Tell me which one and I'll rewrite Days 5–7 around it.

---

## 4. Files in this folder

| File | Purpose |
|---|---|
| `README.md` | This roadmap + setup |
| `day-01.md` | Day 1 concept sheet, cheat sheet, exercises, answers |
| `day-01-exercises.py` | Starter file you fill in and run |

More day files appear as we go.
