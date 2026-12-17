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

test_periods = {
    "Fold 1": "P4",
    "Fold 2": "P5",
    "Fold 3": "P6"
}

capacities = [1, 2, 5, 10, 15]

results = []

for fold_name, period in test_periods.items():

    test = df[df["Period"] == period]

    total_transactions = len(test)
    total_fraud = int(test["isFraud"].sum())

    for capacity in capacities:

        reviewed = round(total_transactions * capacity / 100)

        # Expected result from a random selection.
        expected_fraud = reviewed * total_fraud / total_transactions

        results.append({
            "fold": fold_name,
            "review_capacity_percent": capacity,
            "transactions_reviewed": reviewed,
            "expected_fraud_found": round(expected_fraud, 2),
            "fraud_capture_percent": round(
                capacity, 2
            ),
            "expected_precision_percent": round(
                total_fraud / total_transactions * 100, 2
            )
        })

summary = pd.DataFrame(results)

print("\nRANDOM REVIEW BASELINE")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/random_review_baseline.csv",
    index=False
)

print("\nSaved: reports/random_review_baseline.csv")
