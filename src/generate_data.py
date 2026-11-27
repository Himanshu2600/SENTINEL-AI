import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# file paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)
OUTPUT_FILE = os.path.join(DATA_DIR, 'bank_transaction_fraud_dataset.csv')

# Configuration
NUM_TRANSACTIONS = 10000
NUM_CUSTOMERS = 2000

# Lists for categorical data
TRANSACTION_TYPES = ['Purchase', 'Withdrawal', 'Transfer', 'Bill Payment', 'Deposit']
CHANNELS = ['Mobile App', 'Web Portal', 'ATM', 'Branch', 'POS Terminal']
MERCHANT_CATEGORIES = ['Retail', 'Travel', 'Dining', 'Utilities', 'Entertainment', 'Grocery', 'Electronics', 'Unknown']
LOCATIONS = ['New York', 'London', 'Singapore', 'Mumbai', 'Tokyo', 'Paris', 'Sydney', 'Dubai']
DEVICE_TYPES = ['Mobile', 'Desktop', 'Tablet', 'IoT', 'Unknown']

def generate_data(num_transactions):
    print(f"Generating {num_transactions} transactions...")
    
    data = []
    
    # Generate Customers first to have consistent user profiles
    customers = []
    for cid in range(1, NUM_CUSTOMERS + 1):
        customers.append({
            'Customer_ID': cid,
            'Customer_Age': random.randint(18, 80),
            'Account_Age_Months': random.randint(1, 120),
            'Previous_Fraud_Count': 0 if random.random() > 0.1 else random.randint(1, 3) # 10% have history
        })
    
    start_date = datetime.now() - timedelta(days=90)
    
    for i in range(1, num_transactions + 1):
        # Pick a random customer
        customer = random.choice(customers)
        
        # Base transaction details
        txn_id = i
        txn_time = start_date + timedelta(minutes=random.randint(0, 90*24*60))
        txn_hour = txn_time.hour
        txn_amount = round(random.lognormvariate(3, 1) * 10, 2) # Lognormal distribution for amounts
        
        txn_type = random.choice(TRANSACTION_TYPES)
        channel = random.choice(CHANNELS)
        merchant = random.choice(MERCHANT_CATEGORIES) if txn_type in ['Purchase', 'Bill Payment'] else 'N/A'
        location = random.choice(LOCATIONS)
        device = random.choice(DEVICE_TYPES)
        
        is_international = 1 if random.random() < 0.1 else 0 # 10% international
        
        # Fraud Logic (Rule-based injection for realistic patterns)
        is_fraud = 0
        fraud_prob = 0.005 # Base probability 0.5%
        
        # 1. High Amount Fraud
        if txn_amount > 1000:
            fraud_prob += 0.1
        
        # 2. Night Time Fraud (11 PM - 4 AM)
        if txn_hour >= 23 or txn_hour <= 4:
            fraud_prob += 0.15
            
        # 3. New Account Fraud
        if customer['Account_Age_Months'] < 3:
            fraud_prob += 0.1
            
        # 4. International Fraud
        if is_international:
            fraud_prob += 0.2
            
        # 5. History of Fraud
        if customer['Previous_Fraud_Count'] > 0:
            fraud_prob += 0.15
            
        # Determine Fraud
        if random.random() < fraud_prob:
            is_fraud = 1
            
        # Add Frequency (Simulated)
        freq_24h = random.randint(1, 5)
        if is_fraud:
             freq_24h += random.randint(3, 10) # Fraudsters operate fast
        
        data.append([
            txn_id,
            customer['Customer_ID'],
            txn_amount,
            txn_time.strftime('%Y-%m-%d %H:%M:%S'),
            txn_type,
            channel,
            merchant,
            location,
            device,
            customer['Customer_Age'],
            customer['Account_Age_Months'],
            is_international,
            customer['Previous_Fraud_Count'],
            freq_24h,
            is_fraud
        ])
        
    columns = [
        'Transaction_ID', 'Customer_ID', 'Transaction_Amount', 'Transaction_Time',
        'Transaction_Type', 'Transaction_Channel', 'Merchant_Category', 'Location',
        'Device_Type', 'Customer_Age', 'Account_Age_Months', 'Is_International',
        'Previous_Fraud_Count', 'Transaction_Frequency_Last_24H', 'Is_Fraud'
    ]
    
    df = pd.DataFrame(data, columns=columns)
    
    print(f"Data generated. Fraud Rate: {df['Is_Fraud'].mean():.2%}")
    
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"Saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_data(NUM_TRANSACTIONS)
