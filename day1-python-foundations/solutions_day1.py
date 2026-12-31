"""Reference solutions for Day 1 Worksheet — Abuja Python & Applied AI Workshop 2027."""


def grade_score(score: float) -> str:
    if score < 0 or score > 100:
        return "Invalid"
    if score >= 70:
        return "A"
    if score >= 60:
        return "B"
    if score >= 50:
        return "C"
    if score >= 45:
        return "D"
    return "F"


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for divisor in range(2, int(n**0.5) + 1):
        if n % divisor == 0:
            return False
    return True


def add_entry(ledger: list[dict], category: str, amount_ngn: float, note: str = "") -> dict:
    if amount_ngn <= 0:
        raise ValueError("Amount must be greater than zero.")
    record = {"category": category.strip().title(), "amount_ngn": float(amount_ngn), "note": note.strip()}
    ledger.append(record)
    return record


def category_totals(ledger: list[dict]) -> dict[str, float]:
    totals: dict[str, float] = {}
    for entry in ledger:
        cat = entry["category"]
        totals[cat] = totals.get(cat, 0.0) + entry["amount_ngn"]
    return totals


def budget_report(ledger: list[dict], limit_ngn: float) -> str:
    totals = category_totals(ledger)
    spent = sum(totals.values())
    top_cat = max(totals, key=totals.get) if totals else "None"
    remaining = limit_ngn - spent
    status = f"₦{remaining:,.0f} remaining" if remaining >= 0 else f"₦{abs(remaining):,.0f} over budget"
    return f"Total Spent: ₦{spent:,.0f} | Top Category: {top_cat} | Status: {status}"


if __name__ == "__main__":
    assert grade_score(78) == "A"
    assert grade_score(-5) == "Invalid"
    assert [is_prime(x) for x in [1, 2, 7, 15, 29]] == [False, True, True, False, True]

    demo_ledger: list[dict] = []
    add_entry(demo_ledger, "transport", 2500, "Campus shuttle")
    add_entry(demo_ledger, "data", 3000, "MTN bundle")
    add_entry(demo_ledger, "transport", 2000, "Evening commute")
    print(budget_report(demo_ledger, 10000))
