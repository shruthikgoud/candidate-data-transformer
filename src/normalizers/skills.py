def normalize_skills(skills):
    """
    Normalize common skill names.
    """

    skill_map = {
        "js": "JavaScript",
        "javascript": "JavaScript",
        "java script": "JavaScript",
        "py": "Python",
        "reactjs": "React",
        "nodejs": "Node.js",
        "node": "Node.js",
        "sql server": "SQL"
    }

    normalized = []

    for skill in skills:

        key = skill.lower().strip()

        if key in skill_map:
            skill = skill_map[key]

        if skill not in normalized:
            normalized.append(skill)

    return normalized