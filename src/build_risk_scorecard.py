import pandas as pd

# 1. Load the existing business dataset
input_file = "data/processed/finpay_business_transactions.csv"

df = pd.read_csv(input_file)

# 2. Initialise risk scores and reason codes
df["Risk_Score"] = 0
df["Risk_Reasons"] = ""

# 3. Define preliminary business rules
rules = [
    (
        df["ProductCD"].eq("C"),
        30,
        "High-risk product category"
    ),
    (
        df["DeviceType"].eq("mobile"),
        25,
        "Mobile device"
    ),
    (
        df["Has_Identity_Record"].eq(1),
        15,
        "Identity record available"
    ),
    (
        df["card4"].eq("discover"),
        15,
        "Discover card network"
    ),
    (
        df["card6"].eq("credit"),
        10,
        "Credit card"
    ),
    (
        df["DeviceType"].eq("desktop"),
        10,
        "Desktop device"
    )
]

# 4. Calculate scores and record explanations
reasons = []

for condition, points, reason in rules:
    df.loc[condition, "Risk_Score"] += points
    reasons.append(condition.map({True: reason, False: ""}))

df["Risk_Reasons"] = pd.concat(reasons, axis=1).apply(
    lambda row: "; ".join(value for value in row if value),
    axis=1
)

# 5. Assign risk categories
def classify_risk(score):
    if score >= 60:
        return "Very High"
    elif score >= 40:
        return "High"
    elif score >= 20:
        return "Moderate"
    else:
        return "Low"

df["Risk_Level"] = df["Risk_Score"].apply(classify_risk)

# 6. Save the scored transactions
output_file = "data/processed/finpay_risk_scored_transactions.csv"

df.to_csv(output_file, index=False)

# 7. Display summary results
print("\nRISK SCORECARD CREATED SUCCESSFULLY")

print("\nRisk Level Distribution:")
print(df["Risk_Level"].value_counts())

print("\nAverage Risk Score:")
print(round(df["Risk_Score"].mean(), 2))

print("\nTop 10 Highest-Risk Transactions:")
print(
    df.sort_values("Risk_Score", ascending=False)[
        ["TransactionID", "TransactionAmt", "Risk_Score",
         "Risk_Level", "Risk_Reasons"]
    ].head(10).to_string(index=False)
)

print(f"\nSaved file: {output_file}")
print(f"Total transactions scored: {len(df):,}")
