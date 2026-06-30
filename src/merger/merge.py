from src.models.candidate import Candidate


def choose(primary, secondary):
    """
    Returns the primary value if available,
    otherwise returns the secondary value.
    """
    if primary:
        return primary
    return secondary


def merge_list(first, second):
    """
    Merge two lists and remove duplicates
    while preserving order.
    """
    merged = []

    for item in first + second:
        if item not in merged:
            merged.append(item)

    return merged


def merge_candidates(csv_candidate: Candidate,
                     resume_candidate: Candidate) -> Candidate:
    """
    Merge CSV candidate and Resume candidate
    into a single canonical profile.
    """

    merged = Candidate()

    # Basic Information
    merged.full_name = choose(
        resume_candidate.full_name,
        csv_candidate.full_name
    )

    merged.current_company = choose(
        resume_candidate.current_company,
        csv_candidate.current_company
    )

    # Contact
    merged.emails = choose(
        csv_candidate.emails,
        resume_candidate.emails
    )

    merged.phones = choose(
        csv_candidate.phones,
        resume_candidate.phones
    )

    # Skills
    merged.skills = merge_list(
        csv_candidate.skills,
        resume_candidate.skills
    )

    # Experience
    merged.experience = merge_list(
        csv_candidate.experience,
        resume_candidate.experience
    )

    # Education
    merged.education = merge_list(
        csv_candidate.education,
        resume_candidate.education
    )

    # Provenance
    merged.provenance = {
        "full_name": "Resume",
        "current_company": "Resume",
        "emails": "Recruiter CSV",
        "phones": "Recruiter CSV",
        "skills": "CSV + Resume",
        "experience": "Resume",
        "education": "Resume"
    }

    # Confidence
    merged.confidence = {
        "full_name": 0.95,
        "current_company": 0.90,
        "emails": 0.98,
        "phones": 0.98,
        "skills": 0.90,
        "experience": 0.90,
        "education": 0.90
    }

    return merged