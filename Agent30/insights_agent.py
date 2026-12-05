from pathlib import Path
import json
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

MONTH_ORDER = ["January", "February", "March", "April", "May", "June",
               "July", "August", "September", "October", "November", "December"]

def analyze_sales(df: pd.DataFrame) -> dict:
    required = {"month", "product", "revenue", "units"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    if df.empty:
        raise ValueError("Dataset contains no rows.")

    numeric = df.copy()
    numeric["revenue"] = pd.to_numeric(numeric["revenue"], errors="raise")
    numeric["units"] = pd.to_numeric(numeric["units"], errors="raise")
    if numeric[["revenue", "units"]].isna().any().any():
        raise ValueError("Revenue and units must not contain missing values.")
    if numeric[["month", "product"]].isna().any().any():
        raise ValueError("Month and product must not contain missing values.")
    invalid_months = sorted(set(numeric["month"]) - set(MONTH_ORDER))
    if invalid_months:
        raise ValueError(f"Unrecognized month values: {invalid_months}")

    total_revenue = float(numeric["revenue"].sum())
    total_units = int(numeric["units"].sum())
    average_revenue_per_row = float(numeric["revenue"].mean())

    product_revenue = numeric.groupby("product")["revenue"].sum().sort_values(ascending=False)
    monthly_revenue = numeric.groupby("month")["revenue"].sum()
    monthly_revenue = monthly_revenue.reindex([m for m in MONTH_ORDER if m in monthly_revenue.index])

    best_product = str(product_revenue.index[0])
    best_month = str(monthly_revenue.idxmax())
    has_variation = numeric["revenue"].nunique() > 1 and numeric["units"].nunique() > 1
    correlation = float(numeric["revenue"].corr(numeric["units"])) if len(numeric) > 1 and has_variation else None

    observations = [
        f"Total recorded revenue is {total_revenue:,.2f}.",
        f"Total recorded units sold is {total_units:,}.",
        f"{best_product} has the highest total revenue in this dataset ({product_revenue.iloc[0]:,.2f}).",
        f"{best_month} is the strongest recorded month by total revenue ({monthly_revenue.max():,.2f}).",
    ]
    if correlation is not None:
        observations.append(
            f"Revenue and units have a dataset correlation of {correlation:.3f}; this is descriptive and does not establish causation."
        )
    else:
        observations.append("Revenue and units correlation could not be calculated (for example, fewer than two rows or a constant variable).")

    return {
        "total_revenue": total_revenue,
        "total_units": total_units,
        "average_revenue_per_row": average_revenue_per_row,
        "revenue_by_product": {str(k): float(v) for k, v in product_revenue.items()},
        "revenue_by_month": {str(k): float(v) for k, v in monthly_revenue.items()},
        "best_product": best_product,
        "best_month": best_month,
        "revenue_units_correlation": correlation,
        "observations": observations,
        "suggested_follow_up_questions": [
            "Do we have product costs and profit margins?",
            "Were there promotions or price changes during these months?",
            "Can we compare the same months from previous years?",
            "Were inventory shortages limiting sales?",
        ],
    }

def write_report(insights: dict, output_path: Path) -> None:
    lines = ["# Business Insights Report", "", "## Key metrics", "",
             f"- Total revenue: {insights['total_revenue']:,.2f}",
             f"- Total units: {insights['total_units']:,}",
             f"- Average revenue per data row: {insights['average_revenue_per_row']:,.2f}",
             f"- Highest-revenue product: {insights['best_product']}",
             f"- Strongest month: {insights['best_month']}", "",
             "## Revenue by product", ""]
    for product, revenue in insights["revenue_by_product"].items():
        lines.append(f"- {product}: {revenue:,.2f}")
    lines += ["", "## Observations", ""]
    lines += [f"- {item}" for item in insights["observations"]]
    lines += ["", "## Questions to investigate next", ""]
    lines += [f"- {item}" for item in insights["suggested_follow_up_questions"]]
    lines += ["", "## Limitations", "",
              "These findings describe only the provided data. Correlation does not prove causation. Costs, promotions, inventory, seasonality, and external factors were not supplied."]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(lines), encoding="utf-8")

def create_business_charts(df: pd.DataFrame, output_dir: Path) -> list[str]:
    """Create chart types chosen for their analytical purpose."""
    required = {"month", "product", "revenue", "units"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    if df.empty:
        raise ValueError("Dataset contains no rows.")
    chart_df = df.copy()
    chart_df["revenue"] = pd.to_numeric(chart_df["revenue"], errors="raise")
    chart_df["units"] = pd.to_numeric(chart_df["units"], errors="raise")
    if chart_df[["revenue", "units"]].isna().any().any():
        raise ValueError("Revenue and units must not contain missing values.")
    if chart_df[["month", "product"]].isna().any().any():
        raise ValueError("Month and product must not contain missing values.")
    invalid_months = sorted(set(chart_df["month"]) - set(MONTH_ORDER))
    if invalid_months:
        raise ValueError(f"Unrecognized month values: {invalid_months}")
    df = chart_df
    output_dir.mkdir(parents=True, exist_ok=True)
    charts = []

    # Bar: compare total revenue across products.
    product_revenue = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
    fig, ax = plt.subplots()
    product_revenue.plot(kind="bar", ax=ax)
    ax.set_title("Revenue by Product (Comparison)")
    ax.set_xlabel("Product")
    ax.set_ylabel("Revenue")
    fig.tight_layout()
    path = output_dir / "product_revenue_bar.png"
    fig.savefig(path)
    plt.close(fig)
    charts.append(str(path))

    # Line: show revenue trend over ordered months.
    monthly = df.groupby("month")["revenue"].sum()
    monthly = monthly.reindex([m for m in MONTH_ORDER if m in monthly.index])
    fig, ax = plt.subplots()
    monthly.plot(kind="line", marker="o", ax=ax)
    ax.set_title("Monthly Revenue Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue")
    fig.tight_layout()
    path = output_dir / "monthly_revenue_line.png"
    fig.savefig(path)
    plt.close(fig)
    charts.append(str(path))

    # Histogram: distribution of row-level revenue values.
    fig, ax = plt.subplots()
    df["revenue"].plot(kind="hist", bins=8, ax=ax)
    ax.set_title("Revenue Distribution")
    ax.set_xlabel("Revenue per record")
    ax.set_ylabel("Frequency")
    fig.tight_layout()
    path = output_dir / "revenue_histogram.png"
    fig.savefig(path)
    plt.close(fig)
    charts.append(str(path))

    # Scatter: examine relationship between units and revenue, not causal inference.
    fig, ax = plt.subplots()
    df.plot(kind="scatter", x="units", y="revenue", ax=ax)
    ax.set_title("Units Sold vs Revenue")
    ax.set_xlabel("Units")
    ax.set_ylabel("Revenue")
    fig.tight_layout()
    path = output_dir / "units_revenue_scatter.png"
    fig.savefig(path)
    plt.close(fig)
    charts.append(str(path))

    # Pie: show product contribution when product categories are few.
    fig, ax = plt.subplots()
    product_revenue.plot(kind="pie", autopct="%1.1f%%", ax=ax)
    ax.set_title("Revenue Share by Product")
    ax.set_ylabel("")
    fig.tight_layout()
    path = output_dir / "product_revenue_share_pie.png"
    fig.savefig(path)
    plt.close(fig)
    charts.append(str(path))

    return charts

def run_agent(input_path: Path, output_dir: Path) -> dict:
    df = pd.read_csv(input_path)
    insights = analyze_sales(df)
    output_dir.mkdir(parents=True, exist_ok=True)
    charts = create_business_charts(df, output_dir / "charts")
    insights["charts_created"] = charts
    (output_dir / "insights.json").write_text(json.dumps(insights, indent=2), encoding="utf-8")
    write_report(insights, output_dir / "business_insights.md")
    return insights
