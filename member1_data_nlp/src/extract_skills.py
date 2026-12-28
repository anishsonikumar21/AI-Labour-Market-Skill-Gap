
import pandas as pd
import re
from pathlib import Path
from skill_taxonomy import SKILL_TAXONOMY

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "processed" / "jobs_clean.csv"
OUTPUT_FILE = BASE_DIR / "data" / "processed" / "extracted_skills.csv"


def extract_skills():

    print("\n===== AI LABOUR MARKET SKILL EXTRACTOR =====")

    if not INPUT_FILE.exists():
        print("ERROR: Clean jobs file not found!")
        return

    df = pd.read_csv(INPUT_FILE)
    results = []

    for _, job in df.iterrows():

        description = str(job["job_description"]).lower()

        for skill_id, details in SKILL_TAXONOMY.items():

            skill_name = details["name"]

            aliases = set(details["aliases"])
            aliases.add(skill_name)

            # Add Python as an explicit searchable term
            if skill_name == "Python":
                aliases.add("python")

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
                        "skill_name": skill_name,
                        "category": details["category"],
                        "matched_phrase": alias,
                        "extraction_method": "Dictionary Matching"
                    })

                    break

    result_df = pd.DataFrame(results)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    result_df.to_csv(OUTPUT_FILE, index=False)

    print("Total jobs:", len(df))
    print("Skills extracted:", len(result_df))
    print("Output file:", OUTPUT_FILE)

    print("\nExtracted Skills:")
    if not result_df.empty:
        print(result_df[["job_id", "skill_name"]].to_string(index=False))
    else:
        print("No skills found.")


if __name__ == "__main__":
    extract_skills()
