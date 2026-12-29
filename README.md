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
## Customer Churn Prediction Dashboard
<img width="1600" height="850" alt="01_dashboard_overview png" src="https://github.com/user-attachments/assets/6d2d7007-d18b-41ab-9c86-c60ba09206f2" />
<img width="1600" height="772" alt="01_dashboard_overview png 2" src="https://github.com/user-attachments/assets/07f515de-b6ad-4c4a-bbb7-c761d4c3cfdd" />

## Customer Risk Segmentation
<img width="1600" height="770" alt="02_risk_segmentation png" src="https://github.com/user-attachments/assets/566987ec-6c16-4fd1-813f-0baca9ab3064" />

##Machine Learning Model Performance
<img width="1600" height="678" alt="03_model_performance png" src="https://github.com/user-attachments/assets/5e3670f8-3a7b-4b15-b200-eabe2e727eac" />

## low risk 
<img width="1600" height="763" alt="02_low__risk_segmentation png" src="https://github.com/user-attachments/assets/a8bc9927-22ff-4fe0-9c0c-852584d065c2" />

## Medium Risk
<img width="1600" height="772" alt="1  02_medium_risk_segmentation png" src="https://github.com/user-attachments/assets/71a6e461-6e9a-4bfb-8ee5-f73aa32ece0e" />

## High Risk
<img width="1600" height="761" alt="02_high__risk_segmentation png" src="https://github.com/user-attachments/assets/27525b14-ff49-4437-97f8-3d64e7aad54b" />

## Model Performance
<img width="1600" height="678" alt="03_model_performance png" src="https://github.com/user-attachments/assets/ce0e3905-5b21-4ff2-8f0a-4c51bf695b8c" />

## Customer Recommendation
<img width="1600" height="764" alt="04_customer_recommendation png" src="https://github.com/user-attachments/assets/c023d915-d534-4670-9f87-9c3718549a6a" />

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
