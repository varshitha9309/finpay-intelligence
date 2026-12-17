-- FINPAY
-- IDENTITY RECORD AVAILABILITY AND FRAUD

SELECT
    "isFraud",

    CASE
        WHEN "Has_Identity_Record" = 1
        THEN 'Identity Available'
        ELSE 'Identity Not Available'
    END AS identity_status,

    COUNT(*) AS total_transactions,

    ROUND(
        100.0 * COUNT(*) / SUM(COUNT(*)) OVER (
            PARTITION BY "isFraud"
        ),
        2
    ) AS percentage_within_fraud_group

FROM transactions

GROUP BY
    "isFraud",
    "Has_Identity_Record"

ORDER BY
    "isFraud",
    "Has_Identity_Record" DESC;
