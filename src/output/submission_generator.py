import pandas as pd

from src.ranking.final_scorer import final_score
from src.features.explainability import generate_reason


def generate_submission(
    candidates,
    jd_features,
    jd_intent,
    top_k=100
):
    rows = []

    for candidate in candidates:

        score = final_score(
            candidate,
            jd_features,
            jd_intent
        )

        reason = generate_reason(
            candidate
        )

        rows.append({
            "candidate_id": candidate["candidate_id"],
            "title": candidate["profile"]["current_title"],
            "experience": candidate["profile"]["years_of_experience"],
            "country": candidate["profile"]["country"],
            "score": score,
            "reason": reason
        })

    df = pd.DataFrame(rows)

    df = df.sort_values(
        by=["score", "candidate_id"],
        ascending=[False, True]
    )

    df["rank"] = range(
        1,
        len(df) + 1
    )

    df = df[[
        "rank",
        "candidate_id",
        "title",
        "experience",
        "country",
        "score",
        "reason"
    ]]

    return df.head(top_k)