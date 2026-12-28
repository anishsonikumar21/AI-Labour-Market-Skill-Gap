# AI-Driven Labour Market & Regional Skill Gap Forecasting Engine

## Project Overview

An AI-powered platform designed to analyze regional labour market demand, identify skill gaps, and forecast future workforce requirements.

The system aims to connect industry skill requirements with available educational and training curricula.

## Key Features

- Job market data collection and processing
- NLP-based skill extraction
- Regional labour market analysis
- AI-based job demand forecasting
- Skill gap identification
- Curriculum and industry skill comparison
- Interactive data visualization dashboard

## Project Architecture

### Member 1 – Data Collection, NLP & Database
- Job dataset collection
- Data cleaning and preprocessing
- Skill taxonomy development
- Skill extraction
- MySQL database management

### Member 2 – AI/ML & Backend
- Demand forecasting
- Skill gap analysis
- Machine learning models
- FastAPI development

### Member 3 – Frontend & Visualization
- Streamlit dashboard
- Plotly visualizations
- API integration
- Regional analytics

## Technology Stack

- Python
- Pandas
- NLP and Regular Expressions
- MySQL
- Scikit-learn
- FastAPI
- Streamlit
- Plotly
- Git and GitHub

## Project Structure

```text
AI-Labour-Market-Skill-Gap/
│
├── member1_data_nlp/
│   ├── data/
│   │   ├── raw/
│   │   ├── processed/
│   │   └── curriculum/
│   ├── reports/
│   ├── sql/
│   └── src/
│
├── data_quality_report.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Current Development Status

- Member 1 initial data pipeline: Completed
- MySQL integration: Completed
- Initial skill extraction: Completed
- Data quality checks: Passed
- Real-world dataset integration: Pending
- AI/ML forecasting: Pending
- Frontend dashboard: Pending
- Full system integration: Pending

**Dataset Note:** The current six job postings are synthetic demonstration records. They are not real labour-market evidence.

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Configure your local MySQL database.
5. Create a root `.env` file using your own database credentials.
6. Run the Member 1 processing scripts.

## Database

Database: `labour_market_db`

Tables:
- job_postings
- skill_dictionary
- extracted_skills
- institutes
- courses
- curriculum_modules
- sources

## Team

AI-Driven Labour Market & Regional Skill Gap Forecasting Engine

## License

To be decided by the project team.