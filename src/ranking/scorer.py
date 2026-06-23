from src.features.credibility import credibility_score
from src.features.career_evidence import career_evidence_score
from src.features.hireability import hireability_score


def final_score(candidate):

    credibility = credibility_score(candidate)

    career = career_evidence_score(candidate)

    hireability = hireability_score(
        candidate["redrob_signals"]
    )

    score = (
        0.40 * credibility
        + 0.35 * career * 10
        + 0.25 * hireability
    )

    return round(score, 2)