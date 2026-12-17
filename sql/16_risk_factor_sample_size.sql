WITH risk_factors AS (
    SELECT 'ProductCD' AS factor,
           COALESCE("ProductCD", 'Unknown') AS category,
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
    factor,
    category,
    total_transactions,
    fraud_transactions,
    ROUND(
        100.0 * fraud_transactions / NULLIF(total_transactions, 0), 2
    ) AS fraud_rate_percent,
    CASE
        WHEN total_transactions < 100 THEN 'Insufficient'
        WHEN total_transactions < 500 THEN 'Low'
        WHEN total_transactions < 1000 THEN 'Moderate'
        ELSE 'Strong'
    END AS sample_reliability
FROM risk_factors
ORDER BY factor, total_transactions DESC;
