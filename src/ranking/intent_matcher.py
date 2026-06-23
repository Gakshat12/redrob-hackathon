from src.features.evidence_alignment import (
    evidence_alignment
)


def intent_match_score(
    candidate,
    jd_intent
):

    evidence = evidence_alignment(
        candidate
    )

    score = 0

    if (
        jd_intent["needs_retrieval"]
        and evidence["retrieval"]
    ):
        score += 20

    if (
        jd_intent["needs_ranking"]
        and evidence["ranking"]
    ):
        score += 20

    if (
        jd_intent["needs_recommendation"]
        and evidence["recommendation"]
    ):
        score += 20

    if (
        jd_intent["needs_evaluation"]
        and evidence["evaluation"]
    ):
        score += 20

    if (
        jd_intent["needs_production_ml"]
        and evidence["production_ml"]
    ):
        score += 20

    return score