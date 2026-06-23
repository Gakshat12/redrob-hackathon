def extract_candidate_features(candidate):

    profile = candidate["profile"]
    signals = candidate["redrob_signals"]
    skills = candidate["skills"]

    total_endorsements = sum(
        skill["endorsements"]
        for skill in skills
    )

    avg_duration = (
        sum(skill["duration_months"] for skill in skills)
        / len(skills)
        if skills else 0
    )

    return {
        "candidate_id": candidate["candidate_id"],
        "title": profile["current_title"],
        "experience": profile["years_of_experience"],
        "country": profile["country"],
        "skill_count": len(skills),
        "total_endorsements": total_endorsements,
        "avg_skill_duration": round(avg_duration, 2),
        "github_score": signals["github_activity_score"],
        "response_rate": signals["recruiter_response_rate"],
        "notice_period": signals["notice_period_days"]
    }