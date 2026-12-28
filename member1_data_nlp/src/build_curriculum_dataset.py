import csv
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = PROJECT_ROOT / "member1_data_nlp" / "data" / "curriculum"
OUTPUT_FILE = OUTPUT_DIR / "iti_copa_curriculum.csv"

# Official DGT COPA CTS Curriculum, Version 2.0, March 2023
SOURCE_URL = (
    "https://dgt.gov.in/sites/default/files/2024-12/"
    "COPA_CTS2.0_NSQF-3.5.pdf"
)

curriculum = [
    {
        "module_id": "COPA01",
        "module_name": "Operating System and Software Installation",
        "skill_hours": 94,
        "knowledge_hours": 32,
        "topics": "Operating system; software installation; system configuration; troubleshooting",
        "elective_group": "",
        "elective_option": "",
        "source_pdf_pages": "17-18",
    },
    {
        "module_id": "COPA02",
        "module_name": "Word Processing",
        "skill_hours": 47,
        "knowledge_hours": 14,
        "topics": "Document creation; formatting; tables; page layout; printing",
        "elective_group": "",
        "elective_option": "",
        "source_pdf_pages": "19-22",
    },
    {
        "module_id": "COPA03",
        "module_name": "Spreadsheet Application",
        "skill_hours": 72,
        "knowledge_hours": 18,
        "topics": "Excel workbook; worksheets; formulas; functions; charts; data management",
        "elective_group": "",
        "elective_option": "",
        "source_pdf_pages": "22-26",
    },
    {
        "module_id": "COPA04",
        "module_name": "Presentation Software",
        "skill_hours": 53,
        "knowledge_hours": 13,
        "topics": "Presentation creation; slide formatting; themes; animations; transitions",
        "elective_group": "",
        "elective_option": "",
        "source_pdf_pages": "26-30",
    },
    {
        "module_id": "COPA05",
        "module_name": "MySQL Database Management",
        "skill_hours": 53,
        "knowledge_hours": 13,
        "topics": "DBMS; RDBMS; SQL; DDL; DML; DCL; joins; normalization; transactions",
        "elective_group": "",
        "elective_option": "",
        "source_pdf_pages": "30",
    },
    {
        "module_id": "COPA06",
        "module_name": "Computer Networking",
        "skill_hours": 68,
        "knowledge_hours": 16,
        "topics": "LAN; network devices; Ethernet; IP addressing; subnetting; DNS; DHCP; Internet",
        "elective_group": "",
        "elective_option": "",
        "source_pdf_pages": "30-31",
    },
    {
        "module_id": "COPA07",
        "module_name": "HTML and CSS",
        "skill_hours": 67,
        "knowledge_hours": 17,
        "topics": "HTML elements; forms; multimedia; CSS styling; layouts; navigation",
        "elective_group": "",
        "elective_option": "",
        "source_pdf_pages": "31-32",
    },
    {
        "module_id": "COPA08",
        "module_name": "JavaScript",
        "skill_hours": 173,
        "knowledge_hours": 35,
        "topics": "JavaScript syntax; variables; operators; loops; arrays; functions; DOM; events",
        "elective_group": "",
        "elective_option": "",
        "source_pdf_pages": "33",
    },
    {
        "module_id": "COPA09",
        "module_name": "Advanced Excel and Data Visualization",
        "skill_hours": 73,
        "knowledge_hours": 17,
        "topics": "Advanced Excel; macros; PivotTables; Power Query; charts; Power BI",
        "elective_group": "",
        "elective_option": "",
        "source_pdf_pages": "34",
    },
    {
        "module_id": "COPA10",
        "module_name": "E-Commerce",
        "skill_hours": 25,
        "knowledge_hours": 10,
        "topics": "E-commerce concepts; online transactions; digital business",
        "elective_group": "",
        "elective_option": "",
        "source_pdf_pages": "34-35",
    },
    {
        "module_id": "COPA11",
        "module_name": "Cyber Security",
        "skill_hours": 20,
        "knowledge_hours": 10,
        "topics": "Cyber security concepts; online safety; security awareness",
        "elective_group": "",
        "elective_option": "",
        "source_pdf_pages": "35",
    },
    {
        "module_id": "COPA12",
        "module_name": "Cloud Computing and Application Development Life Cycle",
        "skill_hours": 25,
        "knowledge_hours": 15,
        "topics": "Cloud computing; IaaS; PaaS; SaaS; hosting; application development life cycle",
        "elective_group": "",
        "elective_option": "",
        "source_pdf_pages": "35-36",
    },
    {
        "module_id": "COPA13-PY",
        "module_name": "Python Programming",
        "skill_hours": 70,
        "knowledge_hours": 30,
        "topics": "Python syntax; data types; variables; operators; conditions; loops; collections; modules",
        "elective_group": "COPA_PROGRAMMING_ELECTIVE",
        "elective_option": "Python",
        "source_pdf_pages": "36-37",
    },
]

# Create output directory
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Write CSV
fieldnames = [
    "module_id",
    "module_name",
    "skill_hours",
    "knowledge_hours",
    "topics",
    "elective_group",
    "elective_option",
    "source_name",
    "source_url",
    "source_pdf_pages",
]

with OUTPUT_FILE.open("w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()

    for module in curriculum:
        row = module.copy()
        row["source_name"] = "DGT_COPA_CTS_2023_VERSION_2"
        row["source_url"] = SOURCE_URL
        writer.writerow(row)

print("Curriculum dataset created successfully!")
print(f"Output file: {OUTPUT_FILE}")
print(f"Total records: {len(curriculum)}")
print("Source: Official DGT COPA CTS Curriculum, Version 2.0")