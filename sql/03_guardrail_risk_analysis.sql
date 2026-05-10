-- Guardrail Risk Analysis
-- Purpose: Identify variants with potential guardrail risk above a 3% threshold.

SELECT
    experiment_name,
    experiment_group,
    ROUND(AVG(guardrail_metric), 4) AS avg_guardrail,
    ROUND(AVG(confidence_level), 4) AS avg_confidence,
    ROUND(AVG(lift_percentage), 2) AS avg_lift,
    CASE
        WHEN AVG(guardrail_metric) > 0.030 THEN 'High Risk - Review Before Ship'
        WHEN AVG(confidence_level) >= 0.950 AND AVG(lift_percentage) > 0 THEN 'Eligible To Ship'
        ELSE 'Continue Testing'
    END AS decision_recommendation
FROM experimentation_data
GROUP BY experiment_name, experiment_group
ORDER BY avg_guardrail DESC;
