"""Capstone Template 2: Student Study Habit & Exam Readiness Analyzer.

Run: python3 template_2_student_performance_analyzer.py
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split


def build_sample_data(n: int = 80) -> pd.DataFrame:
    rng = np.random.default_rng(2027)
    study_hours = rng.uniform(1.5, 8.0, size=n)
    attendance_pct = rng.uniform(55.0, 100.0, size=n)
    practice_labs = rng.integers(1, 12, size=n)
    exam_score = np.clip(
        22 + 5.2 * study_hours + 0.35 * attendance_pct + 1.4 * practice_labs + rng.normal(0, 4.5, size=n),
        0,
        100,
    )
    return pd.DataFrame(
        {
            "study_hours_per_day": study_hours.round(1),
            "attendance_pct": attendance_pct.round(1),
            "practice_labs_completed": practice_labs,
            "exam_score": exam_score.round(1),
        }
    )


if __name__ == "__main__":
    df = build_sample_data()
    X = df[["study_hours_per_day", "attendance_pct", "practice_labs_completed"]]
    y = df["exam_score"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
    reg = LinearRegression().fit(X_train, y_train)
    preds = reg.predict(X_test)
    print(f"Linear Regression -> MAE: {mean_absolute_error(y_test, preds):.2f} pts | R2: {r2_score(y_test, preds):.3f}")

    new_student = pd.DataFrame([{"study_hours_per_day": 5.0, "attendance_pct": 88.0, "practice_labs_completed": 9}])
    print(f"Estimated Exam Score: {reg.predict(new_student)[0]:.1f}/100")
    # TODO (Capstone): Add study recommendations & compare with RandomForestRegressor!
