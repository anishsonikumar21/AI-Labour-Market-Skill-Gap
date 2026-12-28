
import csv
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv
import os

ROOT = Path(__file__).resolve().parents[2]
load_dotenv(ROOT / ".env")

CSV_PATH = ROOT / "member1_data_nlp/data/curriculum/gtu_polytechnic_computer_curriculum.csv"

conn = mysql.connector.connect(
    host=os.getenv("DB_HOST", "localhost"),
    user=os.getenv("DB_USER", "root"),
    password=os.getenv("DB_PASSWORD", ""),
    database=os.getenv("DB_NAME", "labour_market_db")
)

cursor = conn.cursor()

# Find or create the Polytechnic course
course_name = "Diploma in Computer Engineering"

cursor.execute(
    "SELECT course_id FROM courses WHERE course_name = %s",
    (course_name,)
)
result = cursor.fetchone()

if result:
    course_id = result[0]
    print("Existing Polytechnic course found:", course_id)
else:
    cursor.execute(
        "INSERT INTO courses (institute_id, course_name, course_type) "
        "VALUES (NULL, %s, %s)",
        (course_name, "Polytechnic")
    )
    conn.commit()
    course_id = cursor.lastrowid
    print("Polytechnic course created:", course_id)

# Import curriculum subjects
inserted = 0
skipped = 0

with open(CSV_PATH, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        semester = row["semester"]
        code = row["subject_code"]
        name = row["subject_name"]

        module_name = f"Semester {semester} - {code} - {name}"

        description = (
            f"Semester: {semester}\n"
            f"Subject Code: {code}\n"
            f"Subject: {name}\n"
            f"Lecture Hours per Week: {row['lecture_hours_per_week']}\n"
            f"Tutorial Hours per Week: {row['tutorial_hours_per_week']}\n"
            f"Practical Hours per Week: {row['practical_hours_per_week']}\n"
            f"Credits: {row['credits']}\n"
            f"Source: Gujarat Technological University"
        )

        cursor.execute(
            "SELECT module_id FROM curriculum_modules "
            "WHERE course_id = %s AND module_name = %s",
            (course_id, module_name)
        )

        if cursor.fetchone():
            skipped += 1
            continue

        cursor.execute(
            "INSERT INTO curriculum_modules "
            "(course_id, module_name, module_description, source_url) "
            "VALUES (%s, %s, %s, %s)",
            (
                course_id,
                module_name,
                description,
                row["source_url"]
            )
        )
        inserted += 1

conn.commit()

cursor.execute(
    "SELECT COUNT(*) FROM curriculum_modules WHERE course_id = %s",
    (course_id,)
)
total = cursor.fetchone()[0]

print("\nPolytechnic curriculum import completed!")
print("New subjects inserted:", inserted)
print("Existing subjects skipped:", skipped)
print("Total subjects in MySQL:", total)

cursor.close()
conn.close()
