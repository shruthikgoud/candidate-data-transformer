from src.models.candidate import Candidate


def validate_candidate(candidate: Candidate):
    """
    Perform simple validation.
    """

    if not candidate.full_name:
        raise ValueError("Candidate name is missing.")

    if not candidate.emails:
        raise ValueError("Candidate email is missing.")

    return True