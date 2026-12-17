SELECT
    COUNT(*) AS total_transactions,
    COUNT(*) FILTER (
        WHERE "isFraud" = 1
    ) AS fraud_transactions,
    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE "isFraud" = 1
        ) / COUNT(*),
        2
    ) AS overall_fraud_rate
FROM public.transactions;