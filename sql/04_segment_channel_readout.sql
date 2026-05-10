-- Segment and Channel Readout
-- Purpose: Understand where experiment performance is strongest by product segment and acquisition channel.

SELECT
    segment,
    acquisition_channel,
    experiment_group,
    COUNT(DISTINCT user_id) AS users,
    ROUND(AVG(converted), 4) AS conversion_rate,
    ROUND(AVG(d7_retention), 4) AS d7_retention_rate,
    ROUND(AVG(revenue), 2) AS revenue_per_user,
    ROUND(AVG(lift_percentage), 2) AS avg_lift
FROM experimentation_data
GROUP BY segment, acquisition_channel, experiment_group
ORDER BY conversion_rate DESC, revenue_per_user DESC;
