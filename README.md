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

## Dashboard Screenshots

### Dashboard Overview
![Dashboard Overview](01_dashboard_overview.png.jpeg)

### High Risk Customer Segmentation
![High Risk](02_high_risk_segmentation.png.jpeg)

### Medium Risk Customer Segmentation
![Medium Risk](1.%2002_medium_risk_segmentation.png.jpeg)

### Low Risk Customer Segmentation
![Low Risk](02_low_risk_segmentation.png.jpeg)

### Model Performance
![Model Performance](03_model_performance.png.jpeg)

### Customer Recommendation
![Customer Recommendation](04_customer_recommendation.png.jpeg)

## How to Run

Clone the repository:

```bash
git clone https://github.com/Suneel-Dadi/customer-churn-prediction-ml.git
```

Navigate to the project folder:

```bash
cd customer-churn-prediction-ml
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit dashboard:

```bash
streamlit run src/app.py
```


## Project Limitations

- Model performance can be improved through hyperparameter tuning.
- Risk thresholds are initial illustrative thresholds.
- Retention recommendations use rule-based logic.
- Risk segmentation currently covers the test dataset.

## Author

**Suneel Dadi**

GitHub: https://github.com/Suneel-Dadi
