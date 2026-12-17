import pandas as pd
import numpy as np
from scipy import stats

# Load processed dataset
df = pd.read_csv(
    "data/processed/finpay_business_transactions.csv"
)

print("=" * 60)
print("FINPAY - STATISTICAL ANALYSIS")
print("=" * 60)

# 1. Basic transaction statistics
print("\n1. TRANSACTION STATISTICS")

print(
    df.groupby("isFraud")["TransactionAmt"]
    .agg(["count", "mean", "median", "std", "min", "max"])
    .round(2)
)

# 2. Fraud rate
fraud_rate = df["isFraud"].mean() * 100

print("\n2. OVERALL FRAUD RATE")
print(f"{fraud_rate:.2f}%")

# 3. Compare transaction amounts
fraud_amounts = df.loc[
    df["isFraud"] == 1, "TransactionAmt"
]

legitimate_amounts = df.loc[
    df["isFraud"] == 0, "TransactionAmt"
]

print("\n3. TRANSACTION AMOUNT COMPARISON")

print("Fraud average:", round(fraud_amounts.mean(), 2))
print("Legitimate average:", round(legitimate_amounts.mean(), 2))

# 4. Mann-Whitney U test
u_statistic, p_value = stats.mannwhitneyu(
    fraud_amounts,
    legitimate_amounts,
    alternative="two-sided"
)

print("\n4. MANN-WHITNEY U TEST")
print("U statistic:", u_statistic)
print("P-value:", p_value)

if p_value < 0.05:
    print("Result: Statistically significant difference detected.")
else:
    print("Result: No statistically significant difference detected.")

# 5. Fraud distribution by product
print("\n5. FRAUD RATE BY PRODUCT CATEGORY")

product_analysis = (
    df.groupby("ProductCD")
    .agg(
        transactions=("isFraud", "count"),
        fraud_cases=("isFraud", "sum"),
        average_amount=("TransactionAmt", "mean")
    )
)

product_analysis["fraud_rate"] = (
    product_analysis["fraud_cases"]
    / product_analysis["transactions"] * 100
)

print(product_analysis.round(2))

print("\nSTATISTICAL ANALYSIS COMPLETED!")
