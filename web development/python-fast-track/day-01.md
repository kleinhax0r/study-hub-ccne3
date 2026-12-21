# Day 1 — Variables, Types, Input and Output

Goal: **take data in, do something simple with it, print a good answer.**

---

## 1. Print and comments

```python
# This is a comment. Python ignores it.
print("Hello, world!")
print(123)
print("Answer:", 42)
```

`print()` is your `console.log()`. It adds a newline at the end.

---

## 2. Variables and the four basic types

```python
name = "Wimax"        # str   — text
age = 21              # int   — whole number
price = 4.99          # float — decimal number
is_member = True      # bool  — True / False

print(type(age))      # <class 'int'>
```

No `let`, no `const`, no semicolons. You just assign. Python is dynamically typed.

---

## 3. Math operators

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` | add | `7 + 2` | `9` |
| `-` | subtract | `7 - 2` | `5` |
| `*` | multiply | `7 * 2` | `14` |
| `/` | divide (always float) | `7 / 2` | `3.5` |
| `//` | floor divide | `7 // 2` | `3` |
| `%` | remainder | `7 % 2` | `1` |
| `**` | power | `2 ** 3` | `8` |

---

## 4. f-strings (your template literals)

```python
name = "Ada"
age = 36
print(f"Hi {name}, next year you'll be {age + 1}.")

price = 4.999
print(f"Price: ${price:.2f}")   # Price: $5.00
```

The `f` before the quote is what activates `{...}`. Format specs go after a colon:
- `:.2f` → 2 decimal places
- `:,` → thousands separator
- `:.0%` → percentage with 0 decimals

---

## 5. Input() — the big gotcha

```python
answer = input("Your name: ")
print(f"Hello {answer}")
```

**`input()` ALWAYS returns a string**, even if the user types `42`.
Convert it before doing math:

```python
age = int(input("Age: "))          # whole number
temp = float(input("Temperature: "))  # decimal number
```

If the user types something unconvertible, Python crashes with `ValueError` — that's normal for now. We handle it on Day 5.

---

## 6. JS → Python cheat sheet (you already know JS)

| JavaScript | Python |
|---|---|
| `let x = 5;` | `x = 5` |
| `const x = 5;` | `x = 5` (convention: `X = 5` for constants) |
| `console.log(x)` | `print(x)` |
| `// comment` | `# comment` |
| `null`, `undefined` | `None` |
| `true`, `false` | `True`, `False` |
| `x && y`, `x \|\| y`, `!x` | `x and y`, `x or y`, `not x` |
| `` `Hi ${name}` `` | `f"Hi {name}"` |
| `[1,2].length` | `len([1,2])` |
| `prompt("...")` | `input("...")` |
| `Number("42")` | `int("42")` / `float("42")` |
| `if (x > 1) { ... }` | `if x > 1:` then indented block |
| `function f(a) { ... }` | `def f(a):` then indented block |
| `===` | `==` (Python compares values properly) |

---

## 7. Exercises

Open `day-01-exercises.py` and replace the TODOs.

**1. Greet**
Ask for a name, then print:
```
Hello, ADA! Welcome to Python.
```
(the name should be uppercased — hint: `name.upper()`)

**2. Temperature converter**
Ask for Celsius as a float, print Fahrenheit to **1 decimal place**.
Formula: `F = C * 9/5 + 32`

**3. Rectangle**
Ask for width and height as floats. Print area and perimeter, each to 2 decimals.

**4. Tip calculator**
Ask for the bill amount and the tip percentage. Print the tip amount and the total, both to 2 decimals.

### Stretch
Ask for two numbers. Print their sum, difference, product, and quotient — one per line.

---

## 8. Answers (don't peek until you've tried)

<details>
<summary>Click to reveal</summary>

```python
# 1
name = input("Your name: ")
print(f"Hello, {name.upper()}! Welcome to Python.")

# 2
c = float(input("Celsius: "))
f = c * 9 / 5 + 32
print(f"{c}°C is {f:.1f}°F")

# 3
w = float(input("Width: "))
h = float(input("Height: "))
print(f"Area: {w * h:.2f}")
print(f"Perimeter: {2 * (w + h):.2f}")

# 4
bill = float(input("Bill: "))
tip_percent = float(input("Tip %: "))
tip = bill * tip_percent / 100
print(f"Tip: ${tip:.2f}")
print(f"Total: ${bill + tip:.2f}")

# Stretch
a = float(input("First number: "))
b = float(input("Second number: "))
print(f"Sum: {a + b}")
print(f"Difference: {a - b}")
print(f"Product: {a * b}")
print(f"Quotient: {a / b}")
```

</details>

---

## 9. Common Day 1 errors

| Error | Cause |
|---|---|
| `SyntaxError: invalid syntax` | Missing colon or quote; or used `console.log` |
| `NameError: name 'x' is not defined` | Typo, or used a variable before assigning it |
| `TypeError: can't multiply sequence by non-int` | Forgot to convert `input()` with `int()`/`float()` |
| `IndentationError` | Spaces inconsistent (we use 4 spaces per level) |
| `ValueError: could not convert string to float` | User typed text where a number was expected |
