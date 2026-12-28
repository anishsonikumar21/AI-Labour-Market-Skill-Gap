
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "raw" / "jobs_real_project_format.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "jobs_real_clean.csv"
REJECTED_FILE = BASE_DIR / "data" / "processed" / "jobs_real_rejected.csv"


def clean_real_jobs():
    print("\n===== REAL JOB DATA CLEANING =====")

    if not INPUT_FILE.exists():
        print("ERROR: Real jobs file not found!")
        return

    df = pd.read_csv(INPUT_FILE)

    required_columns = [
        "job_id", "job_title", "source",
        "job_description", "state", "district", "posted_date"
    ]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        print("Missing columns:", missing_columns)
        return

    for col in required_columns:
        df[col] = df[col].fillna("").astype(str).str.strip()

    df["posted_date"] = pd.to_datetime(
        df["posted_date"], errors="coerce"
    )

    invalid = (
        df["job_id"].eq("")
        | df["job_title"].eq("")
        | df["state"].eq("")
        | df["district"].eq("")
        | df["posted_date"].isna()
    )

    duplicate = df["job_id"].duplicated(keep="first")
    rejected_mask = invalid | duplicate

    rejected = df[rejected_mask].copy()
    clean = df[~rejected_mask].copy()

    clean["posted_date"] = clean["posted_date"].dt.strftime("%Y-%m-%d")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    clean.to_csv(OUTPUT_FILE, index=False)
    rejected.to_csv(REJECTED_FILE, index=False)

    print("Original records:", len(df))
    print("Clean records:", len(clean))
    print("Rejected records:", len(rejected))
    print("\nState-wise records:")
    print(clean["state"].value_counts().to_string())
    print("\nRecords with skill metadata:", clean["job_description"].ne("").sum())
    print("Records without skill metadata:", clean["job_description"].eq("").sum())
    print("\nClean output:", OUTPUT_FILE)
    print("Rejected output:", REJECTED_FILE)


if __name__ == "__main__":
    clean_real_jobs()
