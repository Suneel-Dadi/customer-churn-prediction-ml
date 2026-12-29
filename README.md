@'
# Customer Churn Prediction and Risk Segmentation System

## Project Overview
This project uses machine learning to analyze telecom customer data, predict customer churn, identify high-risk customers, and provide rule-based retention recommendations through an interactive Streamlit dashboard.

## Project Objectives
- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Customer churn analysis
- Machine learning model training
- Model performance comparison
- Feature importance analysis
- Customer risk segmentation
- Rule-based retention recommendations
- Interactive Streamlit dashboard

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit

## Machine Learning Models
1. Logistic Regression
2. Random Forest Classifier

## Model Performance

| Model | Accuracy | Precision | Recall | F1 Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 80.70% | 65.84% | 56.68% | 60.92% |
| Random Forest | 76.93% | 55.88% | 62.30% | 58.91% |

## Risk Segmentation
Customers in the test dataset are classified into:
- Low Risk
- Medium Risk
- High Risk

## Dashboard Features
- Total customer overview
- Churn rate analysis
- Risk segment distribution
- Model performance comparison
- Individual customer risk analysis
- Retention recommendations

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt