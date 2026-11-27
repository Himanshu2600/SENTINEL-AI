# 🏦 Bank Transaction Fraud Detection & Risk Analytics

**A Machine Learning & SQL-based approach to detecting financial fraud.**

![Fraud Detection](https://img.freepik.com/free-vector/gradient-stock-market-concept_23-2149166910.jpg)

## 📌 Project Overview
As a Computer Science student interested in FinTech, I built this project to simulate a real-world fraud detection system. The goal was not just to train a model, but to build an end-to-end pipeline that includes **Data Engineering (SQL)**, **Exploratory Data Analysis (Python)**, **Machine Learning (Random Forest)**, and an **Interactive Dashboard (Streamlit)**.

## 🛠️ Tech Stack
- **Python**: Core logic, data processing.
- **SQL (SQLite)**: Data storage, complex queries for risk segmentation.
- **Pandas & Seaborn**: EDA and visualization.
- **Scikit-Learn**: Machine Learning (Logistic Regression, Random Forest).
- **Streamlit**: Interactive Dashboard for real-time scoring.

---

## 📊 Dataset & Setup
The dataset consists of **10,000+ realistic banking transactions**, generated to reflect actual fraud patterns:
- **High-Value Transactions**: > $1,000.
- **Time-Based Fraud**: Occurring between 11 PM - 4 AM.
- **Location Mismatch**: International transactions.
- **Account History**: New accounts (< 3 months) are riskier.

### 📂 Folder Structure
```
FraudDetectionProject/
│
├── data/                   # Raw CSV data
├── sql/                    # SQL scripts (Schema, Analysis)
├── models/                 # Trained ML models (.pkl)
├── notebooks/              # Jupyter Notebooks (Experiments)
├── plots/                  # Generated EDA plots
├── src/                    # Source Code
│   ├── generate_data.py    # Synthetic Data Generator
│   ├── data_loader.py      # ETL Script (CSV -> SQLite)
│   ├── eda.py              # Automated Analysis
│   ├── model.py            # Model Training Pipeline
│   └── dashboard.py        # Streamlit App
├── requirements.txt        # Dependencies
└── README.md               # Project Documentation
```

---

## 🚀 Key Features

### 1. SQL Analytics
I used SQL not just for querying, but for risk segmentation using **CASE** statements and **Window Functions**.
- **Fraud Rate Calculation**: ~0.5% - 1.0% (Realistic imbalance).
- **Risk Scoring**: Categorizing transactions into *Low, Medium, High* risk.
- **Temporal Analysis**: Tracking fraud spikes during night hours.

### 2. Machine Learning Model
I compared **Logistic Regression** and **Random Forest**.
- **Challenge**: The data was highly imbalanced (only ~50 fraud cases per 10000).
- **Solution**: Used `class_weight='balanced'` and `StratifiedShuffleSplit`.
- **Result**: **Random Forest** outperformed Logistic Regression with better **Recall** (catching more fraud).

### 3. Interactive Dashboard
The Streamlit app allows risk analysts to:
- 📊 Explore raw data with filters.
- 📈 Visualize fraud trends by location and channel.
- 🤖 Input transaction details to get a **Real-time Fraud Probability**.

---

## 🧠 Business Insights & Project Journey

### 💡 What I Learned
1. **Recall > Precision**: In fraud detection, it's better to flag a few legit transactions as suspicious (False Positive) than to let a fraudster drain an account (False Negative).
2. **Features Matter**: 'Hour of Day' and 'Transaction Frequency' were stronger predictors than just 'Amount'.
3. **Rule-Based Hybrid**: ML is great, but simple rules (e.g., "If Amount > $5k & New Account -> Block") are faster and necessary as safety nets.

### 🚧 Challenges
- **Data Generation**: Creating realistic "patterns" was hard. Random data is too easy to separate. I had to manually inject logic like "Fraud count increases at 2 AM".
- **Integration**: Connecting SQL, Python, and Streamlit required careful path management.

### 🔮 Future Improvements
- Implement **Graph Neural Networks (GNN)** to detect fraud rings (connected accounts).
- Dockerize the application for easier deployment.
- Add a **Real-time API** using FastAPI.

---

## 🏃 How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Generate Data & Load to DB:
   ```bash
   python src/generate_data.py
   python src/data_loader.py
   ```
3. Train Model:
   ```bash
   python src/model.py
   ```
4. Run Dashboard:
   ```bash
   python -m streamlit run src/dashboard.py
   ```
