# Day 2 Worksheet — Intermediate Python & Data Workflows

**Abuja Python & Applied AI Workshop 2027** | Organized by **Blessing Iwuchukwu**  
**Date:** Friday, 11 June 2027 | **Dataset:** `data/abuja_agrifood_data.csv`

---

## Part A: Data Structures & Safe Parsing (25 mins)
1. Given a list of mixed strings `["1200", "950", "missing", "1400", "N/A"]`, use a loop with `try / except ValueError` to collect valid integers and compute their average.
2. Build a dictionary mapping 5 crops to their safe storage moisture threshold (`{"Maize": 13.5, "Cowpea": 12.0, ...}`) and write a lookup helper using `.get()`.

## Part B: Guided Exploratory Data Analysis (EDA) in Pandas (60 mins)
Load `data/abuja_agrifood_data.csv` and complete the following steps in your notebook:
3. **Audit & Clean:**
   - Report the number of rows, columns, and missing values per column.
   - Strip stray leading/trailing spaces in `area_council`.
   - Impute missing `moisture_pct` and `market_price_ngn_per_kg` values using the per-crop median.
4. **Answer 5 Analytical Questions:**
   - **Q1:** Which `drying_method` achieves the lowest average `post_harvest_loss_pct`?
   - **Q2:** Which `crop` has the highest average `market_price_ngn_per_kg`?
   - **Q3:** Which `area_council` recorded the most high-spoilage-risk batches (`high_spoilage_risk == 1`)?
   - **Q4:** Create a derived column `value_preserved_ngn_per_kg = market_price_ngn_per_kg * (1 - post_harvest_loss_pct / 100)`. Which crop + drying method combination ranks highest?
   - **Q5:** Export your cleaned summary table to `summary_by_crop.csv` and save one clear `Matplotlib` chart (`loss_by_method.png`) with title, axis labels, and readable ticks.

---
*Digital notebooks & dataset:* `day2-python-data/` in the workshop GitHub repository.
