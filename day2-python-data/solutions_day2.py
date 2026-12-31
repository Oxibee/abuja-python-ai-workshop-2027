"""Reference solutions for Day 2 Worksheet — Abuja Python & Applied AI Workshop 2027."""

from pathlib import Path
import pandas as pd


def run_eda(csv_path: Path) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    df["area_council"] = df["area_council"].str.strip()

    for col in ("moisture_pct", "market_price_ngn_per_kg"):
        df[col] = df[col].fillna(df.groupby("crop")[col].transform("median"))

    df["value_preserved_ngn_per_kg"] = df["market_price_ngn_per_kg"] * (
        1.0 - df["post_harvest_loss_pct"] / 100.0
    )

    print("Q1 — Lowest average post-harvest loss by drying method:")
    print(df.groupby("drying_method")["post_harvest_loss_pct"].mean().round(2).sort_values())

    print("\nQ2 — Average market price by crop (NGN/kg):")
    print(df.groupby("crop")["market_price_ngn_per_kg"].mean().round(1).sort_values(ascending=False))

    print("\nQ3 — High spoilage risk batches per Area Council:")
    print(df.groupby("area_council")["high_spoilage_risk"].sum().sort_values(ascending=False))

    print("\nQ4 — Top 5 Crop x Drying Method by preserved value (NGN/kg):")
    top_combos = (
        df.groupby(["crop", "drying_method"])["value_preserved_ngn_per_kg"]
        .mean()
        .round(1)
        .sort_values(ascending=False)
        .head(5)
    )
    print(top_combos)
    return df


if __name__ == "__main__":
    base = Path(__file__).parent / "data" / "abuja_agrifood_data.csv"
    run_eda(base)
