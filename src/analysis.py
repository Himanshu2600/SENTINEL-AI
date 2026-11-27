import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Define paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'sql', 'fraud_detection.db')
PLOTS_DIR = os.path.join(BASE_DIR, 'plots')

if not os.path.exists(PLOTS_DIR):
    os.makedirs(PLOTS_DIR)

def perform_eda():
    """Performs Exploratory Data Analysis and saves plots."""
    print("Connecting to database...")
    if not os.path.exists(DB_PATH):
        print("Database not found. Run data_loader.py first.")
        return

    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM transactions", conn)
    conn.close()

    print(f"Loaded {len(df)} records for analysis.")

    # 1. Distribution of Fraud vs Non-Fraud
    plt.figure(figsize=(6, 4))
    sns.countplot(x='is_fraud', data=df)
    plt.title('Distribution of Fraud Transactions')
    plt.xlabel('Is Fraud (0 = No, 1 = Yes)')
    plt.ylabel('Count')
    plt.savefig(os.path.join(PLOTS_DIR, 'fraud_distribution.png'))
    print("Saved fraud_distribution.png")

    # 2. Transaction Amount Distribution (Fraud vs Legit)
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='is_fraud', y='transaction_amount', data=df)
    plt.title('Transaction Amount by Fraud Status')
    plt.savefig(os.path.join(PLOTS_DIR, 'amount_boxplot.png'))
    print("Saved amount_boxplot.png")

    # 3. Transaction Type Analysis
    plt.figure(figsize=(10, 6))
    sns.countplot(x='transaction_type', hue='is_fraud', data=df)
    plt.title('Fraud by Transaction Type')
    plt.xticks(rotation=45)
    plt.savefig(os.path.join(PLOTS_DIR, 'fraud_by_type.png'))
    print("Saved fraud_by_type.png")

    # 4. Correlation Matrix
    plt.figure(figsize=(8, 6))
    numeric_df = df.select_dtypes(include=['float64', 'int64'])
    sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm')
    plt.title('Correlation Matrix')
    plt.savefig(os.path.join(PLOTS_DIR, 'correlation_matrix.png'))
    print("Saved correlation_matrix.png")

import sqlite3
if __name__ == "__main__":
    perform_eda()
