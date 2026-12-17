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

folds = {
    "Fold 1": "P4",
    "Fold 2": "P5",
    "Fold 3": "P6"
}

results = []

for fold_name, test_period in folds.items():

    test = df[df["Period"] == test_period].copy()

    baseline_fraud = int(test["isFraud"].sum())

    # Recreate the same four-indicator scorecard.
    test["risk_score"] = (
        (test["ProductCD"] == "C").astype(int)
        + (test["DeviceType"] == "mobile").astype(int)
        + (test["Has_Identity_Record"] == 1).astype(int)
        + (test["card6"] == "credit").astype(int)
    )

    test["risk_level"] = pd.cut(
        test["risk_score"],
        bins=[-1, 0, 1, 2, 4],
        labels=["Low", "Moderate", "High", "Very High"]
    )

    selected = test[test["risk_score"] >= 2]

    reviewed = len(selected)
    fraud_found = int(selected["isFraud"].sum())

    results.append({
        "fold": fold_name,
        "total_transactions": len(test),
        "total_fraud": baseline_fraud,
        "transactions_reviewed": reviewed,
        "fraud_found": fraud_found,
        "review_percentage": round(
            reviewed / len(test) * 100, 2
        ),
        "fraud_capture_percentage": round(
            fraud_found / baseline_fraud * 100, 2
        ),
        "precision_percentage": round(
            fraud_found / reviewed * 100, 2
        )
    })

summary = pd.DataFrame(results)

print("\nWALK-FORWARD OPERATIONAL PERFORMANCE")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/walk_forward_operational_performance.csv",
    index=False
)

print("\nSaved: reports/walk_forward_operational_performance.csv")
