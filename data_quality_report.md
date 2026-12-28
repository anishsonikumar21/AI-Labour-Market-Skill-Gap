# Member 1 – Data Quality Report

## Project
AI-Driven Labour Market & Regional Skill Gap Forecasting Engine

## Module
Data Collection, NLP & Database Backend

## 1. Dataset Summary

| Metric | Result |
|---|---:|
| Total job postings | 6 |
| Total skills in taxonomy | 13 |
| Extracted skill records | 19 |
| Rejected records | 0 |
| Duplicate job IDs | 0 |
| Incomplete job records | 0 |
| Duplicate job-skill mappings | 0 |

**Note:** The current dataset contains synthetic demonstration records and is not real labour-market evidence.

## 2. State-wise Job Distribution

| State | Job Count |
|---|---:|
| Gujarat | 4 |
| Maharashtra | 1 |
| Uttar Pradesh | 1 |

## 3. Skill Extraction Results

| Skill | Job Count |
|---|---:|
| Python | 5 |
| SQL | 2 |
| Machine Learning | 2 |
| Deep Learning | 1 |
| Data Visualization | 1 |
| Excel | 1 |
| AWS | 1 |
| Linux | 1 |
| Networking | 1 |
| HTML | 1 |
| CSS | 1 |
| JavaScript | 1 |
| Scikit-learn | 1 |

## 4. Data Quality Checks

- Duplicate job IDs: 0
- Incomplete job records: 0
- Duplicate extracted skill mappings: 0
- Rejected records during cleaning: 0

**Status:** All performed data quality checks passed.

## 5. Database

Database name: `labour_market_db`

Tables created:
1. job_postings
2. skill_dictionary
3. extracted_skills
4. institutes
5. courses
6. curriculum_modules
7. sources

## 6. Processing Tools

- Python
- Pandas
- Regular Expressions
- Dictionary-based Skill Matching
- MySQL
- mysql-connector-python

## 7. Conclusion

The Member 1 pipeline successfully cleaned the demonstration job dataset, extracted skills using dictionary matching, and imported the results into MySQL.

The database is ready for further integration and testing. Real labour-market data and verified curriculum records are still required before drawing actual regional skill-gap conclusions.