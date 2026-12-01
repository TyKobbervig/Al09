from hashlib import sha256

from app_runner import run
from resource_data import PROFILE, WEIGHTS, LIMIT
from resource_support import (
    tags_for,
    validate_weights,
    require_limit,
    canonical_bytes,
)

STAGE = 3


def shared_count(left, right):
    """Return the count of distinct shared tags."""
    return len(set(left) & set(right))


def jaccard(left, right):
    """Return Jaccard similarity."""
    left = set(left)
    right = set(right)

    union = left | right

    if not union:
        return 0

    return len(left & right) / len(union)


def weighted_similarity(tags, profile, weights):
    """Return weighted similarity information."""
    validate_weights(weights)

    tags = set(tags)
    profile = set(profile)

    union = tags | profile

    contributions = {}

    for tag in tags & profile:
        contributions[tag] = weights.get(tag, 1)

    union_weight = 0

    for tag in union:
        union_weight += weights.get(tag, 1)

    if union_weight == 0:
        return 0, contributions, union_weight

    score = sum(contributions.values()) / union_weight

    return score, contributions, union_weight


def rank_resources(resources, profile, weights, k):
    """Return the top-k ranked resources."""
    require_limit(k)

    results = []

    for resource in resources:
        tags = tags_for(resource)

        if weights:
            score, contributions, union_weight = (
                weighted_similarity(
                    tags,
                    profile,
                    weights,
                )
            )
        else:
            score = jaccard(tags, profile)

            contributions = {
                tag: 1
                for tag in sorted(tags & profile)
            }

            union_weight = len(tags | profile)

        results.append({
            "id": resource["id"],
            "title": resource["title"],
            "url": resource["url"],
            "score": score,
            "matched": sorted(tags & profile),
            "contributions": contributions,
            "union_weight": union_weight,
        })

    results.sort(
        key=lambda item: (-item["score"], item["id"])
    )

    return results[:k]


def catalog_digest(resources):
    """Return SHA-256 digest of the canonical catalog."""
    data = canonical_bytes(resources)

    return sha256(data).hexdigest()


def main():
    run(
        STAGE,
        shared_count,
        jaccard,
        rank_resources,
        catalog_digest,
    )


if __name__ == "__main__":
    main()