-- 1. Experiment KPI Summary
SELECT
    experiment_name,
    experiment_group,
    AVG(conversion_rate) AS avg_conversion_rate,
    AVG(lift_percentage) AS avg_lift,
    AVG(confidence_level) AS avg_confidence,
    AVG(guardrail_metric) AS avg_guardrail
FROM experimentation
GROUP BY 1, 2
ORDER BY avg_lift DESC;

-- 2. Decision Signal Count
SELECT
    decision_signal,
    COUNT(*) AS total_records
FROM experimentation
GROUP BY 1
ORDER BY total_records DESC;

-- 3. Revenue Trend Over Time
SELECT
    event_date,
    AVG(revenue) AS revenue_per_user,
    AVG(conversion_rate) AS conversion_rate
FROM experimentation
GROUP BY 1
ORDER BY 1;

-- 4. Segment Retention Performance
SELECT
    segment,
    AVG(d1_retention) AS d1_retention_rate,
    AVG(d7_retention) AS d7_retention_rate,
    AVG(revenue) AS revenue_per_user
FROM experimentation
GROUP BY 1
ORDER BY d7_retention_rate DESC;
