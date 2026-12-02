"""Executive analytics for synthetic data observability."""

import math
import pandas as pd

from observability.analytics import audit


DEFAULT_SLA_SECONDS = 5.0

QUALITY_WEIGHT = 0.60
SLA_WEIGHT = 0.40


def classify_severity(difference_cents):
    """Classify absolute monetary differences in integer cents."""

    amount = abs(difference_cents)

    if amount == 0:
        return "CONSISTENT"

    if amount < 10000:
        return "LOW"

    if amount < 100000:
        return "MEDIUM"

    if amount < 1000000:
        return "HIGH"

    return "CRITICAL"


def executive_metrics(frame, sla_seconds=DEFAULT_SLA_SECONDS):
    """Calculate executive quality and operational metrics."""

    if frame.empty:
        raise ValueError("At least one observation is required")

    if not math.isfinite(sla_seconds) or sla_seconds <= 0:
        raise ValueError("SLA must be positive and finite")

    data = audit(frame)

    total = len(data)

    mismatches = int(data["mismatch"].sum())

    consistent = total - mismatches

    compliant = int(
        (data["latency"] <= sla_seconds).sum()
    )

    quality_score = consistent / total * 100

    sla_compliance = compliant / total * 100

    health_score = (
        quality_score * QUALITY_WEIGHT
        + sla_compliance * SLA_WEIGHT
    )

    severity = data["difference_cents"].map(
        classify_severity
    )

    return {
        "observations": total,
        "consistent": consistent,
        "mismatches": mismatches,
        "mismatch_rate": round(mismatches / total * 100, 2),
        "data_quality_score": round(quality_score, 2),
        "sla_compliance": round(sla_compliance, 2),
        "sla_violations": total - compliant,
        "pipeline_health_score": round(health_score, 2),
        "average_latency": round(float(data["latency"].mean()), 2),
        "maximum_latency": round(float(data["latency"].max()), 2),
        "total_records": int(data["records"].sum()),
        "absolute_difference_cents": int(
            data["difference_cents"].abs().sum()
        ),
        "critical_mismatches": int(
            (severity == "CRITICAL").sum()
        )
    }


def severity_report(frame):
    """Generate financial severity classification."""

    data = audit(frame)

    data["severity"] = data["difference_cents"].map(
        classify_severity
    )

    data["absolute_difference_cents"] = (
        data["difference_cents"].abs()
    )

    return data


def pipeline_ranking(frame, sla_seconds=DEFAULT_SLA_SECONDS):
    """Rank pipelines by their demonstrative health score."""

    rows = []

    for pipeline, group in frame.groupby("pipeline"):

        metrics = executive_metrics(group, sla_seconds)

        metrics["pipeline"] = pipeline

        rows.append(metrics)

    if not rows:
        return pd.DataFrame(
            columns=["pipeline", "pipeline_health_score", "rank"]
        )

    result = pd.DataFrame(rows)

    result = result.sort_values(
        ["pipeline_health_score", "pipeline"],
        ascending=[False, True]
    ).reset_index(drop=True)

    result.insert(0, "rank", range(1, len(result) + 1))

    return result


def historical_trends(frame, sla_seconds=DEFAULT_SLA_SECONDS):
    """Calculate daily executive indicators."""

    data = frame.copy()

    data["date"] = pd.to_datetime(
        data["timestamp"]
    ).dt.normalize()

    rows = []

    for date, group in data.groupby("date"):

        metrics = executive_metrics(group, sla_seconds)

        metrics["date"] = date

        rows.append(metrics)

    return pd.DataFrame(rows)


def executive_summary(frame, sla_seconds=DEFAULT_SLA_SECONDS):
    """Generate a deterministic executive summary."""

    metrics = executive_metrics(frame, sla_seconds)

    ranking = pipeline_ranking(frame, sla_seconds)

    best = ranking.iloc[0]

    worst = ranking.iloc[-1]

    return (
        f"Analyzed {metrics['observations']} synthetic observations. "
        f"Data quality score: {metrics['data_quality_score']:.2f}%. "
        f"SLA compliance: {metrics['sla_compliance']:.2f}%. "
        f"Pipeline health score: "
        f"{metrics['pipeline_health_score']:.2f}%. "
        f"Highest ranked pipeline: {best['pipeline']}. "
        f"Lowest ranked pipeline: {worst['pipeline']}. "
        f"Critical financial mismatches: "
        f"{metrics['critical_mismatches']}. "
        "Financial discrepancies are not confirmed losses. "
        "Scores are demonstrative and not production service guarantees."
    )
