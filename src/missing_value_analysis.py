import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

print("=" * 60)
print("FINPAY - MISSING VALUE ANALYSIS")
print("=" * 60)

# Load datasets
transactions = pd.read_csv(DATA_DIR / "train_transaction.csv")
identity = pd.read_csv(DATA_DIR / "train_identity.csv")

# 1. Missing values in transaction dataset
transaction_missing = pd.DataFrame({
    "Missing_Count": transactions.isnull().sum(),
    "Missing_Percentage": transactions.isnull().mean() * 100
})

transaction_missing = transaction_missing.sort_values(
    "Missing_Percentage", ascending=False
).round(2)

print("\nTOP 25 TRANSACTION COLUMNS WITH MISSING VALUES")
print(transaction_missing.head(25))

# 2. Missing values in identity dataset
identity_missing = pd.DataFrame({
    "Missing_Count": identity.isnull().sum(),
    "Missing_Percentage": identity.isnull().mean() * 100
})

identity_missing = identity_missing.sort_values(
    "Missing_Percentage", ascending=False
).round(2)

print("\nTOP 20 IDENTITY COLUMNS WITH MISSING VALUES")
print(identity_missing.head(20))

# 3. Identity data availability
identity_coverage = transactions["TransactionID"].isin(
    identity["TransactionID"]
).mean() * 100

print("\nIDENTITY DATA COVERAGE")
print(f"{identity_coverage:.2f}% of transactions have identity records")

# 4. Fraud distribution by transaction amount
transactions["Amount_Range"] = pd.cut(
    transactions["TransactionAmt"],
    bins=[0, 50, 100, 500, 1000, float("inf")],
    labels=["0-50", "50-100", "100-500", "500-1000", "1000+"]
)

amount_analysis = transactions.groupby(
    "Amount_Range", observed=False
)["isFraud"].agg(
    Total_Transactions="count",
    Fraud_Transactions="sum",
    Fraud_Rate="mean"
)

amount_analysis["Fraud_Rate"] = (
    amount_analysis["Fraud_Rate"] * 100
).round(2)

print("\nFRAUD ANALYSIS BY TRANSACTION AMOUNT")
print(amount_analysis)

# 5. Save reports
transaction_missing.to_csv(
    REPORT_DIR / "transaction_missing_values.csv"
)

identity_missing.to_csv(
    REPORT_DIR / "identity_missing_values.csv"
)

amount_analysis.to_csv(
    REPORT_DIR / "fraud_by_amount_range.csv"
)

print("\nReports saved successfully in the reports folder.")
