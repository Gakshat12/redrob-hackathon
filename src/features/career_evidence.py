EVIDENCE_KEYWORDS = [
    "retrieval",
    "ranking",
    "recommendation",
    "search",
    "embedding",
    "embeddings",
    "matching",
    "feature engineering",
    "feature store",
    "ab testing",
    "a/b testing",
    "relevance",
    "personalization",
    "ml model",
    "machine learning",
    "inference",
    "serving"
]


def career_evidence_score(candidate):

    text = ""

    for job in candidate["career_history"]:
        text += " " + job["description"].lower()

    score = 0

    for keyword in EVIDENCE_KEYWORDS:

        if keyword in text:
            score += 1

    return score