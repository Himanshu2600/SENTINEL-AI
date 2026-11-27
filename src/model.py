import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
import sqlite3
import os
import joblib

# Define paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'sql', 'fraud_detection.db')
MODEL_DIR = os.path.join(BASE_DIR, 'models')

if not os.path.exists(MODEL_DIR):
    os.makedirs(MODEL_DIR)

def train_model():
    print("Loading data for training...")
    if not os.path.exists(DB_PATH):
        print("Database not found. Run data_loader.py first.")
        return

    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM transactions", conn)
    conn.close()

    print(f"Data Loaded. Shape: {df.shape}")

    # Feature Engineering
    # Extract Hour from Transaction Time
    df['hour'] = pd.to_datetime(df['transaction_time']).dt.hour
    
    # Define features and target
    # Dropping IDs, and Time (using 'hour' instead)
    X = df.drop(columns=['transaction_id', 'customer_id', 'transaction_time', 'is_fraud'])
    y = df['is_fraud']
    
    # Identify categorical and numerical columns
    categorical_features = ['transaction_type', 'transaction_channel', 'merchant_category', 'location', 'device_type']
    numerical_features = ['transaction_amount', 'customer_age', 'account_age_months', 'is_international', 'previous_fraud_count', 'transaction_frequency_last_24h', 'hour']

    # Preprocessing Pipeline
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numerical_features),
            ('cat', OneHotEncoder(handle_unknown='ignore'), categorical_features)
        ])

    # Train Test Split
    print("Splitting data...")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    # Dictionary to store results
    results = {}

    # 1. Logistic Regression (Baseline)
    print("\nTraining Logistic Regression...")
    lr_pipeline = Pipeline([
        ('preprocessor', preprocessor),
        ('classifier', LogisticRegression(class_weight='balanced', max_iter=1000, random_state=42))
    ])
    lr_pipeline.fit(X_train, y_train)
    y_pred_lr = lr_pipeline.predict(X_test)
    
    results['Logistic Regression'] = {
        'Accuracy': accuracy_score(y_test, y_pred_lr),
        'Precision': precision_score(y_test, y_pred_lr),
        'Recall': recall_score(y_test, y_pred_lr),
        'F1 Score': f1_score(y_test, y_pred_lr)
    }

    # 2. Random Forest (Advanced)
    print("Training Random Forest...")
    rf_pipeline = Pipeline([
        ('preprocessor', preprocessor),
        ('classifier', RandomForestClassifier(class_weight='balanced', n_estimators=100, random_state=42))
    ])
    rf_pipeline.fit(X_train, y_train)
    y_pred_rf = rf_pipeline.predict(X_test)
    
    results['Random Forest'] = {
        'Accuracy': accuracy_score(y_test, y_pred_rf),
        'Precision': precision_score(y_test, y_pred_rf),
        'Recall': recall_score(y_test, y_pred_rf),
        'F1 Score': f1_score(y_test, y_pred_rf)
    }

    # Compare and Print Results
    print("\n--- Model Comparison Results ---")
    for model_name, metrics in results.items():
        print(f"\n{model_name}:")
        for metric, value in metrics.items():
            print(f"  {metric}: {value:.4f}")
            
    print("\n--- Insight ---")
    print("Recall is critical in fraud detection because missing a fraud case (False Negative) is more costly than flagging a legit transaction (False Positive).")
    
    # Select best model (Prioritizing Recall/F1)
    # For this project, we'll save the Random Forest as it generally handles non-linear patterns better
    best_model = rf_pipeline
    joblib.dump(best_model, os.path.join(MODEL_DIR, 'fraud_detection_pipeline.pkl'))
    print(f"\nBest model (Random Forest) saved to {os.path.join(MODEL_DIR, 'fraud_detection_pipeline.pkl')}")

    # Also save X_test columns for dashboard to know expected input structure if needed (though pipeline handles it)
    # But for dashboard form, we need to know the columns.
    # The dashboard will need to match the input dataframe structure of X_train.
    
if __name__ == "__main__":
    train_model()
