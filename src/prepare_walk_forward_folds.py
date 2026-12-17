import pandas as pd

df = pd.read_csv(
    "data/processed/finpay_business_transactions.csv"
)

df["TransactionDay"] = (
    df["TransactionDT"] // 86400
).astype(int)

def assign_period(day):
    if day <= 30:
        return "P1"
    elif day <= 60:
        return "P2"
    elif day <= 91:
        return "P3"
    elif day <= 121:
        return "P4"
    elif day <= 151:
        return "P5"
    else:
        return "P6"

df["Period"] = df["TransactionDay"].apply(assign_period)

folds = [
    ("Fold 1", ["P1", "P2", "P3"], "P4"),
    ("Fold 2", ["P1", "P2", "P3", "P4"], "P5"),
    ("Fold 3", ["P1", "P2", "P3", "P4", "P5"], "P6")
]

results = []

for fold_name, development_periods, test_period in folds:

    development = df[df["Period"].isin(development_periods)]
    test = df[df["Period"] == test_period]

    results.append({
        "fold": fold_name,
        "development_periods": ", ".join(development_periods),
        "test_period": test_period,
        "development_transactions": len(development),
        "development_fraud": int(development["isFraud"].sum()),
        "test_transactions": len(test),
        "test_fraud": int(test["isFraud"].sum()),
        "test_fraud_rate_percent": round(
            test["isFraud"].mean() * 100, 2
        )
    })

summary = pd.DataFrame(results)

print("\nWALK-FORWARD FOLD SUMMARY")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/walk_forward_fold_summary.csv",
    index=False
)

print("\nSaved: reports/walk_forward_fold_summary.csv")
