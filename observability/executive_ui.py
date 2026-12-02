"""Advanced executive dashboard - version 1.2."""

import streamlit as st
import altair as alt

from observability.executive import (
    executive_metrics,
    pipeline_ranking,
    historical_trends,
    severity_report,
    executive_summary
)


def render_executive(frame):

    st.header("Advanced Executive Dashboard")

    st.caption(
        "Data Quality | Pipeline Health | SLA Compliance"
    )

    sla = st.slider(
        "SLA latency threshold (seconds)",
        min_value=1.0,
        max_value=60.0,
        value=5.0,
        step=0.5
    )

    metrics = executive_metrics(frame, sla)
    ranking = pipeline_ranking(frame, sla)
    trends = historical_trends(frame, sla)
    severity = severity_report(frame)

    # EXECUTIVE INDICATORS

    a, b, c, d = st.columns(4)

    a.metric(
        "Data Quality Score",
        f"{metrics['data_quality_score']:.2f}%"
    )

    b.metric(
        "Pipeline Health Score",
        f"{metrics['pipeline_health_score']:.2f}%"
    )

    c.metric(
        "SLA Compliance",
        f"{metrics['sla_compliance']:.2f}%"
    )

    d.metric(
        "Critical Mismatches",
        metrics["critical_mismatches"]
    )

    a, b, c, d = st.columns(4)

    a.metric(
        "Total Records",
        f"{metrics['total_records']:,}"
    )

    b.metric(
        "SLA Violations",
        metrics["sla_violations"]
    )

    c.metric(
        "Average Latency",
        f"{metrics['average_latency']:.2f} s"
    )

    d.metric(
        "Maximum Latency",
        f"{metrics['maximum_latency']:.2f} s"
    )

    st.caption(
        "Health score = 60% financial consistency "
        "+ 40% SLA compliance. Demonstrative criteria."
    )

    st.divider()

    # PIPELINE RANKING

    st.subheader("Pipeline Health Ranking")

    chart = alt.Chart(ranking).mark_bar(
        cornerRadiusEnd=6,
        size=35
    ).encode(
        y=alt.Y(
            "pipeline:N",
            sort="-x",
            title="Pipeline"
        ),
        x=alt.X(
            "pipeline_health_score:Q",
            title="Health Score (%)",
            scale=alt.Scale(domain=[0, 100])
        ),
        color=alt.Color(
            "pipeline_health_score:Q",
            scale=alt.Scale(
                domain=[0, 50, 75, 100],
                range=[
                    "#EF4444",
                    "#F97316",
                    "#F59E0B",
                    "#22C55E"
                ]
            ),
            legend=None
        ),
        tooltip=[
            "rank:Q",
            "pipeline:N",
            "observations:Q",
            "data_quality_score:Q",
            "sla_compliance:Q",
            "pipeline_health_score:Q"
        ]
    ).properties(height=250)

    st.altair_chart(
        chart,
        use_container_width=True
    )

    st.dataframe(
        ranking[
            [
                "rank",
                "pipeline",
                "observations",
                "data_quality_score",
                "sla_compliance",
                "pipeline_health_score",
                "critical_mismatches"
            ]
        ],
        hide_index=True,
        use_container_width=True
    )

    st.divider()

    # HISTORICAL PERFORMANCE

    st.subheader("Historical Performance Trends")

    historical = trends.melt(
        id_vars=["date"],
        value_vars=[
            "data_quality_score",
            "sla_compliance",
            "pipeline_health_score"
        ],
        var_name="indicator",
        value_name="score"
    )

    historical["indicator"] = (
        historical["indicator"].map({
            "data_quality_score": "Data Quality",
            "sla_compliance": "SLA Compliance",
            "pipeline_health_score": "Pipeline Health"
        })
    )

    chart = alt.Chart(historical).mark_line(
        point=True
    ).encode(
        x=alt.X("date:T", title="Date"),
        y=alt.Y(
            "score:Q",
            title="Score (%)",
            scale=alt.Scale(domain=[0, 100])
        ),
        color=alt.Color(
            "indicator:N",
            scale=alt.Scale(
                domain=[
                    "Data Quality",
                    "SLA Compliance",
                    "Pipeline Health"
                ],
                range=[
                    "#22C55E",
                    "#F59E0B",
                    "#38BDF8"
                ]
            )
        ),
        tooltip=[
            "date:T",
            "indicator:N",
            alt.Tooltip("score:Q", format=".2f")
        ]
    ).properties(
        height=350
    ).interactive()

    st.altair_chart(
        chart,
        use_container_width=True
    )

    st.divider()

    # FINANCIAL SEVERITY

    st.subheader("Financial Severity Classification")

    levels = [
        "CONSISTENT",
        "LOW",
        "MEDIUM",
        "HIGH",
        "CRITICAL"
    ]

    counts = (
        severity["severity"]
        .value_counts()
        .reindex(levels, fill_value=0)
        .rename_axis("severity")
        .reset_index(name="observations")
    )

    chart = alt.Chart(counts).mark_bar(
        cornerRadiusEnd=5
    ).encode(
        x=alt.X(
            "severity:N",
            sort=levels,
            title="Severity"
        ),
        y=alt.Y(
            "observations:Q",
            title="Observations"
        ),
        color=alt.Color(
            "severity:N",
            scale=alt.Scale(
                domain=levels,
                range=[
                    "#22C55E",
                    "#38BDF8",
                    "#EAB308",
                    "#F97316",
                    "#EF4444"
                ]
            ),
            legend=None
        ),
        tooltip=[
            "severity:N",
            "observations:Q"
        ]
    ).properties(height=300)

    st.altair_chart(
        chart,
        use_container_width=True
    )

    st.metric(
        "Absolute Monetary Difference",
        f"{metrics['absolute_difference_cents'] / 100:,.2f}"
    )

    st.caption(
        "Synthetic monetary differences are not confirmed losses."
    )

    flagged = severity[
        severity["severity"] != "CONSISTENT"
    ]

    st.dataframe(
        flagged,
        hide_index=True,
        use_container_width=True
    )

    st.download_button(
        "Download Severity Report",
        flagged.to_csv(index=False),
        file_name="severity_report.csv",
        mime="text/csv"
    )

    st.divider()

    # EXECUTIVE SUMMARY

    st.subheader("Automated Executive Summary")

    st.info(
        executive_summary(frame, sla)
    )

    st.caption(
        "Deterministic analysis of synthetic data. "
        "Not a production SLA or financial loss assessment."
    )
