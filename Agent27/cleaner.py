from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = ["student_id", "name", "age", "class", "city"]

def inspect_data(df: pd.DataFrame) -> dict:
    """Return a simple, auditable data-quality report."""
    return {
        "row_count": int(len(df)),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_values_by_column": {
            column: int(df[column].isna().sum())
            for column in df.columns
        },
        "blank_name_rows": int(
            df["name"].fillna("").astype(str).str.strip().eq("").sum()
        ),
        "invalid_age_values": int(
            pd.to_numeric(df["age"], errors="coerce").isna().sum()
        ),
    }

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Apply conservative cleaning without inventing missing values."""
    cleaned = df.copy()

    # Normalize whitespace and capitalization for text fields.
    for column in ["name", "city"]:
        cleaned[column] = cleaned[column].astype("string").str.strip()
        cleaned[column] = cleaned[column].str.replace(r"\s+", " ", regex=True)

    cleaned["name"] = cleaned["name"].str.title()
    cleaned["city"] = cleaned["city"].str.title()

    # Convert age to numeric; invalid values become missing, not guessed.
    cleaned["age"] = pd.to_numeric(cleaned["age"], errors="coerce").astype("Int64")

    # Remove exact duplicate records.
    cleaned = cleaned.drop_duplicates()

    # Keep rows with missing names visible in the output but mark them as missing.
    cleaned["name"] = cleaned["name"].replace("", pd.NA)

    return cleaned.reset_index(drop=True)

def run_cleaning(input_path: Path, output_path: Path, report_path: Path) -> dict:
    df = pd.read_csv(input_path, dtype={"student_id": "string"})
    before = inspect_data(df)
    cleaned = clean_data(df)
    after = inspect_data(cleaned)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(output_path, index=False)

    report = {"before": before, "after": after, "rules_applied": [
        "Trim text fields",
        "Normalize repeated whitespace",
        "Title-case names and cities",
        "Convert age to numeric; invalid ages become missing",
        "Remove exact duplicate rows",
        "Do not infer missing names or ages",
    ]}
    import json
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report
