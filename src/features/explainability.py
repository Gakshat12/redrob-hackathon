from src.features.evidence_alignment import evidence_alignment


def generate_reason(candidate, jd_features=None):

    evidence = evidence_alignment(candidate)

    exp = candidate["profile"]["years_of_experience"]

    desc = " ".join([
        job["description"]
        for job in candidate["career_history"][:3]
    ]).lower()

    reasons = []

    reasons.append(
        f"{exp} years of experience"
    )

    if evidence["recommendation"]:

        if "marketplace" in desc:
            reasons.append(
                "built production recommendation systems"
            )
        else:
            reasons.append(
                "recommendation systems experience"
            )

    if evidence["retrieval"]:

        if any(
            word in desc
            for word in [
                "faiss",
                "pinecone",
                "vector",
                "embedding"
            ]
        ):
            reasons.append(
                "designed semantic retrieval and search systems"
            )
        else:
            reasons.append(
                "retrieval/search systems experience"
            )

    if evidence["ranking"]:

        if any(
            word in desc
            for word in [
                "ranker",
                "ranking",
                "relevance"
            ]
        ):
            reasons.append(
                "ranking and relevance optimization experience"
            )
        else:
            reasons.append(
                "ranking systems experience"
            )

    if evidence["evaluation"]:

        if any(
            word in desc
            for word in [
                "a/b",
                "evaluation",
                "metrics"
            ]
        ):
            reasons.append(
                "evaluation and experimentation background"
            )

    if evidence["production_ml"]:

        if any(
            word in desc
            for word in [
                "kubernetes",
                "deployment",
                "production",
                "deployed"
            ]
        ):
            reasons.append(
                "production ML deployment experience"
            )
        else:
            reasons.append(
                "production machine learning experience"
            )

    return (
        "Strong fit because: "
        + ", ".join(reasons)
        + "."
    )