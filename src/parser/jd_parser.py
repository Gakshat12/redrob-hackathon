import re


CORE_CONCEPTS = {
    "retrieval": ["retrieval"],
    "ranking": ["ranking"],
    "recommendation": [
        "recommendation",
        "recommendation systems"
    ],
    "embeddings": [
        "embedding",
        "embeddings"
    ],
    "llm": [
        "llm",
        "llms"
    ],
    "fine_tuning": [
        "fine-tuning",
        "finetuning"
    ],
    "evaluation": [
        "evaluation"
    ],
    "ab_testing": [
        "a/b testing",
        "ab testing"
    ],
    "search": [
        "search"
    ],
    "matching": [
        "matching"
    ]
}

def extract_jd_features(jd_text):

    text = jd_text.lower()

    found_concepts = []

    for concept in CORE_CONCEPTS:
        if concept in text:
            found_concepts.append(concept)

    # Experience extraction
    experience_match = re.search(
        r'(\d+)\s*[–-]\s*(\d+)\s*years',
        text
    )

    min_exp = None
    max_exp = None

    if experience_match:
        min_exp = int(experience_match.group(1))
        max_exp = int(experience_match.group(2))

    return {
        "concepts": found_concepts,
        "min_experience": min_exp,
        "max_experience": max_exp
    }