
import streamlit as st
import pandas as pd
from pathlib import Path

from llm_recommendation import generate_recommendation

# Dashboard configuration
st.set_page_config(
    page_title="Customer Churn Analytics",
    page_icon="📊",
    layout="wide"
)

# Project paths
PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_DIR / "data" / "processed" / "telco_churn_cleaned.csv"
RISK_PATH = PROJECT_DIR / "data" / "processed" / "customer_risk_segments.csv"
MODEL_PATH = PROJECT_DIR / "data" / "processed" / "model_comparison.csv"

# Load data
df = pd.read_csv(DATA_PATH)
risk_df = pd.read_csv(RISK_PATH)
model_df = pd.read_csv(MODEL_PATH)

# Sidebar
st.sidebar.title("📊 Churn Analytics")
st.sidebar.write("Customer Churn Prediction System")
st.sidebar.divider()
st.sidebar.subheader("Project Information")
st.sidebar.write("Machine Learning Based Customer Analysis")
st.sidebar.write("Python | Pandas | Scikit-learn | Streamlit")

# Main title
st.title("Customer Churn Prediction Dashboard")
st.caption("Customer Analytics | Risk Segmentation | Retention Strategies")

st.divider()

# KPI metrics
total_customers = len(df)
churned_customers = int(df["Churn"].sum())
churn_rate = churned_customers / total_customers * 100

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", f"{total_customers:,}")
col2.metric("Churned Customers", f"{churned_customers:,}")
col3.metric("Customer Churn Rate", f"{churn_rate:.2f}%")

st.divider()

# Churn distribution
st.subheader("Customer Churn Analysis")

churn_counts = df["Churn"].value_counts().sort_index()
churn_counts.index = ["Stayed" if i == 0 else "Churned" for i in churn_counts.index]

st.bar_chart(churn_counts)

st.divider()

# Risk segmentation
st.subheader("Customer Risk Segmentation")

risk_order = ["Low Risk", "Medium Risk", "High Risk"]
risk_counts = risk_df["Risk_Segment"].value_counts().reindex(
    risk_order, fill_value=0
)

risk_col1, risk_col2, risk_col3 = st.columns(3)

risk_col1.metric("Low Risk", int(risk_counts["Low Risk"]))
risk_col2.metric("Medium Risk", int(risk_counts["Medium Risk"]))
risk_col3.metric("High Risk", int(risk_counts["High Risk"]))

st.bar_chart(risk_counts)

risk_percentages = (risk_counts / len(risk_df) * 100).round(2)

st.write("Risk Segment Distribution (%)")
st.dataframe(
    risk_percentages.rename("Percentage"),
    use_container_width=True
)

st.divider()

# Model performance
st.subheader("Machine Learning Model Performance")

st.dataframe(model_df, use_container_width=True)

st.divider()

# Customer analysis
st.subheader("Individual Customer Risk Analysis")

customer_id = st.selectbox(
    "Select Customer ID",
    risk_df["CustomerID"].tolist()
)

customer = risk_df[
    risk_df["CustomerID"] == customer_id
].iloc[0]

col1, col2 = st.columns(2)

col1.metric("Risk Segment", customer["Risk_Segment"])
col2.metric(
    "Churn Probability",
    f'{customer["Churn_Probability"]:.2%}'
)

# Retention recommendation
st.subheader("Recommended Retention Action")

recommendation = generate_recommendation(
    customer["Risk_Segment"],
    0,
    0
)

st.info(recommendation)

st.divider()

st.caption("Customer Churn Prediction Project | Built with Python and Streamlit")
