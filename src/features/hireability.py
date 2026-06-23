def hireability_score(signals):

    score = 0

    # recruiter responsiveness
    score += signals["recruiter_response_rate"] * 30

    # interview reliability
    score += signals["interview_completion_rate"] * 25

    # offer acceptance
    if signals["offer_acceptance_rate"] != -1:
        score += signals["offer_acceptance_rate"] * 20

    # recruiter demand
    score += min(
        signals["saved_by_recruiters_30d"],
        10
    )

    # open to work
    if signals["open_to_work_flag"]:
        score += 10

    # response speed bonus
    response_time = signals.get(
        "avg_response_time_hours",
        -1
    )

    if response_time != -1:

        if response_time <= 24:
            score += 5

        elif response_time <= 72:
            score += 3

        elif response_time <= 168:
            score += 1

    return round(
        min(score, 100),
        2
    )