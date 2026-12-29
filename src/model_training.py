
import pandas as pd
import matplotlib.pyplot as plt

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_DIR / "data" / "processed" / "telco_churn_cleaned.csv"

df = pd.read_csv(DATA_PATH)

# Remove customer ID
df = df.drop(columns=["customerID"])

# Separate features and target
X = df.drop(columns=["Churn"])
y = df["Churn"]

# Encode categorical variables
X = pd.get_dummies(X, drop_first=True, dtype=int)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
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

# Calculate feature importance
importance = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTOP 10 CUSTOMER CHURN FACTORS")
print(importance.head(10).to_string(index=False))

# Plot top 10 features
top_features = importance.head(10).sort_values(
    by="Importance"
)

plt.figure(figsize=(10, 6))

plt.barh(
    top_features["Feature"],
    top_features["Importance"]
)

plt.title("Top 10 Customer Churn Features")
plt.xlabel("Feature Importance")
plt.ylabel("Features")

plt.tight_layout()

plt.savefig(
    PROJECT_DIR / "data" / "processed" / "feature_importance.png",
    dpi=300
)

plt.show()
plt.close()

print("\nFeature importance analysis completed!")
