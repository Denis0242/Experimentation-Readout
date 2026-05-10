# Experimentation Readout Dashboard

![Dashboard Preview](screenshots/experimentation_dashboard.png)

## Executive Summary

This repository is a complete **experimentation readout analytics project** designed for a **Data Analyst with Product Data Analytics skills**. It turns experiment-level data into a decision-support system that helps product and business teams decide which variants to ship, continue testing, or review before scaling.

The dashboard evaluates conversion, click rate, D1/D7 retention, confidence, lift, revenue per user, and guardrail risk across product experiments such as pricing, onboarding, checkout optimization, recommendation engine, and email personalization.

## Business Problem

Product teams need more than a dashboard showing experiment results. They need a structured readout that answers:

> Which experiment variant improved product performance enough to ship without increasing guardrail risk?

This project solves that by combining KPI monitoring, experiment performance analysis, decision signals, and executive recommendations.

## KPI Goals

| KPI | Goal |
|---|---|
| Conversion Rate | Identify variants that increase user action completion |
| Click Rate | Measure engagement with experiment exposure |
| D1 Retention | Validate short-term user quality |
| D7 Retention | Validate stronger retention impact |
| Revenue Per User | Measure monetization impact |
| Lift | Compare variant improvement against baseline/control |
| Confidence | Determine decision readiness |
| Guardrail Risk | Prevent shipping variants with negative side effects |

## Dataset

- Source file: `data/experimentation_data.csv`
- Rows: 1,100
- Columns: 22
- Date range: 2025-01-01 to 2026-01-01
- Experiments: Checkout Optimization, Email Personalization, Onboarding Flow, Pricing Test, Recommendation Engine
- Groups: Control, Variant_A, Variant_B

## EDA Highlights

- Overall conversion rate: **30.09%**
- Overall click rate: **48.33%**
- Average D1 retention: **72.00%**
- Average D7 retention: **46.27%**
- Average confidence: **93.64%**
- Average guardrail risk: **2.99%**
- Revenue per user: **$26.66**
- Average lift: **6.58**

## SQL / Data Preparation

SQL files are included in the `sql/` folder:

```text
sql/
├── 01_experiment_kpis.sql
├── 02_decision_signal_analysis.sql
├── 03_guardrail_risk_analysis.sql
└── 04_segment_channel_readout.sql
```

These scripts calculate experiment KPIs, decision signals, guardrail risk, and segment/channel performance.

## Analysis

The analysis focuses on four decision areas:

1. Which variants improved conversion and revenue?
2. Which variants achieved strong enough confidence to ship?
3. Which variants created guardrail risk?
4. Which experiments should be shipped, continued, or reviewed?

## Dashboard Preview

The dashboard screenshot is stored in:

```text
screenshots/experimentation_dashboard.png
```

## Key Insights

- Winning variants show stronger lift, higher confidence, and better revenue performance.
- Positive lift alone is not enough; guardrail risk must be reviewed before shipping.
- Variants with confidence near or above 95% are stronger candidates for product rollout.
- Retention should be used as a quality check so conversion gains do not hide lower user quality.

## Recommendations

- Ship variants with positive lift, confidence above the threshold, and acceptable guardrail risk.
- Continue testing promising variants that show lift but have insufficient confidence.
- Review experiments with elevated guardrail risk before scaling.
- Use segment and channel views to identify where each variant performs best.

## Decision

**Recommended decision framework:**

```text
Ship        = Positive lift + confidence >= 95% + guardrail risk <= 3%
Promising   = Positive lift + confidence below 95%
Review      = Guardrail risk above threshold or mixed retention/revenue signals
Do Not Ship = Negative lift or weak product impact
```

## Business Impact

This project demonstrates how experimentation analytics can help product teams:

- Reduce risky product launches.
- Improve conversion and revenue decisions.
- Connect experiment results to business outcomes.
- Create a repeatable executive readout process.
- Move from reporting to decision support.

## Streamlit App

Run the app locally:

```bash
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

## Repo Architecture

```text
experimentation-readout-dashboard-repo/
├── data/
│   └── experimentation_data.csv
├── sql/
│   ├── 01_experiment_kpis.sql
│   ├── 02_decision_signal_analysis.sql
│   ├── 03_guardrail_risk_analysis.sql
│   └── 04_segment_channel_readout.sql
├── notebooks/
│   ├── eda.ipynb
│   └── kpi_analysis.ipynb
├── dashboard/
│   └── README.md
├── screenshots/
│   └── experimentation_dashboard.png
├── app/
│   ├── streamlit_app.py
│   └── utils.py
├── docs/
│   ├── business_case.md
│   ├── dashboard_guide.md
│   ├── kpi_definitions.md
│   └── automation_awareness.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Automation Awareness

This repo includes an automation-awareness document showing how the workflow can later be scheduled with Python scripts, SQL jobs, or Prefect.

## Future Improvements

- Add statistical test output by experiment.
- Add power analysis and minimum detectable effect.
- Add CUPED-adjusted experiment metrics.
- Add Bayesian probability of winning.
- Add automated dashboard refresh workflow.
