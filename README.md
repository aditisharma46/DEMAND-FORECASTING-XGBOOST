# 📈 Demand Forecasting using XGBoost

A machine learning project for predicting product demand using an XGBoost regression model and an interactive Streamlit application.

The project includes exploratory data analysis, data preprocessing, categorical encoding, model training, hyperparameter tuning, model evaluation, and a web-based interface for making demand predictions.

---

## 🚀 Project Overview

Demand forecasting helps businesses estimate product demand and make better decisions related to:

- Inventory management
- Pricing
- Promotions
- Stock planning
- Supply chain operations
- Product availability

This project uses historical retail data to train an XGBoost regression model that predicts product demand based on pricing, inventory, promotion, and product category information.

---

## ✨ Features

- 📊 Exploratory Data Analysis
- 🧹 Data preprocessing
- 🔤 Categorical feature encoding
- 🤖 XGBoost regression
- ⚙️ Hyperparameter tuning using RandomizedSearchCV
- 📈 Model evaluation using RMSE
- 🧠 Feature importance analysis
- 💾 Saved trained model
- 🌐 Interactive Streamlit application
- 🔮 Real-time demand prediction

---

## 🏗️ Project Structure

```text
DEMAND-FORECASTING-XGBOOST/
│
├── data/
│   ├── demand_forecasting.csv
│   └── preprocessed_demand_forecasting.csv
│
├── models/
│   ├── label_encoders.pkl
│   └── xgboost_demand_model.pkl
│
├── notebooks/
│   ├── analysis.ipynb
│   └── machine_learning.ipynb
│
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```



## 📊 Dataset

The project uses historical retail data containing information related to product pricing, inventory, promotions, competitor pricing, product categories, and demand.

### Main Features

| Feature | Description |
|---|---|
| `Price` | Product selling price |
| `Discount` | Applied discount |
| `Inventory Level` | Current inventory level |
| `Promotion` | Promotion indicator |
| `Competitor Pricing` | Competitor's product price |
| `Category` | Product category |
| `Demand` | Target variable representing product demand |

The dataset is first explored and analyzed before being processed for machine learning.




## 🎯 Machine Learning Problem

This project solves a supervised regression problem.

### Objective

The objective is to predict the expected demand for a product based on its available pricing, inventory, promotion, competitor, and category information.

### Target Variable
Demand
Input Features
Price
Discount
Inventory Level
Promotion
Competitor Pricing
Category

The model learns the relationship between these input features and historical demand values and uses the learned patterns to generate demand predictions for new inputs.




## 🧠 Machine Learning Workflow

The project follows the following machine learning pipeline:
```text
Raw Dataset
     │
     ▼
Exploratory Data Analysis
     │
     ▼
Data Preprocessing
     │
     ▼
Feature Selection
     │
     ▼
Categorical Encoding
     │
     ▼
Train/Test Split
     │
     ▼
XGBoost Regression
     │
     ▼
Hyperparameter Tuning
     │
     ▼
Model Evaluation
     │
     ▼
Save Model + Encoders
     │
     ▼
Streamlit Application
     │
     ▼
Demand Prediction
```
               