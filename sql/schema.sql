-- schema.sql
-- Table definition for Bank Transactions

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    transaction_amount REAL,
    transaction_time TIMESTAMP,
    transaction_type TEXT,
    transaction_channel TEXT,
    merchant_category TEXT,
    location TEXT,
    device_type TEXT,
    customer_age INTEGER,
    account_age_months INTEGER,
    is_international INTEGER,
    previous_fraud_count INTEGER,
    transaction_frequency_last_24h INTEGER,
    is_fraud INTEGER
);

-- Indexes for faster querying
CREATE INDEX IF NOT EXISTS idx_is_fraud ON transactions(is_fraud);
CREATE INDEX IF NOT EXISTS idx_transaction_type ON transactions(transaction_type);
CREATE INDEX IF NOT EXISTS idx_location ON transactions(location);
CREATE INDEX IF NOT EXISTS idx_channel ON transactions(transaction_channel);

