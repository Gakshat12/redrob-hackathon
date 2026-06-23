def jd_match_score(candidate, jd_features):

    score = 0

    # Experience Match
    exp = candidate["profile"]["years_of_experience"]

    min_exp = jd_features["min_experience"]
    max_exp = jd_features["max_experience"]

    if min_exp is not None and max_exp is not None:
        if min_exp <= exp <= max_exp:
            score += 20

    # Search career history
    text = ""

    for job in candidate["career_history"]:
        text += " " + job["description"].lower()

    # Search summary
    text += " " + candidate["profile"]["summary"].lower()

    # Search skills
    for skill in candidate["skills"]:
        text += " " + skill["name"].lower()

    matched = []

    for concept in jd_features["concepts"]:

        if concept in text:
            score += 5
            matched.append(concept)

    return {
        "score": score,
        "matched_concepts": matched
    }