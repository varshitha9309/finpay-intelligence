
import pandas as pd

scorecard = pd.read_csv(
    "reports/walk_forward_capacity_comparison.csv"
)

logistic = pd.read_csv(
    "reports/walk_forward_logistic_regression.csv"
)

comparison = scorecard.merge(
    logistic,
    on=["fold", "review_capacity_percent"],
    suffixes=("_scorecard", "_logistic")
)

comparison["capture_difference"] = (
    comparison["fraud_capture_percent_logistic"]
    - comparison["fraud_capture_percent_scorecard"]
).round(2)

print("\nSCORECARD VS LOGISTIC REGRESSION")

columns = [
    "fold",
    "review_capacity_percent",
    "fraud_capture_percent_scorecard",
    "fraud_capture_percent_logistic",
    "capture_difference"
]

print(comparison[columns].to_string(index=False))

average = (
    comparison.groupby("review_capacity_percent")
    .agg(
        scorecard_capture=(
            "fraud_capture_percent_scorecard", "mean"
        ),
        logistic_capture=(
            "fraud_capture_percent_logistic", "mean"
        ),
        scorecard_precision=(
            "expected_precision_percent_scorecard", "mean"
        ),
        logistic_precision=(
            "expected_precision_percent_logistic", "mean"
        )
    )
    .reset_index()
)

print("\nAVERAGE PERFORMANCE ACROSS THREE FOLDS")
print(average.round(2).to_string(index=False))

comparison.to_csv(
    "reports/scorecard_vs_logistic_fold_comparison.csv",
    index=False
)

average.to_csv(
    "reports/scorecard_vs_logistic_average.csv",
    index=False
)

print("\nSaved both comparison reports.")
