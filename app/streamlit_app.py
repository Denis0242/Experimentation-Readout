import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Experimentation Readout Dashboard", layout="wide")

@st.cache_data
def load_data():
    return pd.read_csv("data/experimentation_data.csv", parse_dates=["event_date"])

df = load_data()

st.title("Experimentation Readout Dashboard")
st.caption("Product analytics decision-support system for experiment performance, confidence, guardrail risk, retention, and revenue.")

with st.sidebar:
    st.header("Filters")
    experiment = st.multiselect("Experiment Name", sorted(df["experiment_name"].unique()), default=sorted(df["experiment_name"].unique()))
    group = st.multiselect("Experiment Group", sorted(df["experiment_group"].unique()), default=sorted(df["experiment_group"].unique()))
    segment = st.multiselect("Segment", sorted(df["segment"].unique()), default=sorted(df["segment"].unique()))
    country = st.multiselect("Country", sorted(df["country"].unique()), default=sorted(df["country"].unique()))
    confidence_threshold = st.slider("Ship Confidence Threshold", 0.80, 0.99, 0.95, 0.01)
    guardrail_threshold = st.slider("Guardrail Risk Threshold", 0.00, 0.08, 0.03, 0.005)

filtered = df[
    df["experiment_name"].isin(experiment)
    & df["experiment_group"].isin(group)
    & df["segment"].isin(segment)
    & df["country"].isin(country)
]

click_rate = filtered["clicks"].sum() / max(filtered["impressions"].sum(), 1)
cols = st.columns(6)
cols[0].metric("Conversion Rate", f"{filtered['converted'].mean():.2%}")
cols[1].metric("Click Rate", f"{click_rate:.2%}")
cols[2].metric("D1 Retention", f"{filtered['d1_retention'].mean():.2%}")
cols[3].metric("Avg Guardrail", f"{filtered['guardrail_metric'].mean():.2%}")
cols[4].metric("Avg Confidence", f"{filtered['confidence_level'].mean():.2%}")
cols[5].metric("Revenue / User", f"${filtered['revenue'].mean():.2f}")

summary = filtered.groupby(["experiment_name", "experiment_group"], as_index=False).agg(
    users=("user_id", "count"),
    conversion_rate=("converted", "mean"),
    revenue_per_user=("revenue", "mean"),
    d1_retention=("d1_retention", "mean"),
    d7_retention=("d7_retention", "mean"),
    avg_lift=("lift_percentage", "mean"),
    avg_confidence=("confidence_level", "mean"),
    avg_guardrail=("guardrail_metric", "mean"),
)
summary["decision"] = summary.apply(
    lambda r: "Ship" if r["avg_confidence"] >= confidence_threshold and r["avg_guardrail"] <= guardrail_threshold and r["avg_lift"] > 0
    else "Review" if r["avg_lift"] > 0 else "Do Not Ship", axis=1
)

left, right = st.columns(2)
with left:
    st.subheader("Conversion by Experiment Group")
    fig = px.bar(summary, x="conversion_rate", y="experiment_name", color="experiment_group", orientation="h", barmode="group")
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Lift vs Confidence")
    fig = px.scatter(summary, x="avg_lift", y="avg_confidence", size="users", color="decision", hover_data=["experiment_name", "experiment_group", "avg_guardrail"])
    fig.add_hline(y=confidence_threshold)
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    st.subheader("Guardrail Risk")
    fig = px.bar(summary.sort_values("avg_guardrail", ascending=False), x="avg_guardrail", y="experiment_name", color="experiment_group", orientation="h")
    fig.add_vline(x=guardrail_threshold)
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Revenue Per User")
    fig = px.bar(summary.sort_values("revenue_per_user", ascending=False), x="revenue_per_user", y="experiment_name", color="experiment_group", orientation="h")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Decision Readout Table")
st.dataframe(summary.sort_values(["decision", "avg_confidence", "avg_lift"], ascending=[True, False, False]), use_container_width=True)

st.subheader("Insight → Action → Recommendation → Decision")
st.markdown("""
**Insight:** Winning variants show stronger lift, higher confidence, and better revenue performance, but not every positive lift is ready to ship.

**Action:** Prioritize variants with positive lift, confidence at or above the threshold, and guardrail risk below the threshold.

**Recommendation:** Ship validated experiments, continue testing promising variants, and review experiments with elevated guardrail risk.

**Decision:** Use this readout to scale variants that improve conversion and revenue without creating unacceptable product or retention risk.
""")
