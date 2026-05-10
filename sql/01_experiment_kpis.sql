-- Experiment KPI Summary
-- Purpose: Create executive-level KPIs for the experimentation readout dashboard.

SELECT
    experiment_name,
    experiment_group,
    COUNT(DISTINCT user_id) AS users,
    SUM(impressions) AS impressions,
    SUM(clicks) AS clicks,
    SUM(converted) AS conversions,
    ROUND(SUM(clicks) * 1.0 / NULLIF(SUM(impressions), 0), 4) AS click_rate,
    ROUND(SUM(converted) * 1.0 / NULLIF(COUNT(DISTINCT user_id), 0), 4) AS conversion_rate,
    ROUND(AVG(d1_retention), 4) AS d1_retention_rate,
    ROUND(AVG(d7_retention), 4) AS d7_retention_rate,
    ROUND(SUM(revenue) * 1.0 / NULLIF(COUNT(DISTINCT user_id), 0), 2) AS revenue_per_user,
    ROUND(AVG(lift_percentage), 2) AS avg_lift,
    ROUND(AVG(confidence_level), 4) AS avg_confidence,
    ROUND(AVG(guardrail_metric), 4) AS avg_guardrail
FROM experimentation_data
GROUP BY experiment_name, experiment_group
ORDER BY experiment_name, conversion_rate DESC;
