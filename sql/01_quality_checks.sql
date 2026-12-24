SELECT
    ticker,
    COUNT(*) AS row_count,
    MIN(date) AS min_date,
    MAX(date) AS max_date,
    COUNT(DISTINCT date) AS unique_dates
FROM prices
GROUP BY ticker
ORDER BY ticker;
