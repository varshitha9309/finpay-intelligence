import pandas as pd
from sklearn.model_selection import train_test_split

# Load processed FinPay dataset
df = pd.read_csv(
    "data/processed/finpay_business_transactions.csv"
)

print("=" * 60)
print("FINPAY - MODEL DATA PREPARATION")
print("=" * 60)

# Remove transaction identifier because it is not a
# meaningful behavioural predictor
df = df.drop(columns=["TransactionID"])

# Separate target and input features
X = df.drop(columns=["isFraud"])
y = df["isFraud"]

print("\n1. DATASET INFORMATION")
print("Total records:", len(df))
print("Number of features:", X.shape[1])

print("\n2. TARGET DISTRIBUTION")
print(y.value_counts())
print("\nFraud percentage:", round(y.mean() * 100, 2), "%")

# Split into training and testing datasets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\n3. TRAINING AND TESTING SPLIT")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))

print("\nTraining fraud rate:", round(y_train.mean() * 100, 2), "%")
print("Testing fraud rate:", round(y_test.mean() * 100, 2), "%")

# Save datasets for the modelling stage
X_train.to_csv("data/processed/X_train.csv", index=False)
X_test.to_csv("data/processed/X_test.csv", index=False)
y_train.to_csv("data/processed/y_train.csv", index=False)
y_test.to_csv("data/processed/y_test.csv", index=False)

print("\nModel datasets saved successfully!")
print("\nMODEL DATA PREPARATION COMPLETED!")
