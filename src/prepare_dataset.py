import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 60)
print("FINPAY - DATA PREPARATION")
print("=" * 60)

# Load original datasets
transactions = pd.read_csv(
    RAW_DIR / "train_transaction.csv"
)

identity = pd.read_csv(
    RAW_DIR / "train_identity.csv"
)

print("\nOriginal transaction rows:", len(transactions))

# Merge identity information without losing transactions
df = transactions.merge(
    identity,
    on="TransactionID",
    how="left",
    validate="one_to_one",
    indicator=True
)

# Create identity availability indicator
df["Has_Identity_Record"] = (
    df["_merge"] == "both"
).astype("int8")

df = df.drop(columns=["_merge"])

# Select interpretable business columns
selected_columns = [
    "TransactionID",
    "isFraud",
    "TransactionDT",
    "TransactionAmt",
    "ProductCD",
    "card4",
    "card6",
    "P_emaildomain",
    "R_emaildomain",
    "DeviceType",
    "DeviceInfo",
    "Has_Identity_Record"
]

business_df = df[selected_columns].copy()

# Basic validation
print("\nPrepared dataset shape:", business_df.shape)

print(
    "\nDuplicate transaction IDs:",
    business_df["TransactionID"].duplicated().sum()
)

print(
    "\nFraud distribution:"
)
print(business_df["isFraud"].value_counts())

print(
    "\nIdentity record coverage:",
    round(
        business_df["Has_Identity_Record"].mean() * 100,
        2
    ),
    "%"
)

# Save processed dataset
output_file = (
    PROCESSED_DIR / "finpay_business_transactions.csv"
)

business_df.to_csv(output_file, index=False)

print("\nSaved:", output_file)
print("DATA PREPARATION COMPLETED!")


# Final saved-file validation
print("\n" + "=" * 60)
print("SAVED DATASET VALIDATION")
print("=" * 60)

check_df = pd.read_csv(output_file)

print("\nSaved file shape:", check_df.shape)

print("\nColumn names:")
print(check_df.columns.tolist())

print("\nMissing values:")
print(check_df.isnull().sum())

print("\nIdentity record distribution:")
print(check_df["Has_Identity_Record"].value_counts())

print("\nTransaction amount statistics:")
print(check_df["TransactionAmt"].describe())

print("\nSaved dataset validation completed!")
