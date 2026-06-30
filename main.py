import json

from src.parsers.csv_parser import parse_csv
from src.parsers.resume_parser import parse_resume
from src.merger.merge import merge_candidates
from src.normalizers.phone import normalize_phone
from src.normalizers.skills import normalize_skills
from src.validation.schema import validate_candidate


def main():

    # ----------------------------
    # Parse Input Sources
    # ----------------------------
    csv_candidate = parse_csv("input/recruiter.csv")
    resume_candidate = parse_resume("input/resume.txt")

    # ----------------------------
    # Normalize Phone Numbers
    # ----------------------------
    csv_candidate.phones = [
        normalize_phone(phone)
        for phone in csv_candidate.phones
    ]

    resume_candidate.phones = [
        normalize_phone(phone)
        for phone in resume_candidate.phones
    ]

    # ----------------------------
    # Normalize Skills
    # ----------------------------
    csv_candidate.skills = normalize_skills(csv_candidate.skills)
    resume_candidate.skills = normalize_skills(resume_candidate.skills)

    # ----------------------------
    # Merge Candidates
    # ----------------------------
    final_candidate = merge_candidates(
        csv_candidate,
        resume_candidate
    )

    # ----------------------------
    # Validate Candidate
    # ----------------------------
    validate_candidate(final_candidate)

    # ----------------------------
    # Load Runtime Configuration
    # ----------------------------
    with open("config/default.json", "r") as f:
        config = json.load(f)

    output = final_candidate.model_dump()

    # ----------------------------
    # Runtime Configuration
    # ----------------------------
    if not config.get("include_confidence", True):
        output.pop("confidence", None)

    if not config.get("include_provenance", True):
        output.pop("provenance", None)

    # ----------------------------
    # Print Output
    # ----------------------------
    print("\n========== FINAL CANDIDATE ==========\n")
    print(json.dumps(output, indent=4))

    # ----------------------------
    # Save Output
    # ----------------------------
    with open("output/candidate.json", "w") as f:
        json.dump(output, f, indent=4)

    print("\n✅ Candidate profile saved to output/candidate.json")


if __name__ == "__main__":
    main()