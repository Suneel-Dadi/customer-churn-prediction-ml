
import pandas as pd
from pathlib import Path

# 1. Define project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]

RAW_PATH = PROJECT_DIR / "data" / "raw" / "Telco-Customer-Churn.csv"

PROCESSED_PATH = PROJECT_DIR / "data" / "processed" / "telco_churn_cleaned.csv"

# 2. Load original dataset
df = pd.read_csv(RAW_PATH)

print("Original Dataset Shape:", df.shape)

# 3. Remove duplicate records
df = df.drop_duplicates()

print("After Removing Duplicates:", df.shape)

# 4. Clean TotalCharges column
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# 5. Handle missing TotalCharges
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Customers with zero tenure have no accumulated charges
df.loc[
    df["tenure"] == 0, "TotalCharges"
] = 0

# Handle any remaining missing TotalCharges
df["TotalCharges"] = df["TotalCharges"].fillna(
    df["TotalCharges"].median()
)

# 6. Convert Churn into numerical values
df["Churn"] = df["Churn"].map({
    "Yes": 1,
    "No": 0
})

# 7. Check target variable
if df["Churn"].isnull().any():
    raise ValueError("Unexpected values found in Churn column")

# 8. Check missing values after cleaning
print("\nMissing values after cleaning:")
print(df.isnull().sum())

# 9. Save cleaned dataset
PROCESSED_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)

df.to_csv(PROCESSED_PATH, index=False)

print("\nCleaned dataset saved successfully!")

print("Final Dataset Shape:", df.shape)

print("\nChurn Distribution:")
print(df["Churn"].value_counts())
