# AL09: Explainable Resource Ranking and Integrity

## Name

Ty Kobbervig

## Stage 1: Represent and Compare

### Resource Model

Each resource represents a Python learning reference and contains:

- ID
- Title
- URL
- Topic tags

The profile contains the topics:

- queues
- stacks

Similarity is determined by comparing a resource's tags with the profile tags.

### Limitation Observation

The tags represent selected learning topics but do not measure the quality, difficulty, accuracy, completeness, usefulness, popularity, or educational value of a resource. A strong tag match does not automatically mean the resource is the best learning choice.

### Stage 1 Observation

A resource covering both queues and stacks shares more topics with the profile than a resource covering only one. Resources with no matching tags receive a similarity score of zero.

### Small Example Check

A resource tagged with:

- queues
- collections

compared to the profile:

- queues
- stacks

has:

- Shared topics: 1
- Union topics: 3

Jaccard similarity:

1 ÷ 3 = 0.3333

---

## Stage 2: Ranking and Weighted Preferences

### Pair Programming Decision

We followed the assignment rule that resources are sorted by:

1. Descending similarity score
2. Ascending resource ID for exact ties

Input order never determines the final recommendation list.

### Ranking Observation

Using equal weights produced this top-two recommendation list:

1. LR013
2. LR002

LR002 and LR003 tie under ordinary Jaccard scoring. The ascending ID rule selects LR002 before LR003.

### Weighted Recommendation Observation

When queues receive a weight of 4 and all other topics use the default weight of 1, the recommendation list changes to:

1. LR013
2. LR003

This happens because LR003 matches the queues topic, while LR002 only matches stacks. Increasing the importance of queues increases LR003's score and changes the ranking.

### Testing Performed

- Repeated tags counted once
- No-overlap comparison
- Empty inputs
- Missing tags treated as empty
- Equal-weight parity with Jaccard
- k = 0
- k larger than catalog size
- Ranking independent of input order

---

## Stage 3: Integrity and Snapshot Verification

### Digest Observation

The catalog digest uses a SHA-256 hash created from selected metadata:

- Resource ID
- Title
- URL
- Tags

The digest provides a consistent fingerprint for these fields.

### Controlled Metadata Change

When a resource title changes:

- Rankings remain the same
- Recommendation scores remain the same
- Digest value changes

This demonstrates that the metadata fingerprint changed even though recommendation behavior did not.

### Order Independence Observation

Reversing resource order or tag order does not change the digest because the supplied canonical serialization sorts records and tags before creating the fingerprint.

### Limitation Statement

A matching digest only confirms that the selected metadata matches the expected local snapshot. It does not prove:

- Resource quality
- Website authenticity
- Trustworthiness of information
- Current contents of the remote web page

The digest is a consistency check for selected metadata only.

---

## Assistance Used

I used class materials, supplied helper modules, testing, and AI assistance to better understand similarity scoring, weighted recommendations, digest generation, and expected test cases. I reviewed the suggested logic and verified results against the assignment requirements before using them in my final solution.

---

## What I Learned

This project helped me understand how recommendation systems can rank items using similarity measures such as Jaccard similarity and weighted scoring. It also showed how changing preferences can affect recommendations and how cryptographic hash functions can be used to verify that important metadata has not changed unexpectedly.

## Instructor Comments

### Quality Work

- Your baseline and weighted recommendations explain the tie-break rule and show how emphasizing queues changes the shortlist.
- Your stage-three notes correctly distinguish a metadata digest from evidence about a web page's authenticity or quality.
- You disclosed AI assistance and noted that you checked the suggested logic against the assignment requirements.

### Suggested Improvements

- Add expected-result tests for the controlled missing-tag ranking and for unchanged recommendations after the title-only edit; also check invalid weights and the all-zero-weight case.
- Add a brief note identifying _your own contribution_ to the paired work, as well as the pair decision.
