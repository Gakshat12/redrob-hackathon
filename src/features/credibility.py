PROFICIENCY_MAP = {
    "beginner": 1,
    "intermediate": 2,
    "advanced": 3
}


def credibility_score(candidate):

    skills = candidate["skills"]

    assessments = candidate[
        "redrob_signals"
    ].get(
        "skill_assessment_scores",
        {}
    )

    score = 0

    count = 0

    for skill in skills:

        name = skill["name"]

        endorsements = skill["endorsements"]

        duration = skill["duration_months"]

        proficiency = PROFICIENCY_MAP.get(
            skill["proficiency"].lower(),
            1
        )

        assessment = assessments.get(
            name,
            50
        )

        skill_score = (
            assessment * 0.5
            + endorsements * 0.2
            + duration * 0.2
            + proficiency * 10
        )

        score += skill_score
        count += 1

    if count == 0:
        return 0

    return round(score / count, 2)