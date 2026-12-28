
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

RAW_FILE = BASE_DIR / "data" / "raw" / "jobs.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "jobs_clean.csv"
REJECTED_FILE = BASE_DIR / "data" / "processed" / "jobs_rejected.csv"


def clean_jobs():

    print("\n===== AI LABOUR MARKET DATA CLEANER =====")

    # Check dataset
    if not RAW_FILE.exists():
        print("ERROR: jobs.csv not found!")
        return

    # Read CSV
    df = pd.read_csv(RAW_FILE)

    print("Original records:", len(df))

    # Required columns
    required_columns = [
        "job_id",
        "job_title",
        "source",
        "job_description",
        "state",
        "district",
        "posted_date",
        "source_url"
    ]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        print("Missing columns:", missing_columns)
        return

    # Clean text fields
    text_columns = [
        "job_id",
        "job_title",
        "source",
        "job_description",
        "state",
        "district",
        "source_url"
    ]

    for col in text_columns:
        df[col] = df[col].fillna("").astype(str).str.strip()

    # Reject missing IDs and descriptions
    invalid = (
        (df["job_id"] == "") |
        (df["job_description"] == "")
    )

    rejected = df[invalid].copy()
    df = df[~invalid].copy()

    # Remove duplicate job IDs
    duplicate_mask = df.duplicated(
        subset=["job_id"],
        keep="first"
    )

    rejected = pd.concat(
        [rejected, df[duplicate_mask]],
        ignore_index=True
    )

    df = df[~duplicate_mask].copy()

    # Convert dates
    df["posted_date"] = pd.to_datetime(
        df["posted_date"],
        errors="coerce"
    )

    invalid_dates = df["posted_date"].isna()

    rejected = pd.concat(
        [rejected, df[invalid_dates]],
        ignore_index=True
    )

    df = df[~invalid_dates].copy()

    # Normalize locations
    df["state"] = df["state"].str.title()
    df["district"] = df["district"].str.title()

    # Normalize job descriptions
    df["job_description"] = (
        df["job_description"]
        .str.replace(r"\s+", " ", regex=True)
        .str.strip()
    )

    # Save results
    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    df.to_csv(OUTPUT_FILE, index=False)
    rejected.to_csv(REJECTED_FILE, index=False)

    print("\nCleaning completed successfully!")
    print("Clean records:", len(df))
    print("Rejected records:", len(rejected))
    print("Output:", OUTPUT_FILE)
    print("Rejected:", REJECTED_FILE)


if __name__ == "__main__":
    clean_jobs()
