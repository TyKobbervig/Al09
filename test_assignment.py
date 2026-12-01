from copy import deepcopy

from resource_data import (
    RESOURCES,
    PROFILE,
    WEIGHTS,
)

from main import (
    shared_count,
    jaccard,
    weighted_similarity,
    rank_resources,
    catalog_digest,
)

TEST_STAGE = 3


def test_shared_count():
    assert shared_count(
        {"queues"},
        {"queues", "stacks"}
    ) == 1

    assert shared_count(
        {"queues"},
        {"stacks"}
    ) == 0

    assert shared_count(
        ["queues", "queues"],
        ["queues"]
    ) == 1


def test_jaccard():
    assert jaccard(
        {"queues"},
        {"queues", "stacks"}
    ) == 0.5

    assert jaccard(
        {"queues"},
        {"stacks"}
    ) == 0

    assert jaccard(set(), set()) == 0


def test_weighted_similarity():
    score, contributions, union_weight = (
        weighted_similarity(
            {"queues", "collections"},
            PROFILE,
            WEIGHTS,
        )
    )

    assert contributions["queues"] == 4
    assert union_weight == 6
    assert score == 4 / 6


def test_all_one_weights_matches_jaccard():
    tags = {"queues", "collections"}

    j = jaccard(tags, PROFILE)

    score, contributions, union_weight = (
        weighted_similarity(
            tags,
            PROFILE,
            {
                "queues": 1,
                "stacks": 1,
                "collections": 1,
            },
        )
    )

    assert score == j


def test_baseline_ranking():
    ranked = rank_resources(
        RESOURCES,
        PROFILE,
        {},
        2,
    )

    assert [resource["id"] for resource in ranked] == [
        "LR013",
        "LR002",
    ]


def test_weighted_ranking():
    ranked = rank_resources(
        RESOURCES,
        PROFILE,
        WEIGHTS,
        2,
    )

    assert [resource["id"] for resource in ranked] == [
        "LR013",
        "LR003",
    ]


def test_k_zero():
    ranked = rank_resources(
        RESOURCES,
        PROFILE,
        {},
        0,
    )

    assert ranked == []


def test_large_k():
    ranked = rank_resources(
        RESOURCES,
        PROFILE,
        {},
        99,
    )

    assert len(ranked) == len(RESOURCES)


def test_missing_tags():
    resource = {
        "id": "TEST",
        "title": "Test Resource",
        "url": "https://example.com",
        "tags": None,
    }

    ranked = rank_resources(
        [resource],
        PROFILE,
        {},
        1,
    )

    assert ranked[0]["score"] == 0
    assert ranked[0]["matched"] == []


def test_empty_catalog():
    ranked = rank_resources(
        [],
        PROFILE,
        {},
        5,
    )

    assert ranked == []


def test_catalog_unchanged():
    original = deepcopy(RESOURCES)

    rank_resources(
        RESOURCES,
        PROFILE,
        WEIGHTS,
        2,
    )

    assert original == RESOURCES


def test_digest_consistency():
    digest1 = catalog_digest(RESOURCES)

    reversed_resources = list(reversed(RESOURCES))

    digest2 = catalog_digest(reversed_resources)

    assert digest1 == digest2


def test_digest_changes_when_title_changes():
    modified = deepcopy(RESOURCES)

    modified[0]["title"] += " changed"

    original_digest = catalog_digest(RESOURCES)
    modified_digest = catalog_digest(modified)

    assert original_digest != modified_digest


def test_reverse_tag_order_same_digest():
    modified = deepcopy(RESOURCES)

    for resource in modified:
        if "tags" in resource and resource["tags"] is not None:
            resource["tags"] = list(reversed(resource["tags"]))

    assert (
        catalog_digest(modified)
        == catalog_digest(RESOURCES)
    )


if __name__ == "__main__":
    test_shared_count()
    test_jaccard()
    test_weighted_similarity()
    test_all_one_weights_matches_jaccard()

    test_baseline_ranking()
    test_weighted_ranking()

    test_k_zero()
    test_large_k()

    test_missing_tags()
    test_empty_catalog()

    test_catalog_unchanged()

    test_digest_consistency()
    test_digest_changes_when_title_changes()
    test_reverse_tag_order_same_digest()

    print("All tests passed.")