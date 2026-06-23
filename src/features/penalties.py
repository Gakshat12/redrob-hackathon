BAD_TITLE_PATTERNS = [
    "marketing",
    "content writer",
    "hr",
    "sales",
    "accountant",
    "customer support"
]


def title_penalty(candidate):

    title = candidate["profile"]["current_title"].lower()

    for pattern in BAD_TITLE_PATTERNS:

        if pattern in title:
            return 25

    return 0


def inactivity_penalty(candidate):

    signals = candidate["redrob_signals"]

    penalty = 0

    if signals["recruiter_response_rate"] < 0.10:
        penalty += 10

    if signals["interview_completion_rate"] < 0.30:
        penalty += 10

    return penalty


def total_penalty(candidate):

    return (
        title_penalty(candidate)
        +
        inactivity_penalty(candidate)
    )