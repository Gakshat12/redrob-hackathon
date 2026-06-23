def extract_jd_intent(jd_text):

    text = jd_text.lower()

    return {

        "needs_retrieval":
            "retrieval" in text,

        "needs_ranking":
            "ranking" in text,

        "needs_recommendation":
            "recommendation" in text,

        "needs_evaluation":
            (
                "evaluation" in text
                or "a/b testing" in text
            ),

        "needs_production_ml":
            (
                "production" in text
                or "ship" in text
                or "shipping" in text
            ),

        "prefers_shippers":
            (
                "shipper" in text
                or "shipping" in text
            )
    }