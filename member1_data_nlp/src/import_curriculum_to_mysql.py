
import csv
import os
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv

# Project paths
ROOT = Path(__file__).resolve().parents[2]
CSV_FILE = ROOT / "member1_data_nlp" / "data" / "curriculum" / "iti_copa_curriculum.csv"

# Load database configuration
load_dotenv(ROOT / ".env")

db = mysql.connector.connect(
    host=os.getenv("DB_HOST", "localhost"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME", "labour_market_db")
)

cursor = db.cursor()

COURSE_ID = 1

insert_query = """
INSERT INTO curriculum_modules
(course_id, module_name, module_description, source_url)
VALUES (%s, %s, %s, %s)
"""

inserted = 0

try:
    with open(CSV_FILE, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            description = (
                f"Module ID: {row['module_id']}\n"
                f"Skill hours: {row['skill_hours']}\n"
                f"Knowledge hours: {row['knowledge_hours']}\n"
                f"Topics: {row['topics']}\n"
                f"Elective group: {row['elective_group'] or 'None'}\n"
                f"Elective option: {row['elective_option'] or 'None'}\n"
                f"Source PDF pages: {row['source_pdf_pages']}"
            )

            cursor.execute(
                insert_query,
                (
                    COURSE_ID,
                    row["module_name"],
                    description,
                    row["source_url"]
                )
            )
            inserted += 1

    db.commit()

    print("Curriculum imported successfully!")
    print("Course ID:", COURSE_ID)
    print("Records inserted:", inserted)

except Exception:
    db.rollback()
    raise

finally:
    cursor.close()
    db.close()
