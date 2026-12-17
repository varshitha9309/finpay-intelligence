import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(
    "reports/scorecard_vs_logistic_average.csv"
)

plt.figure(figsize=(10, 6))

plt.plot(
    df["review_capacity_percent"],
    df["scorecard_precision"],
    marker="o",
    label="Rule-Based Scorecard"
)

plt.plot(
    df["review_capacity_percent"],
    df["logistic_precision"],
    marker="o",
    label="Logistic Regression"
)

plt.title("Precision vs Review Capacity")
plt.xlabel("Review Capacity (%)")
plt.ylabel("Precision (%)")

plt.xticks(df["review_capacity_percent"])
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig(
    "reports/model_precision_comparison.png",
    dpi=300
)

plt.show()

print("Chart saved: reports/model_precision_comparison.png")
