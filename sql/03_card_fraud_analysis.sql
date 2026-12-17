-- FINPAY 
-- FRAUD ANALYSIS BY CARD NETWORK AND TYPE

SELECT
    COALESCE("card4", 'Unknown') AS card_network,
    COALESCE("card6", 'Unknown') AS card_type,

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

GROUP BY "card4", "card6"

ORDER BY fraud_rate_percentage DESC;
