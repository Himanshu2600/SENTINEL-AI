-- SQL Analysis for Fraud Detection & Risk Analytics

-- 1. Fraud vs Non-Fraud Count & Percentage
SELECT 
    is_fraud,
    COUNT(*) as transaction_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM transactions), 2) as percentage
FROM transactions
GROUP BY is_fraud;

-- 2. Total Fraud Loss
SELECT 
    SUM(transaction_amount) as total_fraud_loss
FROM transactions
WHERE is_fraud = 1;

-- 3. Fraud by Location (Top 5 High Risk Locations)
SELECT 
    location,
    COUNT(*) as total_txns,
    SUM(is_fraud) as fraud_cases,
    ROUND(SUM(is_fraud) * 100.0 / COUNT(*), 2) as fraud_rate
FROM transactions
GROUP BY location
ORDER BY fraud_rate DESC
LIMIT 5;

-- 4. Fraud by Merchant Category
SELECT 
    merchant_category,
    COUNT(*) as total_txns,
    SUM(is_fraud) as fraud_cases,
    ROUND(SUM(is_fraud) * 100.0 / COUNT(*), 2) as fraud_rate
FROM transactions
WHERE merchant_category != 'N/A'
GROUP BY merchant_category
ORDER BY fraud_rate DESC;

-- 5. Time-based Analysis (Fraud by Hour of Day)
-- SQLite extraction of hour from timestamp string 'YYYY-MM-DD HH:MM:SS'
SELECT 
    strftime('%H', transaction_time) as hour_of_day,
    COUNT(*) as total_txns,
    SUM(is_fraud) as fraud_cases
FROM transactions
GROUP BY hour_of_day
ORDER BY fraud_cases DESC;

-- 6. High Risk Transaction Detection (Rules based)
SELECT * 
FROM transactions
WHERE transaction_amount > 1000 
AND (transaction_time LIKE '% 23:%' OR transaction_time LIKE '% 00:%' OR transaction_time LIKE '% 01:%' OR transaction_time LIKE '% 02:%' OR transaction_time LIKE '% 03:%')
ORDER BY transaction_amount DESC;

-- 7. Risk Segmentation using CASE statements
SELECT 
    transaction_id,
    transaction_amount,
    is_international,
    previous_fraud_count,
    CASE 
        WHEN is_fraud = 1 THEN 'Confirmed Fraud'
        WHEN transaction_amount > 2000 AND is_international = 1 THEN 'High Risk'
        WHEN transaction_amount > 1000 OR previous_fraud_count > 0 THEN 'Medium Risk'
        ELSE 'Low Risk'
    END as risk_category
FROM transactions
ORDER BY transaction_amount DESC
LIMIT 20;
