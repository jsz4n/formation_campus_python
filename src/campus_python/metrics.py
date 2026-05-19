import pandas as pd


def calculate_metrics(df: pd.DataFrame) -> dict:
    """Calculate key KPIs from client data.

    Calculates total revenue, average revenue, premium client count,
    and churn risk clients (defined as those with revenue in the bottom 10%).

    Args:
        df: Enriched clients DataFrame.

    Returns:
        Dictionary containing calculated metrics.
    """
    if df.empty:
        return {
            "total_revenue": 0.0,
            "avg_revenue": 0.0,
            "premium_count": 0,
            "churn_risk_count": 0,
        }

    total_revenue = df["revenue"].sum()
    avg_revenue = df["revenue"].mean()
    premium_count = len(df[df["segment"] == "premium"])

    # Bottom 10% threshold for churn risk
    threshold_10pct = df["revenue"].quantile(0.1)
    churn_risk_count = len(df[df["revenue"] < threshold_10pct])

    return {
        "total_revenue": total_revenue,
        "avg_revenue": avg_revenue,
        "premium_count": premium_count,
        "churn_risk_count": churn_risk_count,
    }


def generate_report(df: pd.DataFrame, metrics: dict) -> str:
    """Generate formatted text report from client statistics.

    Args:
        df: Enriched clients DataFrame.
        metrics: Dictionary of precalculated KPIs.

    Returns:
        String representing the formatted report.
    """
    report_lines = [
        "=== RAPPORT MENSUEL ===",
        f"Revenue total : {metrics['total_revenue']:,.0f} €",
        f"Revenue moyen : {metrics['avg_revenue']:,.0f} €",
        f"Clients premium : {metrics['premium_count']}",
        f"Clients à risque : {metrics['churn_risk_count']}",
        "",
        "Détail par segment :",
    ]

    for segment in ["premium", "standard", "basic"]:
        seg_df = df[df["segment"] == segment]
        segment_revenue = seg_df["revenue"].sum() if not seg_df.empty else 0.0
        report_lines.append(
            f"  {segment.upper()} : {len(seg_df)} clients, {segment_revenue:,.0f} € de revenue"
        )

    return "\n".join(report_lines)
