import streamlit as st
import pandas as pd
import altair as alt

from observability.demo import generate
from observability.analytics import audit, anomalies, summarize, explain
from observability.access import allowed, require
from observability.executive_ui import render_executive

st.set_page_config(
    page_title="AI Data Observability",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
[data-testid="stMetric"] {
    background-color: #1E293B;
    border: 1px solid #334155;
    border-radius: 12px;
    padding: 20px;
}
[data-testid="stMetricValue"] {
    color: #38BDF8;
    font-weight: 700;
}
[data-testid="stSidebar"] {
    border-right: 1px solid #334155;
}
</style>
""", unsafe_allow_html=True)

# SIDEBAR

st.sidebar.title("DATA OBSERVABILITY")
st.sidebar.caption("Intelligence Platform | v1.2")

st.sidebar.divider()

role = st.sidebar.selectbox(
    "Simulated access profile",
    ["Analyst", "Viewer"]
)

st.sidebar.caption("Demo permissions only. No authentication.")

pages = {
    "Advanced Executive Dashboard": "overview",
    "Executive Overview": "overview",
    "Financial Audit": "audit",
    "Anomaly Detection": "anomalies",
    "AI Insights": "assistant"
}

page = st.sidebar.radio(
    "WORKSPACE",
    [p for p, a in pages.items() if allowed(role, a)]
)

require(role, pages[page])

# DATA FILTERS

source = generate()

st.sidebar.divider()
st.sidebar.subheader("Filters")

pipelines = st.sidebar.multiselect(
    "Pipeline",
    sorted(source["pipeline"].unique()),
    default=sorted(source["pipeline"].unique())
)

period = st.sidebar.date_input(
    "Date range",
    value=(
        source["timestamp"].min().date(),
        source["timestamp"].max().date()
    ),
    min_value=source["timestamp"].min().date(),
    max_value=source["timestamp"].max().date()
)

st.sidebar.divider()
st.sidebar.caption("Independent Portfolio Project")
st.sidebar.caption("Synthetic data only")

if len(period) != 2:
    st.info("Select a complete date range.")
    st.stop()

start, end = period

frame = source[
    source["pipeline"].isin(pipelines)
    & (source["timestamp"].dt.date >= start)
    & (source["timestamp"].dt.date <= end)
].copy()

st.title("AI DATA OBSERVABILITY")
st.caption("Data Engineering | Data Quality | Machine Learning")

if frame.empty:
    st.warning("No observations match the selected filters.")
    st.stop()

financial = audit(frame)
summary = summarize(frame)

ml = anomalies(frame) if len(frame) >= 10 else None

# EXECUTIVE OVERVIEW

if page == "Advanced Executive Dashboard":
    render_executive(frame)

elif page == "Executive Overview":

    st.header("Executive Overview")

    a, b, c, d = st.columns(4)

    a.metric(
        "Total Observations",
        f"{summary['observations']:,}"
    )

    b.metric(
        "Financial Mismatches",
        summary["mismatches"]
    )

    c.metric(
        "ML Anomalies",
        int(ml["anomaly"].sum()) if ml is not None else "N/A"
    )

    d.metric(
        "Average Latency",
        f"{summary['mean_latency']:.2f} s"
    )

    st.divider()

    st.subheader("Pipeline Performance")

    chart = alt.Chart(frame).mark_line(
        point=True
    ).encode(
        x=alt.X("timestamp:T", title="Date"),
        y=alt.Y("latency:Q", title="Latency (seconds)"),
        color=alt.Color(
            "pipeline:N",
            scale=alt.Scale(
                domain=["Alpha", "Beta", "Gamma"],
                range=["#38BDF8", "#22C55E", "#F59E0B"]
            )
        ),
        tooltip=["timestamp:T", "pipeline:N", "latency:Q"]
    ).properties(height=340).interactive()

    st.altair_chart(chart, use_container_width=True)

    left, right = st.columns(2)

    with left:
        st.subheader("Pipeline Volume")
        volume = frame.groupby("pipeline")["records"].sum()
        st.bar_chart(volume, color="#38BDF8")

    with right:
        st.subheader("Financial Quality")
        quality = financial.groupby("pipeline")["mismatch"].sum()
        st.bar_chart(quality, color="#EF4444")

    st.subheader("Operational Dataset")
    st.dataframe(frame, hide_index=True, use_container_width=True)

# FINANCIAL AUDIT

elif page == "Financial Audit":

    st.header("Financial Audit")
    st.caption("Monetary discrepancies are not confirmed financial losses.")

    mismatches = financial[financial["mismatch"]].copy()

    a, b, c = st.columns(3)

    a.metric("Audited Observations", len(financial))
    b.metric("Mismatches", len(mismatches))
    c.metric(
        "Mismatch Rate",
        f"{len(mismatches) / len(financial):.1%}"
    )

    st.divider()

    st.subheader("Absolute Monetary Difference")

    totals = (
        financial.assign(
            absolute_difference=financial["difference_cents"].abs() / 100
        )
        .groupby("pipeline")["absolute_difference"].sum()
    )

    st.bar_chart(totals, color="#EF4444")

    st.subheader("Financial Discrepancies")

    display = mismatches.copy()

    for col in ["expected_cents", "reported_cents", "difference_cents"]:
        display[col.replace("_cents", "_amount")] = display[col] / 100

    display = display[
        ["timestamp", "pipeline", "expected_amount",
         "reported_amount", "difference_amount"]
    ]

    st.dataframe(
        display,
        hide_index=True,
        use_container_width=True,
        column_config={
            "expected_amount": st.column_config.NumberColumn(
                "Expected Amount", format="%.2f"
            ),
            "reported_amount": st.column_config.NumberColumn(
                "Reported Amount", format="%.2f"
            ),
            "difference_amount": st.column_config.NumberColumn(
                "Difference", format="%.2f"
            )
        }
    )

    st.download_button(
        "Download Audit Results",
        mismatches.to_csv(index=False),
        file_name="financial_audit.csv",
        mime="text/csv"
    )

# ANOMALY DETECTION

elif page == "Anomaly Detection":

    st.header("Machine Learning | Anomaly Detection")

    st.caption(
        "Isolation Forest identifies unusual observations for investigation."
    )

    if ml is None:
        st.warning("Select at least 10 observations for anomaly detection.")
        st.stop()

    flagged = ml[ml["anomaly"]].copy()

    a, b, c = st.columns(3)

    a.metric("Analyzed Observations", len(ml))
    b.metric("Flagged Anomalies", len(flagged))
    c.metric("Flagged Rate", f"{len(flagged) / len(ml):.1%}")

    st.divider()

    ml["status"] = ml["anomaly"].map({
        True: "Flagged",
        False: "Normal"
    })

    chart = alt.Chart(ml).mark_circle(
        size=100,
        opacity=0.85
    ).encode(
        x=alt.X("records:Q", title="Record Volume", scale=alt.Scale(zero=False)),
        y=alt.Y("latency:Q", title="Latency (seconds)"),
        color=alt.Color(
            "status:N",
            scale=alt.Scale(
                domain=["Normal", "Flagged"],
                range=["#38BDF8", "#EF4444"]
            )
        ),
        tooltip=["pipeline:N", "records:Q", "latency:Q", "status:N"]
    ).properties(height=400).interactive()

    st.altair_chart(chart, use_container_width=True)

    st.subheader("Flagged Observations")
    st.dataframe(flagged, hide_index=True, use_container_width=True)

# INSIGHT ASSISTANT

else:

    st.header("AI Insights")
    st.caption("Rule-based assistant | No generative AI integration")

    st.subheader("Executive Analysis")
    st.info(explain(frame))

    st.subheader("Recommended Investigation")

    if summary["mismatches"] > 0:
        st.warning("Review monetary discrepancies against reference amounts.")
    else:
        st.success("No monetary discrepancies in the selected observations.")

    if ml is not None and ml["anomaly"].any():
        st.warning("Investigate observations flagged by Isolation Forest.")

    st.caption(
        "These recommendations are deterministic and do not establish root causes."
    )

st.divider()
st.caption("AI Data Observability v1.2 | Independent Portfolio Demonstration")
