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
    ("Fold 1", ["P1", "P2", "P3"], "P4"),
    ("Fold 2", ["P1", "P2", "P3", "P4"], "P5"),
    ("Fold 3", ["P1", "P2", "P3", "P4", "P5"], "P6")
]

all_test_results = []

for fold_name, development_periods, test_period in folds:

    train = df[df["Period"].isin(development_periods)]
    test = df[df["Period"] == test_period].copy()

    baseline = train["isFraud"].mean()

    # Fixed indicators; training risk ratios are reported for reference only.
    factor_rules = {}

    for column, category in [
        ("ProductCD", "C"),
        ("DeviceType", "mobile"),
        ("Has_Identity_Record", 1),
        ("card6", "credit")
    ]:

        category_value = category

        if column == "Has_Identity_Record":
            category_value = int(category)

        category_data = train[train[column] == category_value]

        fraud_rate = category_data["isFraud"].mean()

        risk_ratio = fraud_rate / baseline

        factor_rules[column] = {
            "category": category_value,
            "risk_ratio": risk_ratio
        }

    # Apply equal-weight rules to the test period.
    test["risk_score"] = 0

    for column, rule in factor_rules.items():

        test.loc[
            test[column] == rule["category"],
            "risk_score"
        ] += 1

    test["risk_level"] = pd.cut(
        test["risk_score"],
        bins=[-1, 0, 1, 2, 4],
        labels=["Low", "Moderate", "High", "Very High"]
    )

    test["fold"] = fold_name

    all_test_results.append(test)

    print(f"\n{fold_name} — FIXED RULES (TRAINING RISK RATIOS)")

    for column, rule in factor_rules.items():
        print(
            column,
            rule["category"],
            "Risk ratio:",
            round(rule["risk_ratio"], 2)
        )

results = pd.concat(all_test_results, ignore_index=True)

summary = (
    results.groupby(
        ["fold", "risk_level"],
        observed=True
    )
    .agg(
        transactions=("isFraud", "count"),
        fraud_transactions=("isFraud", "sum"),
        average_score=("risk_score", "mean")
    )
    .reset_index()
)

summary["fraud_rate_percent"] = (
    summary["fraud_transactions"]
    / summary["transactions"] * 100
).round(2)

print("\nOUT-OF-TIME RISK SCORECARD RESULTS")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/walk_forward_scorecard_results.csv",
    index=False
)

print("\nSaved: reports/walk_forward_scorecard_results.csv")
