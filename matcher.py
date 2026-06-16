def calculate_match_score(
        resume_skills,
        job_skills):

    if len(job_skills) == 0:
        return 0

    matching = (
        set(resume_skills)
        &
        set(job_skills)
    )

    score = (
        len(matching)
        /
        len(job_skills)
    ) * 100

    return round(score, 2)


def get_missing_skills(
        resume_skills,
        job_skills):

    return list(
        set(job_skills)
        -
        set(resume_skills)
    )