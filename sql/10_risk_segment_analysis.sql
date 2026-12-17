-- FINPAY 
-- COMBINED FRAUD RISK SEGMENT ANALYSIS

WITH risk_segments AS (
    SELECT
        COALESCE("ProductCD", 'Unknown') AS product_category,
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
        ) AS fraud_rate

    FROM transactions

    GROUP BY
        "ProductCD",
        "card4",
        "card6"

    HAVING COUNT(*) >= 500
)

SELECT
    product_category,
    card_network,
    card_type,
    total_transactions,
    fraud_transactions,
    fraud_rate,

    RANK() OVER (
        ORDER BY fraud_rate DESC
    ) AS fraud_rate_rank,

    RANK() OVER (
        ORDER BY fraud_transactions DESC
    ) AS fraud_volume_rank

FROM risk_segments

ORDER BY fraud_rate_rank;
