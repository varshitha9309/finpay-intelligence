import pandas as pd

df = pd.read_csv(
    "data/processed/finpay_risk_scored_transactions.csv"
)

total_transactions = len(df)
total_fraud = df["isFraud"].sum()

# Group transactions by score to handle tied scores fairly
score_groups = (
    df.groupby("Risk_Score")
    .agg(
        transactions=("TransactionID", "count"),
        fraud_transactions=("isFraud", "sum")
    )
    .reset_index()
    .sort_values("Risk_Score", ascending=False)
)

capacities = [1000, 5000, 10000, 25000, 50000, 100000]

results = []

for capacity in capacities:
    remaining = capacity
    expected_fraud_found = 0.0

    for _, group in score_groups.iterrows():
        if remaining <= 0:
            break

        group_size = int(group["transactions"])
        group_fraud = int(group["fraud_transactions"])

        selected = min(remaining, group_size)

        # Expected fraud from a partial selection of tied scores
        expected_fraud_found += (
            selected / group_size
        ) * group_fraud

        remaining -= selected

    results.append({
        "review_capacity": capacity,
        "expected_fraud_found": round(expected_fraud_found, 2),
        "expected_fraud_capture_percent": round(
            expected_fraud_found / total_fraud * 100, 2
        ),
        "expected_precision_percent": round(
            expected_fraud_found / capacity * 100, 2
        ),
        "review_percentage": round(
            capacity / total_transactions * 100, 2
        )
    })

result_df = pd.DataFrame(results)

print("\nTIE-AWARE REVIEW CAPACITY ANALYSIS")
print(result_df.to_string(index=False))

result_df.to_csv(
    "reports/review_capacity_tie_aware.csv",
    index=False
)

print("\nSaved: reports/review_capacity_tie_aware.csv")
