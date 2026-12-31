# Day 3 Worksheet — Applied Machine Learning & Capstone Checklist

**Abuja Python & Applied AI Workshop 2027** | Organized by **Blessing Iwuchukwu**  
**Date:** Saturday, 12 June 2027

---

## Part A: Model Comparison & Error Analysis (30 mins)
Using `day3_02_model_evaluation_and_applied_ai.ipynb`:
1. Record the **test accuracy**, **precision**, and **recall** for `High Risk` batches on both:
   - Logistic Regression: Accuracy = `_____` | Recall (`High Risk`) = `_____`
   - Random Forest: Accuracy = `_____` | Recall (`High Risk`) = `_____`
2. **Engineering Question:** In post-harvest food storage, why is **recall on `High Risk` batches** often more critical than raw accuracy?
3. Try tuning `max_depth` (e.g., `3`, `5`, `10`) on `RandomForestClassifier` and record whether test performance improves or overfits.

## Part B: Guided Capstone Mini-Project (90 mins)
Open `day3_03_guided_capstone_and_showcase.ipynb` (or choose **one** starter script in `day3-python-applied-ai/capstone-templates/`):
- **Option 1:** `template_1_spoilage_risk_predictor.py` — Post-harvest spoilage classifier & advisory generator
- **Option 2:** `template_2_student_performance_analyzer.py` — Study-habit & exam readiness analyzer
- **Option 3:** `template_3_clean_energy_estimator.py` — Small-scale solar/biomass energy sizing & savings estimator

### Capstone Completion & GitHub Publishing Checklist
- [ ] Run the starter script cleanly with Python 3 (`python3 template_X_....py`)
- [ ] Add at least **one meaningful feature** (e.g., custom input, second model comparison, chart export, or CLI menu)
- [ ] Document your project in a `README.md` (Problem, How to Run, Sample Output, Limitations & Responsible AI Note)
- [ ] Push to a public GitHub repository and share the link in your mentor pod showcase!
