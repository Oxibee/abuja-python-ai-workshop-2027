# Day 3 Slides — Applied Machine Learning & Practical AI with Python

**Abuja Python & Applied AI Workshop 2027** | Organized by **Blessing Iwuchukwu**  
**Date:** Saturday, 12 June 2027 | **09:00 – 16:30 WAT**

---

## Slide 1: The Supervised Machine Learning Workflow
1. Frame the problem (**Classification** vs. **Regression**).
2. Split into **Training** and **Test** sets *before* fitting scalers or imputers (prevents data leakage!).
3. Build a reproducible `scikit-learn` `Pipeline`.
4. Evaluate on unseen test data using domain-appropriate metrics.

---

## Slide 2: Leakage-Free `scikit-learn` Pipelines
```python
pipe = Pipeline([
    ("prep", preprocessor),
    ("clf", RandomForestClassifier(n_estimators=150, random_state=42)),
])
pipe.fit(X_train, y_train)
```
- Encapsulates imputation, scaling, one-hot encoding, and modeling in a single saveable object (`joblib.dump`).

---

## Slide 3: Metrics That Matter
- **Accuracy** alone can mislead on imbalanced datasets.
- **Precision:** When the model predicts High Risk, how often is it right?
- **Recall:** Out of all truly High-Risk batches, how many did we catch?
- Missing a high-spoilage batch costs farmers real harvest — **check Recall!**

---

## Slide 4: Practical AI Scripts & Secret Hygiene
- **Never hardcode API keys** in notebooks or GitHub repos.
- Load credentials from environment variables:
  ```python
  import os
  api_key = os.getenv("AI_API_KEY")
  ```
- Design clean offline fallbacks so your software fails gracefully and remains testable.

---

## Slide 5: Responsible AI Principles
- **Audit your data:** Who or what is missing from your dataset?
- **Protect privacy:** Anonymize personal identifiers before logging or API calls.
- **Keep humans in the loop:** Treat AI outputs as decision support, not infallible truth.

---

## Slide 6: Afternoon Capstone & GitHub Showcase
- Open `day3-python-applied-ai/day3_03_guided_capstone_and_showcase.ipynb` or pick 1 of 3 starter scripts in `day3-python-applied-ai/capstone-templates/`:
  1. Post-Harvest Spoilage Risk Predictor
  2. Student Study Habit & Exam Readiness Analyzer
  3. Small-Scale Solar & Clean Energy Estimator
- Add 1 meaningful improvement, write a clear `README.md`, push to GitHub, and demo in your pod!
