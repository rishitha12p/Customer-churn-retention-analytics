-- Example PostgreSQL analytical patterns
-- 1) Monthly aggregation
SELECT date_trunc('month', event_date) AS month, COUNT(*) AS records
FROM your_fact_table
GROUP BY 1
ORDER BY 1;

-- 2) Window function: month-over-month change
WITH monthly AS (
  SELECT date_trunc('month', event_date) AS month, SUM(amount) AS total_amount
  FROM your_fact_table
  GROUP BY 1
)
SELECT month, total_amount,
       LAG(total_amount) OVER (ORDER BY month) AS previous_month
FROM monthly
ORDER BY month;
