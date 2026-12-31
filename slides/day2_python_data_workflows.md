# Day 2 Slides — Intermediate Python & Data Workflows

**Abuja Python & Applied AI Workshop 2027** | Organized by **Blessing Iwuchukwu**  
**Date:** Friday, 11 June 2027 | **09:00 – 16:30 WAT**

---

## Slide 1: Choosing the Right Python Data Structure
- **`list`:** Ordered, mutable collection (`["Tomato", "Yam", "Maize"]`)
- **`tuple`:** Ordered, immutable record (`(9.0765, 7.3986)`)
- **`dict`:** Fast key-value lookup (`{"Maize": 13.5, "Cowpea": 12.0}`)
- **`set`:** Unique items & fast membership checks (`{"Kuje", "Bwari"}`)

---

## Slide 2: Comprehensions & Defensive Error Handling
```python
# List comprehension
high_loss = [x for x in losses if x >= 20.0]

# Safe parsing
try:
    moisture = float(user_input)
except ValueError:
    print("Please enter a valid number.")
```

---

## Slide 3: Reading & Writing Files Safely
```python
import csv

with open("data/abuja_agrifood_data.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
```
- Always use `with open(...)` so files close automatically.
- Isolate project dependencies with `python3 -m venv .venv` and `pip install -r requirements.txt`.

---

## Slide 4: Why NumPy?
- Python loops process one item at a time; **NumPy arrays** run vectorized math in C.
```python
import numpy as np
losses = np.array([12.4, 28.0, 9.5, 31.2])
print(losses.mean(), np.median(losses), (losses > 25).sum())
```

---

## Slide 5: Real-World Data Cleaning with Pandas
- Real datasets have **missing values**, **extra spaces**, and **inconsistent types**.
```python
df["area_council"] = df["area_council"].str.strip()
df["moisture_pct"] = df["moisture_pct"].fillna(
    df.groupby("crop")["moisture_pct"].transform("median")
)
```

---

## Slide 6: Exploratory Data Analysis & Matplotlib
- Summarize with `df.groupby("drying_method")["post_harvest_loss_pct"].mean()`.
- Communicate clearly: every chart needs a **title**, **labeled axes with units**, and **readable tick labels**.

---

## Slide 7: Afternoon Lab — Abuja Agri-Food EDA
- Open `day2-python-data/day2_03_pandas_cleaning_and_visualization.ipynb` and `worksheet_day2.md`.
- Clean the 120-row dataset, answer all 5 analytical questions, and export your summary CSV & plot!
