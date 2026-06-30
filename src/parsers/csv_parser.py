import pandas as pd

from src.models.candidate import Candidate


def parse_csv(csv_path: str) -> Candidate:
    """
    Reads recruiter CSV and converts it into
    the canonical Candidate model.
    """

    df = pd.read_csv(csv_path)

    row = df.iloc[0]

    candidate = Candidate(
    candidate_id="CSV-001",
    full_name=row.get("Name"),
    emails=[row.get("Email")] if pd.notna(row.get("Email")) else [],
    phones=[str(row.get("Phone"))] if pd.notna(row.get("Phone")) else [],
    current_company=row.get("Company"),
)

    candidate.provenance = {
        "full_name": "Recruiter CSV",
        "emails": "Recruiter CSV",
        "phones": "Recruiter CSV",
        "current_company": "Recruiter CSV",
    }

    candidate.confidence = {
        "full_name": 0.95,
        "emails": 0.98,
        "phones": 0.98,
        "current_company": 0.90,
    }

    return candidate