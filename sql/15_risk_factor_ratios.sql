WITH baseline AS (
    SELECT
        COUNT(*) AS total_transactions,
        COUNT(*) FILTER (WHERE "isFraud" = 1) AS fraud_transactions,
        1.0 * COUNT(*) FILTER (WHERE "isFraud" = 1)
            / COUNT(*) AS baseline_fraud_rate
    FROM public.transactions
),
risk_factors AS (
    SELECT 'ProductCD' AS factor, COALESCE("ProductCD", 'Unknown') AS category,
           COUNT(*) AS total_transactions,
           COUNT(*) FILTER (WHERE "isFraud" = 1) AS fraud_transactions
    FROM public.transactions
    GROUP BY 2

    UNION ALL

    SELECT 'Card Network', COALESCE("card4", 'Unknown'),
           COUNT(*), COUNT(*) FILTER (WHERE "isFraud" = 1)
    FROM public.transactions
    GROUP BY 2

    UNION ALL

    SELECT 'Card Type', COALESCE("card6", 'Unknown'),
           COUNT(*), COUNT(*) FILTER (WHERE "isFraud" = 1)
    FROM public.transactions
    GROUP BY 2

    UNION ALL

    SELECT 'Email Domain', COALESCE("P_emaildomain", 'Unknown'),
           COUNT(*), COUNT(*) FILTER (WHERE "isFraud" = 1)
    FROM public.transactions
    GROUP BY 2

    UNION ALL

    SELECT 'Device Type', COALESCE("DeviceType", 'Unknown'),
           COUNT(*), COUNT(*) FILTER (WHERE "isFraud" = 1)
    FROM public.transactions
    GROUP BY 2

    UNION ALL

    SELECT 'Identity Record',
           CASE WHEN "Has_Identity_Record" = 1
                THEN 'Available' ELSE 'Unavailable' END,
           COUNT(*), COUNT(*) FILTER (WHERE "isFraud" = 1)
    FROM public.transactions
    GROUP BY 2
)
SELECT
    r.factor,
    r.category,
    r.total_transactions,
    r.fraud_transactions,
    ROUND(
        100.0 * r.fraud_transactions
        / NULLIF(r.total_transactions, 0), 2
    ) AS fraud_rate_percent,
    ROUND(
        (
            1.0 * r.fraud_transactions
            / NULLIF(r.total_transactions, 0)
        ) / b.baseline_fraud_rate, 2
    ) AS risk_ratio
FROM risk_factors r
CROSS JOIN baseline b
ORDER BY r.factor, risk_ratio DESC;
