from data.skills import SKILLS_DB


def extract_skills(text):
    """
    Find skills from text.
    """

    text = text.lower()

    found_skills = []

    for skill in SKILLS_DB:

        if skill.lower() in text:

            found_skills.append(skill)

    return sorted(list(set(found_skills)))