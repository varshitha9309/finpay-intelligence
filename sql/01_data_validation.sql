-- FINPAY
-- SQL ANALYTICS: DATA VALIDATION

-- 1. Total transactions
SELECT COUNT(*) AS total_transactions
FROM transactions;

-- 2. Fraud and legitimate transactions
SELECT
    "isFraud",
    COUNT(*) AS transaction_count
FROM transactions
GROUP BY "isFraud"
ORDER BY "isFraud";

-- 3. Fraud percentage
SELECT
    ROUND(
        100.0 * SUM(
            CASE WHEN "isFraud" = 1 THEN 1 ELSE 0 END
        ) / COUNT(*),
        2
    ) AS fraud_percentage
FROM transactions;

-- 4. Check duplicate transaction IDs
SELECT
    COUNT(*) - COUNT(DISTINCT "TransactionID")
    AS duplicate_transactions
FROM transactions;

-- 5. Average transaction amount by fraud status
SELECT
    "isFraud",
    ROUND(AVG("TransactionAmt")::numeric, 2) AS average_amount
FROM transactions
GROUP BY "isFraud"
ORDER BY "isFraud";

-- 6. Minimum and maximum transaction amounts
SELECT
    MIN("TransactionAmt") AS minimum_amount,
    MAX("TransactionAmt") AS maximum_amount
FROM transactions;
