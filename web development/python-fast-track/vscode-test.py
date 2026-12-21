"""Quick smoke test for the VS Code Python extension.

Run this file with the ▷ button (top right). No input needed.
"""

from datetime import date
import math

LIBRARY = "Wimax Community Library"
OPENING_YEAR = 2019


def years_open(now: date) -> int:
    """Return how many full years the library has been open."""
    return now.year - OPENING_YEAR


def late_fee(days_late: int, daily_rate: float = 0.25) -> float:
    """Calculate a late fee, capped at 10 days."""
    return round(min(days_late, 10) * daily_rate, 2)


today = date.today()
books = ["Dune", "The Hobbit", "Beloved", "Dune"]
unique_books = sorted(set(books))

print(f"Welcome to {LIBRARY}!")
print(f"Open for {years_open(today)} years as of {today.isoformat()}")
print(f"Unique titles: {len(unique_books)} -> {', '.join(unique_books)}")
print(f"3 days late costs ${late_fee(3):.2f}")
print(f"A circle with radius 2 has area {math.pi * 2 ** 2:.2f}")

# --- Extension checks you can try yourself ---

# 1. Hover over late_fee, date.today, math.pi, or years_open.
#    Pylance should pop up a signature/type box.

# 2. Ctrl+Click (or F12) on "late_fee" to jump to its definition.

# 3. Uncomment this line to see a red squiggle AND a runtime NameError:
# print(undefined_variable)

# 4. Uncomment this to see Pylance complain about a type mismatch:
# fee: int = late_fee(2)  # returns float, not int
