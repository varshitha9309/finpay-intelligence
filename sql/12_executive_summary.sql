-- FINPAY
-- EXECUTIVE FRAUD ANALYTICS SUMMARY

SELECT
    COUNT(*) AS total_transactions,

    COUNT(*) FILTER (
        WHERE "isFraud" = 1
    ) AS total_fraud_transactions,

    COUNT(*) FILTER (
        WHERE "isFraud" = 0
    ) AS legitimate_transactions,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE "isFraud" = 1
        ) / COUNT(*),
        2
    ) AS overall_fraud_rate,

    ROUND(
        SUM("TransactionAmt") FILTER (
            WHERE "isFraud" = 1
        )::numeric,
        2
    ) AS fraudulent_transaction_value,

    ROUND(
        AVG("TransactionAmt")::numeric,
        2
    ) AS overall_average_transaction_amount,

    COUNT(*) FILTER (
        WHERE "Has_Identity_Record" = 1
    ) AS transactions_with_identity,

    ROUND(
        100.0 * COUNT(*) FILTER (
            WHERE "Has_Identity_Record" = 1
        ) / COUNT(*),
        2
    ) AS identity_coverage_percentage

FROM transactions;
