-- Decision Signal Analysis
-- Purpose: Count Ship / Promising / Needs Review signals by experiment and group.

SELECT
    experiment_name,
    experiment_group,
    decision_signal,
    COUNT(*) AS users,
    ROUND(COUNT(*) * 1.0 / SUM(COUNT(*)) OVER (PARTITION BY experiment_name), 4) AS share_of_experiment
FROM experimentation_data
GROUP BY experiment_name, experiment_group, decision_signal
ORDER BY experiment_name, users DESC;
