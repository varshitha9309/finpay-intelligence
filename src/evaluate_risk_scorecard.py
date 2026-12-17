import pandas as pd

# Load scored transactions
df = pd.read_csv(
    "data/processed/finpay_risk_scored_transactions.csv"
)

# Evaluate fraud performance by risk level
summary = (
    df.groupby("Risk_Level")
    .agg(
        total_transactions=("TransactionID", "count"),
        fraud_transactions=("isFraud", "sum"),
        average_risk_score=("Risk_Score", "mean")
    )
    .reset_index()
)

# Calculate fraud rate and fraud capture
summary["fraud_rate_percent"] = (
    summary["fraud_transactions"]
    / summary["total_transactions"] * 100
).round(2)

total_fraud = df["isFraud"].sum()

summary["fraud_capture_percent"] = (
    summary["fraud_transactions"] / total_fraud * 100
).round(2)

# Sort in logical risk order
risk_order = ["Low", "Moderate", "High", "Very High"]

summary["Risk_Level"] = pd.Categorical(
    summary["Risk_Level"],
    categories=risk_order,
    ordered=True
)

summary = summary.sort_values("Risk_Level")

print("\nRISK SCORECARD PERFORMANCE")
print(summary.to_string(index=False))

# Save evaluation
summary.to_csv(
    "reports/risk_scorecard_performance.csv",
    index=False
)

print("\nSaved: reports/risk_scorecard_performance.csv")
