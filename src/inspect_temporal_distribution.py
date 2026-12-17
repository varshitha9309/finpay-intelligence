import pandas as pd

df = pd.read_csv(
    "data/processed/finpay_business_transactions.csv",
    usecols=["TransactionID", "TransactionDT", "isFraud"]
)

# Convert relative transaction time into elapsed days
df["TransactionDay"] = df["TransactionDT"] / 86400

print("\nTEMPORAL DATASET OVERVIEW")

print("\nMinimum TransactionDT:", df["TransactionDT"].min())
print("Maximum TransactionDT:", df["TransactionDT"].max())

print("\nMinimum Transaction Day:", df["TransactionDay"].min())
print("Maximum Transaction Day:", df["TransactionDay"].max())

print("\nTransaction distribution by day:")

daily = (
    df.groupby(df["TransactionDay"].astype(int))
    .agg(
        total_transactions=("TransactionID", "count"),
        fraud_transactions=("isFraud", "sum")
    )
)

daily["fraud_rate_percent"] = (
    daily["fraud_transactions"]
    / daily["total_transactions"] * 100
).round(2)

print(daily.to_string())

print("\nDaily summary:")
print(daily.describe().round(2))

daily.to_csv(
    "reports/daily_transaction_distribution.csv"
)

print("\nSaved: reports/daily_transaction_distribution.csv")
