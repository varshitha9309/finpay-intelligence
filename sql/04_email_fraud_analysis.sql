-- FINPAY
-- FRAUD ANALYSIS BY PURCHASER EMAIL DOMAIN

SELECT
    COALESCE("P_emaildomain", 'Unknown') AS email_domain,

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

GROUP BY "P_emaildomain"

HAVING COUNT(*) >= 100

ORDER BY fraud_rate_percentage DESC;
