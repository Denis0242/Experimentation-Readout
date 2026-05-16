from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(
    page_title="Experimentation Readout Dashboard",
    layout="wide"
)

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "processed" / "experimentation_clean.csv"

df = pd.read_csv(DATA_PATH)
df["event_date"] = pd.to_datetime(df["event_date"])

def whole_pct_from_rate(x):
    if pd.isna(x):
        return "0%"
    return f"{x * 100:.0f}%"

def money(x):
    if pd.isna(x):
        return "$0"
    return f"${x:,.0f}"

def clean_fig(fig, height=420, showlegend=False):
    fig.update_layout(
        height=height,
        margin=dict(l=10, r=10, t=35, b=20),
        legend_title_text="",
        showlegend=showlegend,
        font=dict(size=13),
        plot_bgcolor="white",
        paper_bgcolor="white"
    )
    fig.update_xaxes(showgrid=True, gridcolor="#eeeeee", zeroline=False)
    fig.update_yaxes(showgrid=False)
    return fig

with st.sidebar:
    st.header("🔎 Filters")

    experiments = st.multiselect(
        "Experiment Name",
        sorted(df["experiment_name"].unique()),
        default=sorted(df["experiment_name"].unique())
    )

    groups = st.multiselect(
        "Experiment Group",
        sorted(df["experiment_group"].unique()),
        default=sorted(df["experiment_group"].unique())
    )

    segments = st.multiselect(
        "Segment",
        sorted(df["segment"].unique()),
        default=sorted(df["segment"].unique())
    )

    countries = st.multiselect(
        "Country",
        sorted(df["country"].unique()),
        default=sorted(df["country"].unique())
    )

filtered = df[
    df["experiment_name"].isin(experiments)
    & df["experiment_group"].isin(groups)
    & df["segment"].isin(segments)
    & df["country"].isin(countries)
].copy()

if filtered.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

st.title("📊 Visa Experimentation Readout Dashboard")
st.caption(
    "Product Analytics | Experimentation | Conversion | Retention | Confidence | Guardrails | Ship / No-Ship Decisions"
)

k1, k2, k3, k4, k5, k6 = st.columns(6)

k1.metric("Conversion Rate", whole_pct_from_rate(filtered["conversion_rate"].mean()))
k2.metric("Click Rate", whole_pct_from_rate(filtered["ctr"].mean()))
k3.metric("D1 Retention", whole_pct_from_rate(filtered["d1_retention"].mean()))
k4.metric("Avg Confidence", whole_pct_from_rate(filtered["confidence_level"].mean()))
k5.metric("Revenue / User", money(filtered["revenue"].mean()))
k6.metric("Avg Lift", f"{filtered['lift_percentage'].mean():.1f}%")

st.divider()

st.subheader("Experiment Performance Summary")

summary = (
    filtered.groupby(["experiment_name", "experiment_group"], as_index=False)
    .agg(
        conversion_rate=("conversion_rate", "mean"),
        ctr=("ctr", "mean"),
        d1_retention=("d1_retention", "mean"),
        d7_retention=("d7_retention", "mean"),
        confidence_level=("confidence_level", "mean"),
        lift_percentage=("lift_percentage", "mean"),
        revenue=("revenue", "mean"),
        guardrail_metric=("guardrail_metric", "mean")
    )
)

summary_display = summary.copy()

for col in [
    "conversion_rate",
    "ctr",
    "d1_retention",
    "d7_retention",
    "confidence_level"
]:
    summary_display[col] = (
        summary_display[col] * 100
    ).round(0).astype(int).astype(str) + "%"

summary_display["lift_percentage"] = (
    summary_display["lift_percentage"].round(1).astype(str) + "%"
)

summary_display["revenue"] = (
    "$" + summary_display["revenue"].round(0).astype(int).astype(str)
)

summary_display["guardrail_metric"] = summary_display["guardrail_metric"].round(2)

st.dataframe(summary_display, use_container_width=True, hide_index=True)

st.divider()

left, right = st.columns([1.4, 1])

with left:
    st.subheader("Lift vs Confidence")

    scatter = px.scatter(
        filtered,
        x="lift_percentage",
        y="confidence_level",
        color="decision_signal",
        symbol="experiment_group",
        hover_data={
            "experiment_name": True,
            "experiment_group": True,
            "segment": True,
            "country": True,
            "lift_percentage": ":.1f",
            "confidence_level": ":.0%",
            "revenue": ":.0f"
        }
    )

    scatter.update_traces(
        marker=dict(
            size=8,
            opacity=0.65,
            line=dict(width=0.5, color="white")
        )
    )

    scatter.add_hline(
        y=0.95,
        line_dash="dash",
        annotation_text="95% Confidence Target",
        annotation_position="top left"
    )

    scatter.add_vline(
        x=0,
        line_dash="dash",
        annotation_text="No Lift Baseline",
        annotation_position="bottom right"
    )

    scatter.update_yaxes(tickformat=".0%")
    scatter.update_xaxes(title="Lift Percentage")
    scatter.update_yaxes(title="Confidence Level")

    scatter = clean_fig(scatter, height=500, showlegend=True)

    st.plotly_chart(scatter, use_container_width=True)

with right:
    st.subheader("Decision Signal Distribution")

    decision = filtered["decision_signal"].value_counts().reset_index()
    decision.columns = ["decision_signal", "count"]

    donut = px.pie(
        decision,
        values="count",
        names="decision_signal",
        hole=0.60
    )

    donut.update_traces(
        textinfo="percent",
        textfont_size=14
    )

    donut = clean_fig(donut, height=500, showlegend=False)

    st.plotly_chart(donut, use_container_width=True)

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Conversion Rate by Experiment Group")

    conv = (
        filtered.groupby(["experiment_name", "experiment_group"], as_index=False)
        ["conversion_rate"].mean()
    )

    conv["conversion_rate_pct"] = conv["conversion_rate"] * 100

    fig = px.bar(
        conv,
        x="conversion_rate_pct",
        y="experiment_name",
        color="experiment_group",
        orientation="h",
        barmode="group",
        text=conv["conversion_rate_pct"].round(0).astype(int).astype(str) + "%"
    )

    fig.update_traces(textposition="outside")
    fig.update_xaxes(title="Conversion Rate", ticksuffix="%")
    fig.update_yaxes(title="")
    fig = clean_fig(fig, height=430, showlegend=False)

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("D1 vs D7 Retention")

    ret = (
        filtered.groupby("experiment_name", as_index=False)
        [["d1_retention", "d7_retention"]].mean()
    )

    ret_long = ret.melt(
        id_vars="experiment_name",
        value_vars=["d1_retention", "d7_retention"],
        var_name="Retention Metric",
        value_name="Rate"
    )

    ret_long["Rate_pct"] = ret_long["Rate"] * 100

    fig = px.bar(
        ret_long,
        x="Rate_pct",
        y="experiment_name",
        color="Retention Metric",
        orientation="h",
        barmode="group",
        text=ret_long["Rate_pct"].round(0).astype(int).astype(str) + "%"
    )

    fig.update_traces(textposition="outside")
    fig.update_xaxes(title="Retention Rate", ticksuffix="%")
    fig.update_yaxes(title="")
    fig = clean_fig(fig, height=430, showlegend=False)

    st.plotly_chart(fig, use_container_width=True)

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Guardrail Metric by Experiment Group")

    guard = (
        filtered.groupby(["experiment_name", "experiment_group"], as_index=False)
        ["guardrail_metric"].mean()
    )

    fig = px.bar(
        guard,
        x="guardrail_metric",
        y="experiment_name",
        color="experiment_group",
        orientation="h",
        barmode="group",
        text=guard["guardrail_metric"].round(2)
    )

    fig.update_traces(textposition="outside")
    fig.update_xaxes(title="Guardrail Metric")
    fig.update_yaxes(title="")
    fig = clean_fig(fig, height=430, showlegend=False)

    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Revenue per User by Experiment Group")

    rev = (
        filtered.groupby(["experiment_name", "experiment_group"], as_index=False)
        ["revenue"].mean()
    )

    fig = px.bar(
        rev,
        x="revenue",
        y="experiment_name",
        color="experiment_group",
        orientation="h",
        barmode="group",
        text="$" + rev["revenue"].round(0).astype(int).astype(str)
    )

    fig.update_traces(textposition="outside")
    fig.update_xaxes(title="Revenue per User")
    fig.update_yaxes(title="")
    fig = clean_fig(fig, height=430, showlegend=False)

    st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Experiment Trend Over Time")

trend = (
    filtered.groupby(["event_date", "experiment_group"], as_index=False)
    .agg(
        conversion_rate=("conversion_rate", "mean"),
        confidence_level=("confidence_level", "mean"),
        lift_percentage=("lift_percentage", "mean")
    )
)

trend["conversion_rate_pct"] = trend["conversion_rate"] * 100

fig = px.line(
    trend,
    x="event_date",
    y="conversion_rate_pct",
    color="experiment_group",
    markers=True
)

fig.update_yaxes(title="Conversion Rate", ticksuffix="%")
fig.update_xaxes(title="")
fig = clean_fig(fig, height=420, showlegend=False)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.subheader("Executive Decision Summary")

avg_lift = filtered["lift_percentage"].mean()
avg_conf = filtered["confidence_level"].mean()
avg_guardrail = filtered["guardrail_metric"].mean()

if avg_lift > 0 and avg_conf >= 0.95:
    decision_text = "Ship winning variants"
    decision_box = st.success
elif avg_lift > 0 and avg_conf >= 0.90:
    decision_text = "Continue testing with controlled rollout"
    decision_box = st.warning
else:
    decision_text = "Do not ship yet"
    decision_box = st.error

a, b, c, d = st.columns(4)

a.info(
    f"**Insight**\n\nAverage lift is **{avg_lift:.1f}%** with average confidence of **{avg_conf * 100:.0f}%**."
)

b.warning(
    "**Action**\n\nPrioritize experiment groups with positive lift, strong confidence, and stable guardrails."
)

c.success(
    "**Recommendation**\n\nScale high-performing variants, monitor retention, and review weak experiments before rollout."
)

decision_box(
    f"**Decision**\n\n{decision_text}. Guardrail average is **{avg_guardrail:.2f}**."
)

with st.expander("View Filtered Data"):
    st.dataframe(filtered, use_container_width=True, hide_index=True)