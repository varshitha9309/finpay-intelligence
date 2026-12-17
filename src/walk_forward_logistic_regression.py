import pandas as pd
import numpy as np

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression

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

features = [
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

numeric_features = [
    "TransactionDT",
    "TransactionAmt",
    "Has_Identity_Record"
]

categorical_features = [
    "ProductCD",
    "card4",
    "card6",
    "P_emaildomain",
    "R_emaildomain",
    "DeviceType",
    "DeviceInfo"
]

preprocessor = ColumnTransformer(
    transformers=[
        (
            "numeric",
            Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler())
            ]),
            numeric_features
        ),
        (
            "categorical",
            Pipeline([
                ("imputer", SimpleImputer(strategy="constant", fill_value="Unknown")),
                ("encoder", OneHotEncoder(
                    handle_unknown="ignore",
                    min_frequency=100,
                    max_categories=50
                ))
            ]),
            categorical_features
        )
    ]
)

folds = [
    ("Fold 1", ["P1", "P2", "P3"], "P4"),
    ("Fold 2", ["P1", "P2", "P3", "P4"], "P5"),
    ("Fold 3", ["P1", "P2", "P3", "P4", "P5"], "P6")
]

capacities = [1, 2, 5, 10, 15]

results = []

for fold_name, development_periods, test_period in folds:

    print(f"\nTraining {fold_name}...")

    train = df[df["Period"].isin(development_periods)]
    test = df[df["Period"] == test_period].copy()

    X_train = train[features]
    y_train = train["isFraud"]

    X_test = test[features]
    y_test = test["isFraud"]

    model = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(
            class_weight="balanced",
            max_iter=1000,
            solver="liblinear",
            random_state=42
        ))
    ])

    model.fit(X_train, y_train)

    probabilities = model.predict_proba(X_test)[:, 1]

    test_results = pd.DataFrame({
        "probability": probabilities,
        "actual": y_test.to_numpy()
    })

    total_fraud = int(test_results["actual"].sum())
    total_transactions = len(test_results)

    for capacity in capacities:

        review_count = int(
            np.ceil(total_transactions * capacity / 100)
        )

        cutoff = test_results["probability"].nlargest(
            review_count
        ).iloc[-1]

        above = test_results[
            test_results["probability"] > cutoff
        ]

        tied = test_results[
            test_results["probability"] == cutoff
        ]

        remaining = review_count - len(above)

        expected_fraud = (
            above["actual"].sum()
            + remaining * tied["actual"].mean()
        )

        results.append({
            "fold": fold_name,
            "review_capacity_percent": capacity,
            "transactions_reviewed": review_count,
            "expected_fraud_found": round(expected_fraud, 2),
            "fraud_capture_percent": round(
                expected_fraud / total_fraud * 100, 2
            ),
            "expected_precision_percent": round(
                expected_fraud / review_count * 100, 2
            )
        })

    print(f"{fold_name} completed.")

summary = pd.DataFrame(results)

print("\nWALK-FORWARD LOGISTIC REGRESSION RESULTS")
print(summary.to_string(index=False))

summary.to_csv(
    "reports/walk_forward_logistic_regression.csv",
    index=False
)

print("\nSaved: reports/walk_forward_logistic_regression.csv")
