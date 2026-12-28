
import os
from pathlib import Path

import pandas as pd
import mysql.connector
from dotenv import load_dotenv

from skill_taxonomy import SKILL_TAXONOMY


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
PROJECT_ROOT = BASE_DIR.parent

load_dotenv(PROJECT_ROOT / ".env")

JOBS_FILE = BASE_DIR / "data" / "processed" / "jobs_clean.csv"
SKILLS_FILE = BASE_DIR / "data" / "processed" / "extracted_skills.csv"


def clean_value(value):
    if pd.isna(value):
        return None
    return value


def main():
    connection = None
    cursor = None

    try:
        # Check environment configuration
        password = os.getenv("DB_PASSWORD")

        if not password or password == "YOUR_MYSQL_PASSWORD":
            raise ValueError(
                "Please set your actual MySQL password in the root .env file."
            )

        # Connect to MySQL
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            user=os.getenv("DB_USER", "root"),
            password=password,
            database=os.getenv("DB_NAME", "labour_market_db")
        )

        cursor = connection.cursor()
        print("MySQL connected successfully!")

        # Read CSV files
        jobs_df = pd.read_csv(JOBS_FILE)
        skills_df = pd.read_csv(SKILLS_FILE)

        # 1. Insert jobs
        job_sql = """
        INSERT INTO job_postings
        (job_id, job_title, source, job_description,
         state, district, posted_date, source_url)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
        job_title = VALUES(job_title),
        source = VALUES(source),
        job_description = VALUES(job_description),
        state = VALUES(state),
        district = VALUES(district),
        posted_date = VALUES(posted_date),
        source_url = VALUES(source_url)
        """

        for _, row in jobs_df.iterrows():
            posted_date = pd.to_datetime(
                row["posted_date"], errors="coerce"
            )

            cursor.execute(job_sql, (
                clean_value(row["job_id"]),
                clean_value(row["job_title"]),
                clean_value(row["source"]),
                clean_value(row["job_description"]),
                clean_value(row["state"]),
                clean_value(row["district"]),
                None if pd.isna(posted_date) else posted_date.date(),
                clean_value(row["source_url"])
            ))

        print(f"Jobs processed: {len(jobs_df)}")

        # 2. Insert skill dictionary
        skill_sql = """
        INSERT INTO skill_dictionary
        (skill_id, skill_name, category)
        VALUES (%s, %s, %s)
        ON DUPLICATE KEY UPDATE
        skill_name = VALUES(skill_name),
        category = VALUES(category)
        """

        for skill_id, details in SKILL_TAXONOMY.items():
            cursor.execute(skill_sql, (
                skill_id,
                details["name"],
                details["category"]
            ))

        print(f"Skills processed: {len(SKILL_TAXONOMY)}")

        # 3. Insert extracted skills
        extracted_sql = """
        INSERT INTO extracted_skills
        (job_id, skill_id, matched_phrase, extraction_method)
        VALUES (%s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
        matched_phrase = VALUES(matched_phrase),
        extraction_method = VALUES(extraction_method)
        """

        for _, row in skills_df.iterrows():
            cursor.execute(extracted_sql, (
                clean_value(row["job_id"]),
                clean_value(row["skill_id"]),
                clean_value(row["matched_phrase"]),
                clean_value(row["extraction_method"])
            ))

        print(f"Extracted skills processed: {len(skills_df)}")

        connection.commit()
        print("\nAll data imported successfully!")

    except Exception as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("\nImport failed:", error)

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
            print("MySQL connection closed.")


if __name__ == "__main__":
    main()
