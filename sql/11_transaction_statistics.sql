-- FINPAY
-- STATISTICAL COMPARISON OF TRANSACTIONS

SELECT
    CASE
        WHEN "isFraud" = 1 THEN 'Fraudulent'
        ELSE 'Legitimate'
    END AS transaction_type,

    COUNT(*) AS total_transactions,

    ROUND(AVG("TransactionAmt")::numeric, 2)
        AS average_amount,

    ROUND(
        PERCENTILE_CONT(0.5)
        WITHIN GROUP (ORDER BY "TransactionAmt")::numeric, 2
    ) AS median_amount,

    ROUND(STDDEV("TransactionAmt")::numeric, 2)
        AS standard_deviation,

    ROUND(MIN("TransactionAmt")::numeric, 2)
        AS minimum_amount,

    ROUND(MAX("TransactionAmt")::numeric, 2)
        AS maximum_amount

FROM transactions

GROUP BY "isFraud"

ORDER BY "isFraud";
