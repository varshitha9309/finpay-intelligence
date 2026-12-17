-- FINPAY 
-- FRAUD ANALYSIS BY PRODUCT CATEGORY

SELECT
    COALESCE("ProductCD", 'Unknown') AS product_category,

    COUNT(*) AS total_transactions,

    COUNT(*) FILTER (
        WHERE "isFraud" = 1
    ) AS fraud_transactions,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE "isFraud" = 1
        ) / COUNT(*),
        2
    ) AS fraud_rate_percentage,

    ROUND(
        AVG("TransactionAmt")::numeric,
        2
    ) AS average_transaction_amount

FROM transactions

GROUP BY "ProductCD"

ORDER BY fraud_rate_percentage DESC;
