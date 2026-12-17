
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"

transaction_file = DATA_DIR / "train_transaction.csv"
identity_file = DATA_DIR / "train_identity.csv"

print("=" * 60)
print("FINPAY 2.0 - FULL DATASET PROFILE")
print("=" * 60)

# Load transaction dataset
transactions = pd.read_csv(transaction_file)

# Load identity dataset
identity = pd.read_csv(identity_file)

# Basic dimensions
print("\n1. DATASET DIMENSIONS")
print("Transactions:", transactions.shape)
print("Identity:", identity.shape)

# Fraud distribution
print("\n2. FRAUD DISTRIBUTION")
print(transactions["isFraud"].value_counts())

print("\nFraud percentages:")
print(
    transactions["isFraud"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

# Missing values
print("\n3. MISSING VALUES")
print(
    "Transaction missing cells:",
    transactions.isnull().sum().sum()
)

print(
    "Identity missing cells:",
    identity.isnull().sum().sum()
)

# Transaction amount
print("\n4. TRANSACTION AMOUNT SUMMARY")
print(transactions["TransactionAmt"].describe())

# Duplicate records
print("\n5. DUPLICATE CHECK")
print(
    "Duplicate transaction IDs:",
    transactions["TransactionID"].duplicated().sum()
)

print(
    "Duplicate identity IDs:",
    identity["TransactionID"].duplicated().sum()
)

print("\nFULL DATASET PROFILING COMPLETED!")
