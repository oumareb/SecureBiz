# SecureBiz 🔒

A cybersecurity self-assessment application designed to help small businesses identify security gaps and develop personalized security action plans.

## Live Demo

[Launch SecureBiz](https://securebiz-eojfse7rt4f7j4nhwzthey.streamlit.app/)

## Project Overview

Small businesses often lack the resources and technical expertise needed to evaluate their cybersecurity practices. SecureBiz aims to make cybersecurity assessments more accessible, understandable, and actionable.

The application is informed by the NIST Cybersecurity Framework (CSF) 2.0.

## Features

- Interactive 16-question cybersecurity assessment
- Automated cybersecurity scoring system
- Individual scores across all six NIST CSF functions
- Interactive dashboard and data visualization
- Priority-based cybersecurity recommendations
- Educational cybersecurity resources
- Downloadable PDF assessment reports
- Input validation and error handling
- Eight automated software tests

## Application Screenshots

The following screenshots demonstrate a sample assessment.

### Homepage and Questionnaire
![Homepage](screenshots/01-homepage.png)

### NIST Function Breakdown
![Dashboard](screenshots/02-function-breakdown.png)

### High-Priority Recommendations
![High Priority](screenshots/03-high-priority.png)

### Medium-Priority Recommendations
![Medium Priority](screenshots/04-medium-priority.png)

### Downloadable Assessment Report
![Report Download](screenshots/05-report-download.png)

## Cybersecurity Framework

SecureBiz organizes its assessment around the six NIST CSF 2.0 functions.

| Function | Purpose |
|---|---|
| Govern | Establish cybersecurity policies and responsibilities |
| Identify | Understand assets, vulnerabilities, and risks |
| Protect | Implement cybersecurity safeguards |
| Detect | Identify suspicious activity and threats |
| Respond | Manage cybersecurity incidents |
| Recover | Restore affected systems and operations |

## Assessment Methodology

The assessment consists of 16 questions, each worth 20 points, for a maximum score of 320 points.

The overall score is calculated by dividing the points earned by the maximum possible points and multiplying by 100.

| Score | Classification |
|---|---|
| 80–100% | Strong security practices |
| 60–79% | Moderate security practices |
| 40–59% | Weak security practices |
| Below 40% | Significant security gaps |

Recommendations are organized by custom priority levels: High, Medium, and Low.

## Technologies Used

- Python
- Streamlit
- Pandas
- ReportLab
- Pytest
- Git and GitHub

## Project Structure

```text
SecureBiz/
├── app.py
├── assessment.py
├── questions.py
├── report.py
├── main.py
├── test_assessment.py
├── requirements.txt
├── .gitignore
├── README.md
└── screenshots/
    ├── 01-homepage.png
    ├── 02-function-breakdown.png
    ├── 03-high-priority.png
    ├── 04-medium-priority.png
    └── 05-report-download.png
```

| File | Purpose |
|---|---|
| app.py | Interactive Streamlit application |
| assessment.py | Assessment and scoring engine |
| questions.py | Cybersecurity questionnaire |
| report.py | PDF report generation |
| main.py | Command-line assessment interface |
| test_assessment.py | Automated software tests |
| requirements.txt | Project dependencies |

## Application Workflow

1. Enter business information.
2. Complete the cybersecurity questionnaire.
3. Submit the assessment.
4. Review cybersecurity scores and identified gaps.
5. Explore prioritized security recommendations.
6. Download a personalized PDF report.

## Installation

Install the required dependencies:

```bash
python3 -m pip install -r requirements.txt
```

Launch the application:

```bash
python3 -m streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

## Automated Testing

The assessment engine includes eight automated tests.

| Test | Status |
|---|---|
| Perfect assessment score | Passed |
| Zero assessment score | Passed |
| Partial assessment score | Passed |
| Priority sorting | Passed |
| Individual function scores | Passed |
| Classification boundaries | Passed |
| Missing answers | Passed |
| Invalid answers | Passed |
| Questionnaire integrity | Passed |

All eight tests passed during local development.
Run the tests using:

```bash
python3 -m pytest -v
```

## Skills Demonstrated

- Cybersecurity risk assessment
- NIST CSF 2.0 fundamentals
- Security gap identification
- Security remediation planning
- Python programming
- Modular software architecture
- Defensive programming
- Automated software testing
- Data visualization
- Technical documentation
- Version control

## Future Improvements

- Expanded cybersecurity questionnaire
- Industry-specific assessments
- Risk-based scoring
- Assessment history and progress tracking
- Improved PDF report design
- Additional cybersecurity framework mappings
- Expanded automated test coverage

## Official Resources

- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [NIST Small Business Quick Start Guide](https://csrc.nist.gov/pubs/sp/1300/final)

## Disclaimer

SecureBiz is an educational self-assessment tool informed by the NIST Cybersecurity Framework 2.0.

Its scores, classifications, and priorities are based on a custom assessment model and do not represent official NIST ratings, certification, or a comprehensive cybersecurity audit.

## Author

**Oumare Barry**

The Ohio State University

Cybersecurity and Information Technology

Developed as an independent project to explore cybersecurity risk assessment, software development, and practical security solutions for small businesses.