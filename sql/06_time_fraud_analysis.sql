-- FINPAY
-- FRAUD ANALYSIS OVER TRANSACTION TIMELINE

WITH transaction_periods AS (
    SELECT
        "TransactionID",
        "isFraud",
        "TransactionAmt",
        "TransactionDT",

        NTILE(10) OVER (
            ORDER BY "TransactionDT"
        ) AS time_period

    FROM transactions
)

SELECT
    time_period,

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
    ) AS average_transaction_amount,

    MIN("TransactionDT") AS period_start,
    MAX("TransactionDT") AS period_end

FROM transaction_periods

GROUP BY time_period

ORDER BY time_period;
