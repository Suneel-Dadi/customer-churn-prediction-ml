
import pandas as pd
from pathlib import Path

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_DIR / "data" / "processed" / "telco_churn_cleaned.csv"

df = pd.read_csv(DATA_PATH)

# Keep customer IDs for the final report
customer_ids = df["customerID"]

# Prepare features and target
X = df.drop(columns=["customerID", "Churn"])
y = df["Churn"]

# Encode categorical columns
X = pd.get_dummies(X, drop_first=True, dtype=int)

# Split training and testing data
X_train, X_test, y_train, y_test, id_train, id_test = train_test_split(
    X,
    y,
    customer_ids,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Train Random Forest
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# Predict churn probability
churn_probability = model.predict_proba(X_test)[:, 1]

# Create customer risk report
results = pd.DataFrame({
    "CustomerID": id_test.values,
    "Actual_Churn": y_test.values,
    "Churn_Probability": churn_probability
})

# Assign risk segments
def assign_risk(probability):
    if probability < 0.30:
        return "Low Risk"
    elif probability < 0.60:
        return "Medium Risk"
    else:
        return "High Risk"

results["Risk_Segment"] = results["Churn_Probability"].apply(assign_risk)

# Save results
OUTPUT_PATH = PROJECT_DIR / "data" / "processed" / "customer_risk_segments.csv"

results.to_csv(OUTPUT_PATH, index=False)

print("\nCUSTOMER RISK SEGMENTATION COMPLETED")

print("\nRisk Segment Distribution:")
print(results["Risk_Segment"].value_counts())

print("\nFirst 10 Customer Risk Records:")
print(results.head(10).to_string(index=False))

print("\nRisk report saved successfully!")
