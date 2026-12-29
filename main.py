
import pandas as pd
from pathlib import Path

# 1. Define dataset path
DATA_PATH = Path("data/raw/Telco-Customer-Churn.csv")

# 2. Load dataset
df = pd.read_csv(DATA_PATH)

# 3. Display first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# 4. Dataset dimensions
print("\nDATASET SHAPE")
print(df.shape)

# 5. Column information
print("\nDATASET INFORMATION")
df.info()

# 6. Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 7. Churn distribution
print("\nCHURN DISTRIBUTION")
print(df["Churn"].value_counts())

# 8. Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# 9. Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())
