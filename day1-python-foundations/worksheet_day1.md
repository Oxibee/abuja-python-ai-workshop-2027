# Day 1 Worksheet — Python Foundations & Problem Solving

**Abuja Python & Applied AI Workshop 2027** | Organized by **Blessing Iwuchukwu**  
**Date:** Thursday, 10 June 2027 | **Pod Mentor:** `________________`

---

## Part A: Variables, I/O & Unit Conversion (25 mins)
1. Create variables for `crop_name`, `weight_kg`, and `price_per_kg_ngn`. Print a formatted summary showing the total value in Naira (`₦`) and USD (using `1500` NGN/USD).
2. Convert a solar-dryer chamber temperature from Celsius (`C`) to Kelvin (`C + 273.15`) and Fahrenheit (`(C * 9/5) + 32`), rounded to 1 decimal place.

## Part B: Control Flow & Loops (30 mins)
3. **Grade Classifier:** Write a function `grade_score(score)` that returns `"A"` (70–100), `"B"` (60–69), `"C"` (50–59), `"D"` (45–49), `"F"` (0–44), or `"Invalid"` if outside `0–100`.
4. **PythonAI Loop:** Loop through numbers `1` to `30`. Print `"Python"` for multiples of 3, `"AI"` for multiples of 5, `"PythonAI"` for multiples of both, else the number.
5. **Prime Checker:** Write a function `is_prime(n)` that returns `True` if `n` is a prime number and `False` otherwise. Test it on `[1, 2, 7, 15, 29]`.
6. **Input Validation Loop:** Use a `while` loop to keep prompting for a positive number until the user enters a valid value `> 0`.

## Part C: Modular Functions & Guided CLI Tracker (90 mins)
7. Build a modular **Student Study & Expense Tracker** (`expense_tracker.py`) with at least three functions:
   - `add_entry(ledger, category, amount_ngn, note="")`
   - `category_totals(ledger)` -> returns a dictionary of totals per category
   - `budget_report(ledger, limit_ngn)` -> prints grand total, highest spending category, and remaining budget (or deficit)
8. **Stretch Goal:** Add a menu loop (`1. Add Expense`, `2. View Summary`, `3. Check Budget`, `4. Quit`) and validate against negative amounts.

---
*Digital notebooks & starter code:* `day1-python-foundations/` in the workshop GitHub repository.
