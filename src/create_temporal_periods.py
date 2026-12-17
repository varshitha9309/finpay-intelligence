import pandas as pd

df = pd.read_csv(
    "data/processed/finpay_business_transactions.csv"
)

# Calculate transaction day
df["TransactionDay"] = (
    df["TransactionDT"] // 86400
).astype(int)

# Assign chronological periods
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

# Summarise each period
summary = (
    df.groupby("Period", observed=True)
    .agg(
        start_day=("TransactionDay", "min"),
        end_day=("TransactionDay", "max"),
        total_transactions=("TransactionID", "count"),
        fraud_transactions=("isFraud", "sum")
    )
    .reset_index()
)

summary["fraud_rate_percent"] = (
    summary["fraud_transactions"]
    / summary["total_transactions"] * 100
).round(2)

print("\nCHRONOLOGICAL PERIOD SUMMARY")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/temporal_period_summary.csv",
    index=False
)

print("\nSaved: reports/temporal_period_summary.csv")
