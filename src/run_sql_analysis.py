import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, 'sql', 'fraud_detection.db')
SQL_PATH = os.path.join(BASE_DIR, 'sql', 'analysis.sql')

def run_sql():
    if not os.path.exists(DB_PATH):
        print("Database not found!")
        return
        
    conn = sqlite3.connect(DB_PATH)
    
    with open(SQL_PATH, 'r') as f:
        sql_script = f.read()
        
    # Split by semicolon to run multiple statements if needed, 
    # but pandas read_sql usually takes one query. 
    # The analysis.sql has multiple queries. We should parse them.
    
    queries = sql_script.split(';')
    
    print("-" * 50)
    print("Executing SQL Analysis Queries")
    print("-" * 50)
    
    for query in queries:
        query = query.strip()
        if not query:
            continue
            
        # Try to identify comments or descriptions (very basic)
        lines = query.split('\n')
        description = [line for line in lines if line.startswith('--')]
        if description:
            print("\n" + "\n".join(description))
            
        try:
            # Check if it's a SELECT query to fetch results
            if query.upper().startswith('SELECT'):
                df = pd.read_sql(query, conn)
                print(df)
            else:
                conn.execute(query)
                print("(Executed successfuly)")
        except Exception as e:
            print(f"Error executing query: {e}")
            
    conn.close()

if __name__ == "__main__":
    run_sql()
