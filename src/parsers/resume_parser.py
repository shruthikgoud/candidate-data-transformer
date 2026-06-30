import re

from src.models.candidate import Candidate


def parse_resume(file_path: str) -> Candidate:
    """
    Reads a text resume and converts it into
    the canonical Candidate model.
    """

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    candidate = Candidate()

    # -----------------------------
    # Name
    # -----------------------------
    lines = [line.strip() for line in text.splitlines() if line.strip()]

    if lines:
        candidate.full_name = lines[0]

    # -----------------------------
    # Email
    # -----------------------------
    email_match = re.search(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        text
    )

    if email_match:
        candidate.emails.append(email_match.group())

    # -----------------------------
    # Phone
    # -----------------------------
    phone_match = re.search(
        r'(\+?\d[\d\s-]{8,}\d)',
        text
    )

    if phone_match:
        candidate.phones.append(phone_match.group())

    # -----------------------------
    # Headline
    # -----------------------------
    headline_match = re.search(
        r"Headline:(.*?)Skills:",
        text,
        re.DOTALL
    )

    if headline_match:
        candidate.headline = headline_match.group(1).strip()

    # -----------------------------
    # Skills
    # -----------------------------
    skills_match = re.search(
        r"Skills:(.*?)Experience:",
        text,
        re.DOTALL
    )

    if skills_match:

        skills = [
            skill.strip()
            for skill in skills_match.group(1).splitlines()
            if skill.strip()
        ]

        candidate.skills = skills

    # -----------------------------
    # Experience
    # -----------------------------
    experience_match = re.search(
        r"Experience:(.*?)Education:",
        text,
        re.DOTALL
    )

    if experience_match:

        candidate.experience.append(
            {
                "summary": experience_match.group(1).strip()
            }
        )

    # -----------------------------
    # Education
    # -----------------------------
    education_match = re.search(
        r"Education:(.*?)Portfolio:",
        text,
        re.DOTALL
    )

    if education_match:

        candidate.education.append(
            {
                "summary": education_match.group(1).strip()
            }
        )

    # -----------------------------
    # Portfolio / Links
    # -----------------------------
    links = re.findall(
        r'https?://\S+',
        text
    )

    candidate.links = links

    return candidate