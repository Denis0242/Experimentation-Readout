# Visa Experimentation Readout Dashboard

![Dashboard Preview](screenshots/dashboard_preview.png)

## Executive Summary
This project analyzes **A/B experimentation performance** across digital product initiatives to help product, growth, and executive teams make stronger **ship / monitor / review** decisions.

The dashboard evaluates **conversion, click-through behavior, D1/D7 retention, confidence, lift, revenue per user, and guardrail risk** to identify the strongest experiment variants and reduce the risk of shipping weak or harmful product changes.

**Decision Supported:** Which variant should be scaled, monitored, or reviewed before rollout.

**Business Outcome:** Improve product decision quality, increase conversion and retention, protect guardrail metrics, and accelerate experimentation cycles.

**Tech Stack:** Tableau • SQL • Python • Streamlit • Product Analytics

---

## Business Problem
Product teams run multiple experiments, but leadership needs a simple decision readout that answers:

> Which experiment variant should ship, and which one needs more evidence before rollout?

This repo turns raw experimentation data into an executive-ready decision system using KPI monitoring, segmentation, lift analysis, and guardrail review.

---

## KPI Goals

| KPI | Business Purpose |
|---|---|
| Conversion Rate | Measures successful user action completion |
| Click Rate | Measures engagement quality |
| D1 Retention | Measures early stickiness |
| D7 Retention | Measures sustained user value |
| Revenue Per User | Measures monetization strength |
| Lift % | Measures performance improvement |
| Confidence Level | Measures reliability of experiment result |
| Guardrail Metric | Detects negative side effects |
| Decision Signal | Converts metrics into product action |

---

## Dataset Overview

| Item | Value |
|---|---:|
| Rows | 1,100 |
| Columns | 28 |
| Date Range | 2025-01-01 to 2026-01-01 |
| Experiments | 5 |
| Groups | 3 |
| Countries | 5 |
| Segments | 3 |

---

## Metrics Engineering

| Metric | Formula |
|---|---|
| Conversion Rate | Converted Users / Total Users |
| Click Rate | Clicks / Impressions |
| D1 Retention | D1 Retained Users / Total Users |
| D7 Retention | D7 Retained Users / Total Users |
| Revenue Per User | Total Revenue / Users |
| Lift % | Variant Performance − Control Performance |
| Guardrail Risk Flag | Guardrail Metric > Risk Threshold |

---

## Representative SQL Queries

### 1. Experiment KPI Summary
```sql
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
```

### 2. Decision Signal Count
```sql
SELECT
    decision_signal,
    COUNT(*) AS total_records
FROM experimentation
GROUP BY 1
ORDER BY total_records DESC;
```

### 3. Revenue Trend Over Time
```sql
SELECT
    event_date,
    AVG(revenue) AS revenue_per_user,
    AVG(conversion_rate) AS conversion_rate
FROM experimentation
GROUP BY 1
ORDER BY 1;
```

### 4. Segment Retention Performance
```sql
SELECT
    segment,
    AVG(d1_retention) AS d1_retention_rate,
    AVG(d7_retention) AS d7_retention_rate,
    AVG(revenue) AS revenue_per_user
FROM experimentation
GROUP BY 1
ORDER BY d7_retention_rate DESC;
```

---

## Dashboard Preview

### Main Executive Dashboard
![Main Dashboard](screenshots/dashboard_preview.png)

### KPI Overview
![KPI Overview](screenshots/kpi_overview.png)

### Lift vs Confidence
![Lift Confidence](screenshots/lift_confidence_scatter.png)

### Decision Signal Count
![Decision Signal Count](screenshots/decision_signal_count.png)

### Conversion by Experiment Group
![Conversion](screenshots/conversion_by_experiment_group.png)

### Guardrail, Retention, and Revenue View
![Guardrail Retention Revenue](screenshots/guardrail_retention_revenue_view.png)

---

## Product Insights

### Insight
Winning variants show stronger lift and confidence, but guardrail review is still required before global rollout.

### Action
Prioritize variants with positive lift, confidence above 95%, and guardrail risk below the acceptable threshold.

### Recommendation
Ship high-confidence winning variants, continue testing promising variants, and review experiments with elevated guardrail risk.

### Decision
**Ship strong variants, monitor promising experiments, and review risky variants before rollout.**

---

## Measurable Business Impact
This experimentation readout can help teams:

- Improve conversion by focusing rollout on variants with positive lift.
- Improve retention by evaluating both D1 and D7 retention before shipping.
- Reduce product risk by checking guardrail metrics before rollout.
- Improve monetization by comparing revenue per user across variants.
- Accelerate decision-making by turning experiment data into a clear ship / monitor / review framework.

---

## Streamlit App
Run locally:

```bash
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

The Streamlit app recreates the dashboard story with KPI cards, filters, charts, and an executive decision summary.

---

## Repo Architecture

```text
Experimentation-Readout-FAANG-Style-Repo/
├── app/
│   └── streamlit_app.py
├── data/
│   ├── raw/
│   │   └── experimentation.csv
│   └── processed/
│       └── experimentation_clean.csv
├── dashboard/
│   └── experimentation_tableau_dashboard.png
├── docs/
│   ├── REPO_FINAL_MAGNET.md
│   └── metrics_summary.json
├── notebooks/
│   └── eda_cleaning_feature_engineering.ipynb
├── screenshots/
├── sql/
│   ├── representative_queries.sql
│   └── kpi_views.sql
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Future Improvements
- Add statistical significance tests.
- Add cohort retention heatmaps.
- Add automated experiment monitoring.
- Connect to Snowflake or Redshift.
- Add Prefect pipeline for scheduled refresh.
