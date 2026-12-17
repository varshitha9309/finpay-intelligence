
SELECT
    'Total Transactions' AS metric,
    COUNT(*)::numeric AS result
FROM transactions

UNION ALL

SELECT
    'Fraud Transactions',
    COUNT(*)::numeric
FROM transactions
WHERE "isFraud" = 1

UNION ALL

SELECT
    'Legitimate Transactions',
    COUNT(*)::numeric
FROM transactions
WHERE "isFraud" = 0

UNION ALL

SELECT
    'Fraud Percentage',
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE "isFraud" = 1)
        / COUNT(*), 2
    )
FROM transactions

UNION ALL

SELECT
    'Duplicate Transaction IDs',
    (COUNT(*) - COUNT(DISTINCT "TransactionID"))::numeric
FROM transactions

UNION ALL

SELECT
    'Average Transaction Amount',
    ROUND(AVG("TransactionAmt")::numeric, 2)
FROM transactions

UNION ALL

SELECT
    'Minimum Transaction Amount',
    MIN("TransactionAmt")::numeric
FROM transactions

UNION ALL

SELECT
    'Maximum Transaction Amount',
    MAX("TransactionAmt")::numeric
FROM transactions;
