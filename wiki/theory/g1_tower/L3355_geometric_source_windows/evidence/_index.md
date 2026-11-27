---
name: theory/g1_tower/L3355_geometric_source_windows/evidence
desc: "Exact window and periodic identities plus all resolved nonzero pairs in five finite formal words."
tags: []
sources: []
created: 2026-10-27T13:06:38Z
updated: 2026-10-27T13:15:33Z
---

# theory/g1_tower/L3355_geometric_source_windows/evidence

[[theory/g1_tower/L3355_geometric_source_windows/_index|..]]

[[theory/g1_tower/L3355_geometric_source_windows/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3355_geometric_source_windows/evidence/main.py`.
The default driver takes a few seconds. It uses exact integer and rational arithmetic, python-flint through the shared source core, and explicit Checker calls; `--quick` omits only the five large pair audits.

The actual controls are positive seeds 27, 54 and 97 for 3x+1, seed 7 for 5x+1, and seed 17 for 3x-1. They check 90 window vectors, including the nonzero initial source deposit at seed 54, and 9600 periodic-pair identities.

For the formal families the chart bank is Y=2^89. Both pair starts lie below T-600, where T is the complete stored word length; only resolved, nonzero differences are eligible. The reported statistic is floor(log2|x_t-x_u|)-p, with p their exact common-future length.

| sample | T | minimum statistic | one minimizing pair | p |
|---|---:|---:|---|---:|
| coded 1 | 9378 | -24 | 2656, 2900 | 167 |
| coded 2 | 9006 | -8 | 829, 1008 | 111 |
| entropic 1 | 14463 | 4 | 497, 662 | 88 |
| entropic 2 | 14420 | 1 | 978, 1163 | 105 |
| entropic 3 | 30477 | 1 | 1317, 1509 | 124 |

The deterministic generators are in `L3356_short_contact_primitive_witness/evidence/util/words.py`, relative to the g1_tower folder. Their stages are instances of
[[theory/g1_tower/L3354_critical_density_h1_sources/_index|the critical formal family]].
The coded sampler uses its displayed integer recurrence; the entropic sampler uses the displayed seeded Python random generator. The n=181 witness is independently retained with its exact full parity prefix, so its replay does not depend on regenerating random choices.

The suffix-array and longest-common-prefix hierarchy examines every split depth. At a merge, every pair across the two components has that depth; the smallest nonzero separation occurs at nearest strict neighbors in value order. Terminal comparisons are skipped before selecting the nearest eligible neighbor. Thirty random small instances and four constant/periodic boundary cases are compared to a quadratic brute-force audit. The minimum statistic is checked even when minimizing pairs are not unique.

The driver reads no cached success output. These finite passes do not assert that an infinite word passes all pair tests, and the tested periodic comparisons are not a further independent layer.
