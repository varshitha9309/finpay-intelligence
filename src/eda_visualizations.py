import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load processed dataset
df = pd.read_csv("data/processed/finpay_business_transactions.csv")

# Set visual style
sns.set_theme(style="whitegrid")

# Create output folder for charts
import os
os.makedirs("reports/charts", exist_ok=True)

# Fraud vs Legitimate Transactions
fraud_counts = df["isFraud"].value_counts().sort_index()

plt.figure(figsize=(8, 5))
sns.barplot(
    x=["Legitimate", "Fraudulent"],
    y=fraud_counts.values
)

plt.title("Legitimate vs Fraudulent Transactions")
plt.xlabel("Transaction Type")
plt.ylabel("Number of Transactions")

for i, value in enumerate(fraud_counts.values):
    plt.text(i, value, f"{value:,}", ha="center", va="bottom")

plt.tight_layout()
plt.savefig("reports/charts/fraud_distribution.png", dpi=300)
plt.show()

print("First visualization completed!")


# 2. Fraud Rate by Product Category

product_fraud = df.groupby("ProductCD").agg(
    transactions=("isFraud", "count"),
    fraud_cases=("isFraud", "sum")
)

product_fraud["fraud_rate"] = (
    product_fraud["fraud_cases"] /
    product_fraud["transactions"] * 100
)

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    data=product_fraud.reset_index(),
    x="ProductCD",
    y="fraud_rate"
)

plt.title("Fraud Rate by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Fraud Rate (%)")

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=3)

plt.tight_layout()
plt.savefig(
    "reports/charts/fraud_rate_by_product.png",
    dpi=300
)
plt.show()

print("\nFraud rate by product category:")
print(product_fraud.round(2))

print("\nSecond visualization completed!")



# 3. Fraud Rate by Transaction Amount Range

df["Amount_Range"] = pd.cut(
    df["TransactionAmt"],
    bins=[0, 50, 100, 500, 1000, float("inf")],
    labels=["0-50", "50-100", "100-500", "500-1000", "1000+"]
)

amount_analysis = df.groupby(
    "Amount_Range", observed=True
).agg(
    transactions=("isFraud", "count"),
    fraud_cases=("isFraud", "sum")
)

amount_analysis["fraud_rate"] = (
    amount_analysis["fraud_cases"] /
    amount_analysis["transactions"] * 100
)

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    x=amount_analysis.index.astype(str),
    y=amount_analysis["fraud_rate"]
)

plt.title("Fraud Rate by Transaction Amount Range")
plt.xlabel("Transaction Amount")
plt.ylabel("Fraud Rate (%)")

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=3)

plt.tight_layout()
plt.savefig(
    "reports/charts/fraud_rate_by_amount.png",
    dpi=300
)
plt.show()

print("\nFraud rate by transaction amount:")
print(amount_analysis.round(2))

print("\nThird visualization completed!")


# 4. Fraud Rate Across Transaction Time Periods

# Divide transactions into 10 chronological groups
df["Time_Period"] = pd.qcut(
    df["TransactionDT"].rank(method="first"),
    q=10,
    labels=[f"Period {i}" for i in range(1, 11)]
)

time_analysis = df.groupby(
    "Time_Period", observed=True
).agg(
    transactions=("isFraud", "count"),
    fraud_cases=("isFraud", "sum")
)

time_analysis["fraud_rate"] = (
    time_analysis["fraud_cases"] /
    time_analysis["transactions"] * 100
)

plt.figure(figsize=(11, 5))

ax = sns.barplot(
    x=time_analysis.index,
    y=time_analysis["fraud_rate"]
)

plt.title("Fraud Rate Across Transaction Time Periods")
plt.xlabel("Chronological Transaction Period")
plt.ylabel("Fraud Rate (%)")
plt.xticks(rotation=30)

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=3)

plt.tight_layout()
plt.savefig(
    "reports/charts/fraud_rate_by_time.png",
    dpi=300
)
plt.show()

print("\nFraud rate across time periods:")
print(time_analysis.round(2))

print("\nFourth visualization completed!")


# 5. Fraud Rate by Card Network and Card Type

card_analysis = df.copy()

card_analysis["card4"] = (
    card_analysis["card4"].fillna("Unknown")
)

card_analysis["card6"] = (
    card_analysis["card6"].fillna("Unknown")
)

card_fraud = card_analysis.groupby(
    ["card4", "card6"]
).agg(
    transactions=("isFraud", "count"),
    fraud_cases=("isFraud", "sum")
).reset_index()

card_fraud["fraud_rate"] = (
    card_fraud["fraud_cases"] /
    card_fraud["transactions"] * 100
)

# Exclude very small groups for more reliable comparisons
card_fraud = card_fraud[
    card_fraud["transactions"] >= 500
]

plt.figure(figsize=(11, 6))

ax = sns.barplot(
    data=card_fraud,
    x="card4",
    y="fraud_rate",
    hue="card6"
)

plt.title("Fraud Rate by Card Network and Card Type")
plt.xlabel("Card Network")
plt.ylabel("Fraud Rate (%)")
plt.legend(title="Card Type")

for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.2f",
        padding=2,
        fontsize=8
    )

plt.tight_layout()
plt.savefig(
    "reports/charts/fraud_by_card_network_type.png",
    dpi=300
)
plt.show()

print("\nFraud rate by card network and type:")
print(card_fraud.round(2))

print("\nFifth visualization completed!")



# 6. Fraud Rate by Device Type

device_analysis = df.copy()

device_analysis["DeviceType"] = (
    device_analysis["DeviceType"].fillna("Unknown")
)

device_fraud = device_analysis.groupby(
    "DeviceType"
).agg(
    transactions=("isFraud", "count"),
    fraud_cases=("isFraud", "sum")
).reset_index()

device_fraud["fraud_rate"] = (
    device_fraud["fraud_cases"] /
    device_fraud["transactions"] * 100
)

# Exclude groups with fewer than 500 transactions
device_fraud = device_fraud[
    device_fraud["transactions"] >= 500
]

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    data=device_fraud,
    x="DeviceType",
    y="fraud_rate"
)

plt.title("Fraud Rate by Device Type")
plt.xlabel("Device Type")
plt.ylabel("Fraud Rate (%)")

for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.2f%%",
        padding=3
    )

plt.tight_layout()
plt.savefig(
    "reports/charts/fraud_by_device_type.png",
    dpi=300
)
plt.show()

print("\nFraud rate by device type:")
print(device_fraud.round(2))

print("\nSixth visualization completed!")


# 7. Fraud Rate by Identity Record Availability

identity_analysis = df.groupby(
    "Has_Identity_Record"
).agg(
    transactions=("isFraud", "count"),
    fraud_cases=("isFraud", "sum")
)

identity_analysis["fraud_rate"] = (
    identity_analysis["fraud_cases"] /
    identity_analysis["transactions"] * 100
)

identity_analysis = identity_analysis.reset_index()

identity_analysis["Identity_Status"] = (
    identity_analysis["Has_Identity_Record"]
    .map({
        0: "No Identity Record",
        1: "Identity Record Available"
    })
)

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    data=identity_analysis,
    x="Identity_Status",
    y="fraud_rate"
)

plt.title("Fraud Rate by Identity Record Availability")
plt.xlabel("Identity Information")
plt.ylabel("Fraud Rate (%)")

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=3)

plt.tight_layout()
plt.savefig(
    "reports/charts/fraud_by_identity_availability.png",
    dpi=300
)
plt.show()

print("\nFraud rate by identity availability:")
print(identity_analysis.round(2))

print("\nSeventh visualization completed!")


# 8. Fraud Rate by Purchaser Email Domain

email_analysis = df.copy()

email_analysis["P_emaildomain"] = (
    email_analysis["P_emaildomain"].fillna("Unknown")
)

email_fraud = email_analysis.groupby(
    "P_emaildomain"
).agg(
    transactions=("isFraud", "count"),
    fraud_cases=("isFraud", "sum")
).reset_index()

email_fraud["fraud_rate"] = (
    email_fraud["fraud_cases"] /
    email_fraud["transactions"] * 100
)

# Keep domains with at least 500 transactions
email_fraud = email_fraud[
    email_fraud["transactions"] >= 500
]

# Display the 10 domains with highest fraud rates
email_fraud = email_fraud.sort_values(
    "fraud_rate", ascending=False
).head(10)

plt.figure(figsize=(12, 6))

ax = sns.barplot(
    data=email_fraud,
    x="P_emaildomain",
    y="fraud_rate"
)

plt.title("Top 10 Purchaser Email Domains by Fraud Rate")
plt.xlabel("Purchaser Email Domain")
plt.ylabel("Fraud Rate (%)")
plt.xticks(rotation=45, ha="right")

for container in ax.containers:
    ax.bar_label(container, fmt="%.2f%%", padding=3, fontsize=8)

plt.tight_layout()
plt.savefig(
    "reports/charts/fraud_by_email_domain.png",
    dpi=300
)
plt.show()

print("\nFraud rate by purchaser email domain:")
print(email_fraud.round(2))

print("\nEighth visualization completed!")

# 9. Number of Fraudulent Transactions by Product Category

product_counts = df.groupby("ProductCD").agg(
    transactions=("isFraud", "count"),
    fraud_cases=("isFraud", "sum")
).reset_index()

plt.figure(figsize=(9, 5))

ax = sns.barplot(
    data=product_counts,
    x="ProductCD",
    y="fraud_cases"
)

plt.title("Number of Fraudulent Transactions by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Number of Fraudulent Transactions")

for container in ax.containers:
    ax.bar_label(container, fmt="%.0f", padding=3)

plt.tight_layout()
plt.savefig(
    "reports/charts/fraud_count_by_product.png",
    dpi=300
)
plt.show()

print("\nFraud cases by product category:")
print(product_counts)

print("\nNinth visualization completed!")


# 10. Total Fraudulent Transaction Value by Product Category

fraud_value = df[df["isFraud"] == 1].groupby(
    "ProductCD"
).agg(
    fraud_cases=("isFraud", "count"),
    total_fraud_value=("TransactionAmt", "sum"),
    average_fraud_amount=("TransactionAmt", "mean")
).reset_index()

fraud_value = fraud_value.sort_values(
    "total_fraud_value", ascending=False
)

plt.figure(figsize=(10, 5))

ax = sns.barplot(
    data=fraud_value,
    x="ProductCD",
    y="total_fraud_value"
)

plt.title("Total Fraudulent Transaction Value by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Fraudulent Transaction Value")

for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.0f",
        padding=3,
        fontsize=8
    )

plt.tight_layout()
plt.savefig(
    "reports/charts/fraud_value_by_product.png",
    dpi=300
)
plt.show()

print("\nFraudulent transaction value by product:")
print(fraud_value.round(2))

print("\nTenth visualization completed!")
