# Candidate Profile Transformer

## Overview

Candidate Profile Transformer is a Python application that combines candidate information from multiple sources into a single, structured profile.

The application reads candidate data from a recruiter CSV file and a resume, extracts the required information, normalizes important fields, merges the data using predefined rules, validates the final profile, and generates a clean JSON output.

The project demonstrates a simple data transformation pipeline that can be extended to support additional data sources in the future.

---

## Features

- Read candidate information from a recruiter CSV file
- Extract candidate details from a text-based resume
- Normalize phone numbers and skills
- Merge data from multiple sources
- Remove duplicate skills
- Validate the generated candidate profile
- Generate structured JSON output
- Configure the output using a JSON configuration file
- Unit testing using Pytest

---

## Project Structure

```text
eightfold-candidate-transformer/

├── config/
│   ├── default.json
│   └── custom.json
│
├── input/
│   ├── recruiter.csv
│   └── resume.txt
│
├── output/
│   └── candidate.json
│
├── src/
│   ├── merger/
│   ├── models/
│   ├── normalizers/
│   ├── parsers/
│   └── validation/
│
├── tests/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Technologies Used

- Python
- Pandas
- Pydantic
- python-dateutil
- Pytest

---

## Workflow

```text
Recruiter CSV            Resume
      │                    │
      ▼                    ▼
 CSV Parser         Resume Parser
         │
         ▼
 Data Normalization
         │
         ▼
     Merge Data
         │
         ▼
 Validate Profile
         │
         ▼
 Generate JSON
```

---

## Merge Strategy

| Field | Priority |
|--------|----------|
| Full Name | Resume |
| Email | Recruiter CSV |
| Phone | Recruiter CSV |
| Company | Resume |
| Skills | Merge both sources and remove duplicates |
| Experience | Resume |
| Education | Resume |

---

## Validation

Before generating the final output, the application validates that:

- Candidate name is available
- At least one email address exists
- The final profile follows the defined schema

---

## Configuration

The application supports runtime configuration through:

```text
config/default.json
```

Example:

```json
{
    "include_confidence": true,
    "include_provenance": true
}
```

This allows confidence scores and provenance information to be included or excluded without changing the application code.

---

## How to Run

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
python main.py
```

### Run Tests

```bash
pytest
```

---

## Sample Output

```json
{
    "full_name": "John Smith",
    "emails": [
        "john@example.com"
    ],
    "phones": [
        "+919876543210"
    ],
    "skills": [
        "Python",
        "Java",
        "React",
        "Docker",
        "SQL"
    ]
}
```

---

## Future Improvements

- Support additional resume formats such as PDF and DOCX
- Parse LinkedIn profiles
- Integrate GitHub profile information
- Improve skill extraction using NLP
- Add a simple web interface for uploading files

---

## Learning Outcomes

This project helped in understanding:

- Data parsing from structured and unstructured sources
- Data normalization techniques
- Conflict resolution while merging information
- Schema validation
- Modular Python project organization
- Writing and running unit tests