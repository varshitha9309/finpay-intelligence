-- FINPAY: RISK FACTOR EVALUATION
-- Compare fraud rates and transaction volumes across candidate factors.

SELECT
    'Product Category' AS risk_factor,
    COALESCE("ProductCD", 'Unknown') AS category,
    COUNT(*) AS total_transactions,
    COUNT(*) FILTER (WHERE "isFraud" = 1) AS fraud_transactions,
    ROUND(
        100.0 * COUNT(*) FILTER (WHERE "isFraud" = 1) / COUNT(*),
        2
    ) AS fraud_rate_percentage
FROM public.transactions
GROUP BY "ProductCD"

UNION ALL

SELECT
    'Card Network',
    COALESCE("card4", 'Unknown'),
    COUNT(*),
    COUNT(*) FILTER (WHERE "isFraud" = 1),
    ROUND(100.0 * COUNT(*) FILTER (WHERE "isFraud" = 1) / COUNT(*), 2)
FROM public.transactions
GROUP BY "card4"

UNION ALL

SELECT
    'Card Type',
    COALESCE("card6", 'Unknown'),
    COUNT(*),
    COUNT(*) FILTER (WHERE "isFraud" = 1),
    ROUND(100.0 * COUNT(*) FILTER (WHERE "isFraud" = 1) / COUNT(*), 2)
FROM public.transactions
GROUP BY "card6"

UNION ALL

SELECT
    'Email Domain',
    COALESCE("P_emaildomain", 'Unknown'),
    COUNT(*),
    COUNT(*) FILTER (WHERE "isFraud" = 1),
    ROUND(100.0 * COUNT(*) FILTER (WHERE "isFraud" = 1) / COUNT(*), 2)
FROM public.transactions
GROUP BY "P_emaildomain"

UNION ALL

SELECT
    'Device Type',
    COALESCE("DeviceType", 'Unknown'),
    COUNT(*),
    COUNT(*) FILTER (WHERE "isFraud" = 1),
    ROUND(100.0 * COUNT(*) FILTER (WHERE "isFraud" = 1) / COUNT(*), 2)
FROM public.transactions
GROUP BY "DeviceType"

UNION ALL

SELECT
    'Identity Availability',
    CASE WHEN "Has_Identity_Record" = 1 THEN 'Available'
         ELSE 'Unavailable'
    END,
    COUNT(*),
    COUNT(*) FILTER (WHERE "isFraud" = 1),
    ROUND(100.0 * COUNT(*) FILTER (WHERE "isFraud" = 1) / COUNT(*), 2)
FROM public.transactions
GROUP BY "Has_Identity_Record"

ORDER BY risk_factor, fraud_rate_percentage DESC;
