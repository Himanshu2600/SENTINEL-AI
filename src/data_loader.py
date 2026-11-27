import pandas as pd
import sqlite3
import os

# Define paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'bank_transaction_fraud_dataset.csv')
DB_PATH = os.path.join(BASE_DIR, 'sql', 'fraud_detection.db')

def load_data():
    """Loads data from CSV and inserts into SQLite database."""
    print(f"Loading data from {DATA_PATH}...")
    
    if not os.path.exists(DATA_PATH):
        print(f"Error: File not found at {DATA_PATH}. Run src/generate_data.py first.")
        return

    df = pd.read_csv(DATA_PATH)
    
    # Rename columns to lower_case for SQL consistency
    df.columns = [c.lower() for c in df.columns]
    
    print(f"Data Loaded. Shape: {df.shape}")
    print("Columns:", df.columns.tolist())

    # Connect to SQLite
    conn = sqlite3.connect(DB_PATH)
    
    print(f"Saving to SQLite database at {DB_PATH}...")
    # Using 'replace' to overwrite existing table with new schema/data
    df.to_sql('transactions', conn, if_exists='replace', index=False)
    
    # Verify
    cursor = conn.cursor()
    cursor.execute("SELECT count(*) FROM transactions")
    count = cursor.fetchone()[0]
    print(f"Total records in DB: {count}")
    
    conn.close()
    print("Data successfully loaded into SQLite DB.")

if __name__ == "__main__":
    load_data()
