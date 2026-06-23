RETRIEVAL_PATTERNS = [
    "retrieval",
    "semantic search",
    "vector search",
    "information retrieval",
    "candidate matching",
    "search relevance"
]

RANKING_PATTERNS = [
    "ranking",
    "learning to rank",
    "reranking",
    "re-ranking",
    "relevance scoring"
]

RECOMMENDATION_PATTERNS = [
    "recommendation system",
    "recommendation engine",
    "recommender system",
    "personalization"
]

EVALUATION_PATTERNS = [
    "a/b testing",
    "ab testing",
    "offline evaluation",
    "online evaluation",
    "benchmark",
    "benchmarking",
    "metrics"
]

PRODUCTION_PATTERNS = [
    "production",
    "deployed",
    "shipped",
    "serving",
    "scale",
    "latency",
    "users"
]


def count_matches(text, patterns):

    count = 0

    for pattern in patterns:
        if pattern in text:
            count += 1

    return count


def extract_evidence(candidate):

    text = ""

    text += candidate["profile"]["summary"].lower()

    for job in candidate["career_history"]:
        text += " " + job["description"].lower()

    return {
        "retrieval": count_matches(
            text,
            RETRIEVAL_PATTERNS
        ),

        "ranking": count_matches(
            text,
            RANKING_PATTERNS
        ),

        "recommendation": count_matches(
            text,
            RECOMMENDATION_PATTERNS
        ),

        "evaluation": count_matches(
            text,
            EVALUATION_PATTERNS
        ),

        "production": count_matches(
            text,
            PRODUCTION_PATTERNS
        )
    }