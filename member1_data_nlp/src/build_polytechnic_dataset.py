
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = ROOT / "member1_data_nlp" / "data" / "curriculum"
OUTPUT_FILE = OUTPUT_DIR / "gtu_polytechnic_computer_curriculum.csv"

BASE = "https://www.gtu.ac.in/syllabus/"

SOURCES = {
    1: BASE + "new_diploma/sem-1/sem1_compile.pdf",
    2: BASE + "NEW_Diploma/sem-2/NEW_DIPLOMA_Sem2.pdf",
    3: BASE + "NEW_Diploma/sem-3/pdf/sem3.pdf",
    4: BASE + "new_diploma/sem-4/sem4_final.pdf",
    5: BASE + "NEW_Diploma/sem5/NEWDE5.pdf",
    6: BASE + "NEW_Diploma/Sem6/Sem6_7branch.pdf",
}

# Fields: semester, subject_code, subject_name, L, T, P, credits
subjects = [
    # Semester 1
    (1, "3300001", "Basic Mathematics", 2, 2, 0, 4),
    (1, "3300002", "English", 3, 2, 0, 5),
    (1, "3300003", "Environment Conservation and Hazard Management", 4, 0, 0, 4),
    (1, "3310701", "Computer Programming", 3, 0, 4, 7),
    (1, "3310702", "Fundamental of Digital Electronics", 3, 0, 2, 5),
    (1, "3310703", "Fundamental of Computer Application", 0, 0, 4, 4),

    # Semester 2
    (2, "1990001", "Contributor Personality Development", 4, 0, 0, 4),
    (2, "3320002", "Advanced Mathematics Group 1", 2, 2, 0, 4),
    (2, "3300005", "Basic Physics Group 2", 3, 0, 2, 5),
    (2, "3320701", "Basic Electronics", 3, 0, 2, 5),
    (2, "3320702", "Advanced Computer Programming", 3, 0, 4, 7),
    (2, "3320703", "Static Web Page Designing", 0, 0, 4, 4),

    # Semester 3
    (3, "3330701", "Operating System", 3, 0, 2, 5),
    (3, "3330702", "Programming in C++", 3, 2, 2, 7),
    (3, "3330703", "Database Management System", 3, 2, 2, 7),
    (3, "3330704", "Data Structure", 3, 2, 2, 7),
    (3, "3330705", "Microprocessor and Assembly Language Programming", 3, 0, 2, 5),

    # Semester 4
    (4, "3340701", "Advanced Database Management System", 3, 0, 4, 7),
    (4, "3340702", "Computer Networks", 3, 0, 2, 5),
    (4, "3341603", "Fundamentals of Software Development", 3, 0, 2, 5),
    (4, "3340704", ".NET Programming", 3, 0, 4, 7),
    (4, "3340705", "Computer Organization and Architecture", 3, 0, 0, 3),
    (4, "3340706", "Web Development Tools", 0, 0, 4, 4),

    # Semester 5
    (5, "3350701", "Computer Maintenance and Troubleshooting", 3, 0, 2, 5),
    (5, "3350702", "Dynamic Web Page Development", 3, 0, 4, 7),
    (5, "3350703", "Java Programming", 3, 0, 4, 7),
    (5, "3350706", "Project I", 0, 0, 4, 4),

    # Semester 6
    (6, "3360701", "Advance Java Programming", 3, 0, 4, 7),
    (6, "3360702", "Professional Practices Using Database", 0, 0, 4, 4),
    (6, "3360703", "Networking Management and Administration", 3, 0, 4, 7),
    (6, "3360704", "Mobile Computing and Application Development", 3, 0, 4, 7),
    (6, "3360705", "Dynamic Webpage with Scripting Language", 3, 0, 4, 7),
    (6, "3360706", "Advanced Web Technology", 3, 0, 4, 7),
    (6, "3360707", "Project II", 0, 0, 6, 6),
]

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

columns = [
    "institute_name",
    "course_name",
    "branch_code",
    "semester",
    "subject_code",
    "subject_name",
    "lecture_hours_per_week",
    "tutorial_hours_per_week",
    "practical_hours_per_week",
    "credits",
    "source_name",
    "source_url",
]

with OUTPUT_FILE.open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()

    for sem, code, name, lecture, tutorial, practical, credits in subjects:
        writer.writerow({
            "institute_name": "Gujarat Technological University",
            "course_name": "Diploma in Computer Engineering",
            "branch_code": "07",
            "semester": sem,
            "subject_code": code,
            "subject_name": name,
            "lecture_hours_per_week": lecture,
            "tutorial_hours_per_week": tutorial,
            "practical_hours_per_week": practical,
            "credits": credits,
            "source_name": "GTU_OFFICIAL_DIPLOMA_SYLLABUS",
            "source_url": SOURCES[sem],
        })

print("GTU Polytechnic curriculum dataset created!")
print("Total subject records:", len(subjects))
print("Semesters covered: 1 to 6")
print("Output:", OUTPUT_FILE)
print("Source: Gujarat Technological University")
