
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Project directory
PROJECT_DIR = Path(__file__).resolve().parents[1]

# Load cleaned dataset
DATA_PATH = PROJECT_DIR / "data" / "processed" / "telco_churn_cleaned.csv"
df = pd.read_csv(DATA_PATH)

# Dataset overview
print("CUSTOMER CHURN DATASET")
print(df.head())
print("\nDataset Shape:")
print(df.shape)

print("\nChurn Distribution:")
print(df["Churn"].value_counts())

print("\nChurn Percentage:")
print(df["Churn"].value_counts(normalize=True) * 100)


# EDA 2: Customer Churn Distribution
plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Churn",
    hue="Churn",
    palette="Set2",
    legend=False
)

plt.title("Customer Churn Distribution")
plt.xlabel("Customer Status")
plt.ylabel("Number of Customers")
plt.xticks([0, 1], ["Retained", "Churned"])
plt.tight_layout()

plt.savefig(
    PROJECT_DIR / "data" / "processed" / "customer_churn_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# EDA 3: Customer Churn by Contract Type
print("\nChurn by Contract Type:")
print(pd.crosstab(df["Contract"], df["Churn"]))

plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="Contract",
    hue="Churn",
    palette="Set2"
)

plt.title("Customer Churn by Contract Type")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")
plt.legend(title="Customer Status", labels=["Retained", "Churned"])
plt.tight_layout()

plt.savefig(
    PROJECT_DIR / "data" / "processed" / "churn_by_contract.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# EDA 4: Customer Churn by Tenure

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="tenure",
    hue="Churn",
    bins=30,
    multiple="stack",
    palette="Set2"
)

plt.title("Customer Churn Distribution by Tenure")
plt.xlabel("Tenure (Months)")
plt.ylabel("Number of Customers")

plt.tight_layout()

plt.savefig(
    PROJECT_DIR / "data" / "processed" / "churn_by_tenure.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# EDA 5: Customer Churn by Monthly Charges

plt.figure(figsize=(10, 6))

sns.boxplot(
    data=df,
    x="Churn",
    y="MonthlyCharges",
    hue="Churn",
    palette="Set2",
    legend=False
)

plt.title("Customer Churn by Monthly Charges")
plt.xlabel("Customer Status")
plt.ylabel("Monthly Charges")

plt.xticks([0, 1], ["Retained", "Churned"])

plt.tight_layout()

plt.savefig(
    PROJECT_DIR / "data" / "processed" / "churn_by_monthly_charges.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# EDA 6: Customer Churn by Internet Service

print("\nChurn by Internet Service:")
print(pd.crosstab(df["InternetService"], df["Churn"]))

plt.figure(figsize=(9, 6))

sns.countplot(
    data=df,
    x="InternetService",
    hue="Churn",
    palette="Set2"
)

plt.title("Customer Churn by Internet Service")
plt.xlabel("Internet Service")
plt.ylabel("Number of Customers")

plt.legend(
    title="Customer Status",
    labels=["Retained", "Churned"]
)

plt.tight_layout()

plt.savefig(
    PROJECT_DIR / "data" / "processed" / "churn_by_internet_service.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# EDA 7: Customer Churn by Payment Method

print("\nChurn by Payment Method:")
print(pd.crosstab(df["PaymentMethod"], df["Churn"]))

plt.figure(figsize=(11, 6))

sns.countplot(
    data=df,
    x="PaymentMethod",
    hue="Churn",
    palette="Set2"
)

plt.title("Customer Churn by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Number of Customers")

plt.xticks(rotation=15, ha="right")

plt.legend(
    title="Customer Status",
    labels=["Retained", "Churned"]
)

plt.tight_layout()

plt.savefig(
    PROJECT_DIR / "data" / "processed" / "churn_by_payment_method.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()
