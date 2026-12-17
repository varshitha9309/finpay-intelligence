import pandas as pd

df = pd.read_csv(
    "data/processed/finpay_risk_scored_transactions.csv"
)

# Sort from highest to lowest risk score
df = df.sort_values(
    "Risk_Score",
    ascending=False
).reset_index(drop=True)

total_transactions = len(df)
total_fraud = df["isFraud"].sum()

# Test different review capacities
capacities = [1000, 5000, 10000, 25000, 50000, 100000]

results = []

for capacity in capacities:
    reviewed = df.head(capacity)

    fraud_found = reviewed["isFraud"].sum()

    results.append({
        "review_capacity": capacity,
        "fraud_found": fraud_found,
        "fraud_capture_percent": round(
            fraud_found / total_fraud * 100, 2
        ),
        "precision_percent": round(
            fraud_found / capacity * 100, 2
        ),
        "review_percentage": round(
            capacity / total_transactions * 100, 2
        )
    })

result_df = pd.DataFrame(results)

print("\nREVIEW CAPACITY ANALYSIS")
print(result_df.to_string(index=False))

result_df.to_csv(
    "reports/review_capacity_analysis.csv",
    index=False
)

print("\nSaved: reports/review_capacity_analysis.csv")
