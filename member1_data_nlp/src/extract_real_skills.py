
import pandas as pd
import re
from pathlib import Path
from skill_taxonomy import SKILL_TAXONOMY

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "jobs_real_clean.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "extracted_skills_real.csv"


def extract_real_skills():

    print("\n===== REAL JOB SKILL EXTRACTION =====")

    if not INPUT_FILE.exists():
        print("ERROR: Real clean jobs file not found!")
        return

    df = pd.read_csv(INPUT_FILE)
    results = []

    total_jobs = len(df)
    jobs_with_skills = 0
    jobs_without_skills = 0

    for _, job in df.iterrows():

        description = str(job["job_description"])

        # Remove the metadata prefix
        description = (
            description
            .replace("Listed skills:", "")
            .strip()
            .lower()
        )

        # Skip records without skill metadata
        if not description or description == "nan":
            jobs_without_skills += 1
            continue

        jobs_with_skills += 1

        for skill_id, details in SKILL_TAXONOMY.items():

            aliases = set(details["aliases"])
            aliases.add(details["name"])

            for alias in aliases:

                pattern = (
                    r"(?<![a-z0-9])"
                    + re.escape(alias.lower())
                    + r"(?![a-z0-9])"
                )

                if re.search(pattern, description):

                    results.append({
                        "job_id": job["job_id"],
                        "skill_id": skill_id,
                        "skill_name": details["name"],
                        "category": details["category"],
                        "matched_phrase": alias,
                        "extraction_method": "Dictionary Matching"
                    })

                    break

    result_df = pd.DataFrame(
        results,
        columns=[
            "job_id",
            "skill_id",
            "skill_name",
            "category",
            "matched_phrase",
            "extraction_method"
        ]
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    result_df.to_csv(OUTPUT_FILE, index=False)

    print("\n===== EXTRACTION REPORT =====")
    print("Total real jobs:", total_jobs)
    print("Jobs with skill metadata:", jobs_with_skills)
    print("Jobs without skill metadata:", jobs_without_skills)
    print("Total skill mappings:", len(result_df))

    print("\nTop extracted skills:")

    if not result_df.empty:
        print(result_df["skill_name"].value_counts().to_string())
    else:
        print("No skills found.")

    print("\nOutput file:", OUTPUT_FILE)
    print("\nSkill extraction completed successfully!")


if __name__ == "__main__":
    extract_real_skills()
