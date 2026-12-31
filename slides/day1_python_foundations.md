# Day 1 Slides — Python Foundations & Problem Solving

**Abuja Python & Applied AI Workshop 2027** | Organized by **Blessing Iwuchukwu**  
**Date:** Thursday, 10 June 2027 | **09:00 – 16:30 WAT**

---

## Slide 1: Welcome & Community Norms
- **Goal:** Go from Python fundamentals to building real-world data & AI scripts in 3 days.
- **Format:** 100% hands-on — write code in every session.
- **Learning Pods:** 5 mentor pods (1 mentor per 9–10 attendees).
- **Code of Conduct:** Everyone deserves a welcoming, harassment-free learning space. Report concerns anytime to `iblessingozioma@gmail.com` or any pod mentor.

---

## Slide 2: Workspace Setup (Zero-Friction)
- **Local Option:** Python 3.12 + VS Code + Jupyter extension.
- **Cloud Backup:** [Google Colab](https://colab.research.google.com) — runs directly in your browser with zero installation.
- **Check installation:**
  ```bash
  python3 --version
  ```

---

## Slide 3: Variables, Types & f-Strings
```python
crop = "Tomato"
weight_kg = 25.0
price_ngn = 950
is_fresh = True
print(f"{weight_kg} kg of {crop} = ₦{weight_kg * price_ngn:,.0f}")
```
- Core types: `int`, `float`, `str`, `bool`
- Use clear `snake_case` names.

---

## Slide 4: Conditionals (`if / elif / else`)
```python
if temp_c < 15:
    status = "Cold Storage"
elif temp_c <= 28:
    status = "Ambient Cool"
else:
    status = "High Heat Risk"
```
- Indentation (4 spaces) defines code blocks in Python.

---

## Slide 5: Loops (`for` & `while`) & Debugging
- Use `for` when iterating over a sequence or `range()`.
- Use `while` when repeating until a condition changes.
- **Reading tracebacks:** Start from the **bottom line** (error type & message), then check the line number above it.

---

## Slide 6: Functions & Modular Code
```python
def convert_ngn_to_usd(amount_ngn: float, rate: float = 1500.0) -> float:
    """Return USD equivalent of a Naira amount."""
    return round(amount_ngn / rate, 2)
```
- Functions eliminate copy-paste errors and make code testable.

---

## Slide 7: Afternoon Lab — Student Study & Expense CLI Tracker
- Open `day1-python-foundations/day1_03_functions_and_cli_tracker.ipynb` and `worksheet_day1.md`.
- Build: `add_entry()`, `category_totals()`, and `budget_report()`.
- Review your code with your pod mentor before 16:30 WAT!
