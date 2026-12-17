import pandas as pd

df = pd.read_csv(
    "data/processed/finpay_business_transactions.csv"
)

df["TransactionDay"] = (
    df["TransactionDT"] // 86400
).astype(int)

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

folds = [
    ("Fold 1", ["P1", "P2", "P3"]),
    ("Fold 2", ["P1", "P2", "P3", "P4"]),
    ("Fold 3", ["P1", "P2", "P3", "P4", "P5"])
]

risk_columns = [
    "ProductCD",
    "card4",
    "card6",
    "DeviceType",
    "Has_Identity_Record"
]

all_results = []

for fold_name, development_periods in folds:

    train = df[df["Period"].isin(development_periods)]

    baseline = train["isFraud"].mean() * 100

    for column in risk_columns:

        analysis = (
            train.groupby(column, dropna=False)
            .agg(
                transactions=("isFraud", "count"),
                fraud_transactions=("isFraud", "sum")
            )
            .reset_index()
        )

        analysis["fraud_rate_percent"] = (
            analysis["fraud_transactions"]
            / analysis["transactions"] * 100
        ).round(2)

        analysis["baseline_fraud_rate_percent"] = round(
            baseline, 2
        )

        analysis["risk_ratio"] = (
            analysis["fraud_rate_percent"] / baseline
        ).round(2)
        analysis["category"] = analysis[column].fillna("Unknown").astype(str)
        analysis["fold"] = fold_name
        analysis["risk_factor"] = column

        all_results.append(analysis)

result = pd.concat(all_results, ignore_index=True)

result.to_csv(
    "reports/training_risk_factors.csv",
    index=False
)

print("\nTRAINING-ONLY RISK FACTOR ANALYSIS")
print(
    result[
        [
            "fold",
            "risk_factor",
            "category",
            "transactions",
            "fraud_rate_percent",
            "risk_ratio"
        ]
    ].to_string(index=False)
)

print("\nSaved: reports/training_risk_factors.csv")
