# Automation Awareness

This repository can be automated with a simple Python pipeline or scheduled SQL job.

## Suggested Automation Flow

1. Load new experimentation data.
2. Validate required columns and date coverage.
3. Run KPI aggregation SQL.
4. Refresh dashboard extract.
5. Recalculate decision signals.
6. Publish updated readout to stakeholders.

## Best Tool Fit

For this project, a Python script is the easiest first automation layer. Prefect can be added later when orchestration, retries, logging, and scheduled production runs are needed.
