"""Capstone Template 1: Post-Harvest Spoilage Risk Predictor (Abuja Agri-Food).

Run: python3 template_1_spoilage_risk_predictor.py
"""

from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def train_predictor(csv_path: Path) -> Pipeline:
    df = pd.read_csv(csv_path)
    df["area_council"] = df["area_council"].str.strip()

    num_cols = ["moisture_pct", "storage_temp_c", "storage_days", "market_price_ngn_per_kg"]
    cat_cols = ["area_council", "crop", "drying_method"]

    X = df[num_cols + cat_cols]
    y = df["high_spoilage_risk"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    prep = ColumnTransformer(
        [
            ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
        ]
    )
    model = Pipeline([("prep", prep), ("clf", RandomForestClassifier(n_estimators=120, random_state=42))])
    model.fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))
    print(f"Model trained successfully | Test Accuracy: {acc:.2%}")
    return model


if __name__ == "__main__":
    data_file = Path(__file__).resolve().parents[2] / "day2-python-data" / "data" / "abuja_agrifood_data.csv"
    pipeline = train_predictor(data_file)

    sample = pd.DataFrame(
        [
            {
                "area_council": "Gwagwalada",
                "crop": "Tomato",
                "drying_method": "Open Sun",
                "moisture_pct": 88.5,
                "storage_temp_c": 34.0,
                "storage_days": 12,
                "market_price_ngn_per_kg": 980.0,
            }
        ]
    )
    risk_prob = pipeline.predict_proba(sample)[0, 1]
    print(f"Predicted High-Spoilage Risk Probability: {risk_prob:.2%}")
    # TODO (Capstone): Add interactive CLI input or compare a second scikit-learn classifier!
