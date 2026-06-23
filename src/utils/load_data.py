import json
from tqdm import tqdm


def load_candidates(path):
    candidates = []

    with open(path, "r", encoding="utf-8") as f:
        for line in tqdm(f):
            candidates.append(json.loads(line))

    return candidates