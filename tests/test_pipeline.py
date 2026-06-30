from src.parsers.csv_parser import parse_csv
from src.parsers.resume_parser import parse_resume
from src.merger.merge import merge_candidates


def test_csv_parser():
    candidate = parse_csv("input/recruiter.csv")
    assert candidate.full_name == "John Smith"
    assert len(candidate.emails) == 1


def test_resume_parser():
    candidate = parse_resume("input/resume.txt")
    assert "Python" in candidate.skills
    assert candidate.full_name == "John Smith"


def test_merge():
    csv_candidate = parse_csv("input/recruiter.csv")
    resume_candidate = parse_resume("input/resume.txt")

    merged = merge_candidates(csv_candidate, resume_candidate)

    assert "Python" in merged.skills
    assert merged.full_name == "John Smith"