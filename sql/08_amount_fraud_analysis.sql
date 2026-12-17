-- FINPAY
-- FRAUD ANALYSIS BY TRANSACTION AMOUNT

SELECT
    CASE
        WHEN "TransactionAmt" < 50 THEN '01. Below 50'
        WHEN "TransactionAmt" < 100 THEN '02. 50 - 100'
        WHEN "TransactionAmt" < 500 THEN '03. 100 - 500'
        WHEN "TransactionAmt" < 1000 THEN '04. 500 - 1000'
        ELSE '05. 1000 and above'
    END AS amount_range,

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

    ROUND(
        SUM("TransactionAmt") FILTER (
            WHERE "isFraud" = 1
        )::numeric,
        2
    ) AS fraudulent_transaction_value

FROM transactions

GROUP BY amount_range

ORDER BY amount_range;
