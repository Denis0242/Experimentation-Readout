-- KPI view for BI/dashboard layer
CREATE VIEW experimentation_kpi_summary AS
SELECT
    experiment_name,
    experiment_group,
    country,
    segment,
    acquisition_channel,
    AVG(conversion_rate) AS conversion_rate,
    SUM(clicks) * 1.0 / NULLIF(SUM(impressions), 0) AS click_rate,
    AVG(d1_retention) AS d1_retention_rate,
    AVG(d7_retention) AS d7_retention_rate,
    AVG(revenue) AS revenue_per_user,
    AVG(lift_percentage) AS avg_lift,
    AVG(confidence_level) AS avg_confidence,
    AVG(guardrail_metric) AS avg_guardrail
FROM experimentation
GROUP BY 1,2,3,4,5;
