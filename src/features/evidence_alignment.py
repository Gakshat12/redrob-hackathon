RETRIEVAL_EVIDENCE = [
    "retrieval",
    "semantic search",
    "vector search",
    "information retrieval",
    "candidate matching",
    "document retrieval",
    "search relevance"
]

RANKING_EVIDENCE = [
    "ranking",
    "learning to rank",
    "reranking",
    "re-ranking",
    "relevance scoring",
    "candidate ranking"
]

RECOMMENDATION_EVIDENCE = [
    "recommendation system",
    "recommendation engine",
    "recommender system",
    "personalization"
]

EVALUATION_EVIDENCE = [
    "a/b testing",
    "ab testing",
    "offline evaluation",
    "online evaluation",
    "benchmark",
    "benchmarking",
    "metrics"
]

PRODUCTION_ML_EVIDENCE = [
    "production",
    "deployed",
    "shipped",
    "serving",
    "latency",
    "scale",
    "users"
]
def contains_any(text, patterns):

    for p in patterns:
        if p in text:
            return True

    return False

def evidence_alignment(candidate):

    text = candidate["profile"]["summary"].lower()

    for job in candidate["career_history"]:
        text += " " + job["description"].lower()

    return {

        "retrieval":
            contains_any(
                text,
                RETRIEVAL_EVIDENCE
            ),

        "ranking":
            contains_any(
                text,
                RANKING_EVIDENCE
            ),

        "recommendation":
            contains_any(
                text,
                RECOMMENDATION_EVIDENCE
            ),

        "evaluation":
            contains_any(
                text,
                EVALUATION_EVIDENCE
            ),

        "production_ml":
            contains_any(
                text,
                PRODUCTION_ML_EVIDENCE
            )
    }

def alignment_score(candidate):

    evidence = evidence_alignment(candidate)

    score = 0

    for value in evidence.values():
        if value:
            score += 1

    return score        