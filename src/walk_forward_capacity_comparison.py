import pandas as pd
import numpy as np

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

df["risk_score"] = (
    (df["ProductCD"] == "C").astype(int)
    + (df["DeviceType"] == "mobile").astype(int)
    + (df["Has_Identity_Record"] == 1).astype(int)
    + (df["card6"] == "credit").astype(int)
)

test_periods = {
    "Fold 1": "P4",
    "Fold 2": "P5",
    "Fold 3": "P6"
}

capacities = [1, 2, 5, 10, 15]

results = []

for fold_name, period in test_periods.items():

    test = df[df["Period"] == period].copy()

    total_fraud = int(test["isFraud"].sum())
    total_transactions = len(test)

    for capacity in capacities:

        review_count = int(
            np.ceil(total_transactions * capacity / 100)
        )

        # Select all transactions tied at the cutoff.
        cutoff = test["risk_score"].nlargest(review_count).iloc[-1]

        above = test[test["risk_score"] > cutoff]
        tied = test[test["risk_score"] == cutoff]

        remaining = review_count - len(above)

        expected_fraud = (
            above["isFraud"].sum()
            + remaining * tied["isFraud"].mean()
        )

        results.append({
            "fold": fold_name,
            "review_capacity_percent": capacity,
            "transactions_reviewed": review_count,
            "expected_fraud_found": round(expected_fraud, 2),
            "fraud_capture_percent": round(
                expected_fraud / total_fraud * 100, 2
            ),
            "expected_precision_percent": round(
                expected_fraud / review_count * 100, 2
            )
        })

summary = pd.DataFrame(results)

print("\nWALK-FORWARD REVIEW CAPACITY COMPARISON")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/walk_forward_capacity_comparison.csv",
    index=False
)

print("\nSaved: reports/walk_forward_capacity_comparison.csv")
