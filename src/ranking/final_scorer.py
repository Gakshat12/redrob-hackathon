from src.features.credibility import credibility_score
from src.features.hireability import hireability_score
from src.features.penalties import total_penalty
from src.features.evidence_alignment import alignment_score
from src.features.experience import experience_score

from src.ranking.jd_matcher import jd_match_score
from src.ranking.intent_matcher import intent_match_score


def final_score(
    candidate,
    jd_features,
    jd_intent
):

    credibility = credibility_score(candidate)

    hireability = hireability_score(
        candidate["redrob_signals"]
    )

    alignment = alignment_score(
        candidate
    )

    experience = experience_score(
        candidate
    )

    jd_score = jd_match_score(
        candidate,
        jd_features
    )["score"]

    intent_score = intent_match_score(
        candidate,
        jd_intent
    )

    penalty = total_penalty(
        candidate
    )

    score = (
        0.30 * jd_score
        + 0.25 * intent_score
        + 0.20 * credibility
        + 0.15 * hireability
        + 0.10 * alignment * 10
    )

    score -= penalty

    return round(score, 2)