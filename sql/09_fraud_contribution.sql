-- FINPAY
-- FRAUD CONTRIBUTION BY CARD NETWORK

WITH network_fraud AS (
    SELECT
        COALESCE("card4", 'Unknown') AS card_network,
        COUNT(*) AS total_transactions,

        COUNT(*) FILTER (
            WHERE "isFraud" = 1
        ) AS fraud_transactions

    FROM transactions
    GROUP BY "card4"
)

SELECT
    card_network,
    total_transactions,
    fraud_transactions,

    ROUND(
        100.0 * fraud_transactions /
        NULLIF(SUM(fraud_transactions) OVER (), 0),
        2
    ) AS share_of_total_fraud_percentage,

    ROUND(
        100.0 * fraud_transactions /
        NULLIF(total_transactions, 0),
        2
    ) AS fraud_rate_percentage

FROM network_fraud

ORDER BY fraud_transactions DESC;
