# Python & Applied AI Quick-Reference Cheat Sheet (1-Page Print)
**Abuja Python & Applied AI Workshop 2027** | Organized by **Blessing Iwuchukwu**

| Topic | Essential Python Pattern |
| :--- | :--- |
| **Variables & f-strings** | `price = 1200.5; print(f"₦{price:,.2f}")` |
| **Conditionals** | `if x >= 70: grade = "A" elif x >= 50: grade = "C" else: grade = "F"` |
| **Loops** | `for i, val in enumerate(items, start=1): print(i, val)` |
| **Functions** | `def area(w: float, h: float = 1.0) -> float: return w * h` |
| **Comprehensions** | `squares = [x**2 for x in range(10) if x % 2 == 0]` |
| **Safe Error Handling** | `try: n = int(text) except ValueError: n = 0` |
| **File I/O** | `with open("data.csv", encoding="utf-8") as f: text = f.read()` |
| **Pandas Load & Clean** | `df = pd.read_csv("file.csv"); df["col"] = df["col"].fillna(df["col"].median())` |
| **Pandas GroupBy** | `df.groupby("crop")["loss"].mean().sort_values()` |
| **Matplotlib Plot** | `df["col"].plot(kind="bar"); plt.title("Title"); plt.tight_layout(); plt.show()` |
| **scikit-learn Split** | `X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42)` |
| **scikit-learn Pipeline** | `pipe = Pipeline([("prep", preprocessor), ("clf", RandomForestClassifier())]); pipe.fit(X_tr, y_tr)` |
| **Save / Load Model** | `joblib.dump(pipe, "model.joblib"); model = joblib.load("model.joblib")` |
| **Safe API Secrets** | `import os; key = os.getenv("AI_API_KEY")` *(never hardcode keys in code!)* |
