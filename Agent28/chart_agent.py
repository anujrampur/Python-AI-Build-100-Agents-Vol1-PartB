from pathlib import Path
import json
import calendar
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def profile_data(df: pd.DataFrame) -> dict:
    return {
        "rows": int(len(df)),
        "columns": list(df.columns),
        "numeric_columns": list(df.select_dtypes(include="number").columns),
        "categorical_columns": list(df.select_dtypes(exclude="number").columns),
        "missing_values": {c: int(df[c].isna().sum()) for c in df.columns},
    }

def _ordered_trend_values(series: pd.Series) -> pd.Series:
    """Sort month names or parseable dates chronologically; otherwise preserve source order."""
    month_lookup = {name.lower(): i for i, name in enumerate(calendar.month_name) if name}
    month_lookup.update({name.lower(): i for i, name in enumerate(calendar.month_abbr) if name})
    values = list(series.index)
    normalized = [str(value).strip().lower() for value in values]
    if normalized and all(value in month_lookup for value in normalized):
        order = sorted(range(len(values)), key=lambda i: month_lookup[normalized[i]])
        return series.iloc[order]
    parsed = pd.to_datetime(pd.Series(values), errors="coerce")
    if len(values) and parsed.notna().all():
        order = parsed.sort_values().index.tolist()
        return series.iloc[order]
    return series


def suggest_charts(df: pd.DataFrame) -> list[dict]:
    numeric = list(df.select_dtypes(include="number").columns)
    categorical = list(df.select_dtypes(exclude="number").columns)
    suggestions = []
    if categorical and numeric:
        suggestions.append({
            "chart": "bar",
            "reason": f"Compare a numeric measure across categories ({categorical[0]} vs {numeric[0]}).",
            "x": categorical[0],
            "y": numeric[0],
        })
    if numeric:
        suggestions.append({
            "chart": "histogram",
            "reason": "Inspect the distribution of a numeric column.",
            "column": numeric[0],
        })
    month_candidates = [c for c in categorical if c.lower() in {"month", "date", "day", "week"}]
    if month_candidates and numeric:
        suggestions.append({
            "chart": "line",
            "reason": "Show how a numeric measure changes across time-like categories.",
            "x": month_candidates[0],
            "y": numeric[0],
        })
    if len(numeric) >= 2:
        suggestions.append({
            "chart": "scatter",
            "reason": "Explore the relationship between two numeric columns.",
            "x": numeric[0],
            "y": numeric[1],
        })
    return suggestions

def create_charts(df: pd.DataFrame, output_dir: Path) -> list[str]:
    output_dir.mkdir(parents=True, exist_ok=True)
    created = []

    numeric = list(df.select_dtypes(include="number").columns)
    categorical = list(df.select_dtypes(exclude="number").columns)

    if categorical and numeric:
        grouped = df.groupby(categorical[0], dropna=False)[numeric[0]].mean()
        fig, ax = plt.subplots()
        grouped.plot(kind="bar", ax=ax)
        ax.set_title(f"Average {numeric[0]} by {categorical[0]}")
        ax.set_xlabel(categorical[0])
        ax.set_ylabel(f"Average {numeric[0]}")
        fig.tight_layout()
        path = output_dir / "category_comparison.png"
        fig.savefig(path)
        plt.close(fig)
        created.append(str(path))

    for column in numeric[:1]:
        fig, ax = plt.subplots()
        df[column].dropna().plot(kind="hist", bins=8, ax=ax)
        ax.set_title(f"Distribution of {column}")
        ax.set_xlabel(column)
        ax.set_ylabel("Frequency")
        fig.tight_layout()
        path = output_dir / f"{column}_histogram.png"
        fig.savefig(path)
        plt.close(fig)
        created.append(str(path))

    if len(numeric) >= 2:
        fig, ax = plt.subplots()
        df.plot(kind="scatter", x=numeric[0], y=numeric[1], ax=ax)
        ax.set_title(f"{numeric[0]} vs {numeric[1]}")
        fig.tight_layout()
        path = output_dir / "numeric_relationship.png"
        fig.savefig(path)
        plt.close(fig)
        created.append(str(path))

    # A simple trend chart when a month-like category is available.
    month_candidates = [c for c in categorical if c.lower() in {"month", "date", "day", "week"}]
    if month_candidates and numeric:
        month_col = month_candidates[0]
        measure = numeric[0]
        trend = df.groupby(month_col, sort=False)[measure].mean()
        trend = _ordered_trend_values(trend)
        fig, ax = plt.subplots()
        trend.plot(kind="line", marker="o", ax=ax)
        ax.set_title(f"{measure} trend by {month_col}")
        ax.set_xlabel(month_col)
        ax.set_ylabel(measure)
        fig.tight_layout()
        path = output_dir / "monthly_trend.png"
        fig.savefig(path)
        plt.close(fig)
        created.append(str(path))

    return created

def run_agent(input_path: Path, output_dir: Path) -> dict:
    df = pd.read_csv(input_path)
    profile = profile_data(df)
    suggestions = suggest_charts(df)
    charts = create_charts(df, output_dir / "charts")
    report = {
        "profile": profile,
        "suggested_charts": suggestions,
        "charts_created": charts,
    }
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "dashboard_report.json").write_text(
        json.dumps(report, indent=2), encoding="utf-8"
    )
    return report
