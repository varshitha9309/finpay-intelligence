import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(exist_ok=True)

print("=" * 60)
print("FINPAY - MISSINGNESS VS FRAUD ANALYSIS")
print("=" * 60)

# Load only the columns needed
transaction_cols = [
    "TransactionID",
    "isFraud",
    "TransactionAmt",
    "dist2",
    "D7",
    "D13",
    "D14",
    "D12",
    "D6",
    "D9",
    "D8"
]

identity_cols = [
    "TransactionID",
    "id_24",
    "id_25",
    "id_07",
    "id_08",
    "id_21",
    "id_26",
    "id_23",
    "id_27",
    "id_22",
    "DeviceType",
    "DeviceInfo"
]

transactions = pd.read_csv(
    DATA_DIR / "train_transaction.csv",
    usecols=transaction_cols
)

identity = pd.read_csv(
    DATA_DIR / "train_identity.csv",
    usecols=identity_cols
)

# Preserve every transaction
df = transactions.merge(
    identity,
    on="TransactionID",
    how="left",
    validate="one_to_one"
)

print("\n1. IDENTITY MATCH RATE BY FRAUD STATUS")

df["Has_Identity"] = df["TransactionID"].isin(
    identity["TransactionID"]
)

identity_analysis = df.groupby("isFraud")["Has_Identity"].agg(
    Transactions="count",
    With_Identity="sum",
    Identity_Coverage="mean"
)

identity_analysis["Identity_Coverage"] *= 100

print(identity_analysis.round(2))

# 2. Missingness comparison for selected columns
selected_columns = [
    "dist2", "D7", "D13", "D14", "D12",
    "D6", "D9", "D8",
    "id_24", "id_25", "id_07", "id_08",
    "id_21", "id_26", "id_23", "id_27",
    "id_22", "DeviceInfo"
]

results = []

for column in selected_columns:
    for fraud_status in [0, 1]:
        subset = df[df["isFraud"] == fraud_status]

        results.append({
            "Column": column,
            "Fraud_Status": fraud_status,
            "Missing_Count": subset[column].isna().sum(),
            "Missing_Percentage": subset[column].isna().mean() * 100
        })

missingness_comparison = pd.DataFrame(results)

print("\n2. MISSINGNESS BY FRAUD STATUS")
print(
    missingness_comparison.pivot(
        index="Column",
        columns="Fraud_Status",
        values="Missing_Percentage"
    ).round(2)
)

# 3. Save results
identity_analysis.to_csv(
    REPORT_DIR / "identity_coverage_by_fraud.csv"
)

missingness_comparison.to_csv(
    REPORT_DIR / "missingness_by_fraud.csv",
    index=False
)

print("\nReports saved in the reports folder.")
print("\nMISSINGNESS VS FRAUD ANALYSIS COMPLETED!")
