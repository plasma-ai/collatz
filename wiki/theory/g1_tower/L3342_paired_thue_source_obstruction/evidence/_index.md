---
name: theory/g1_tower/L3342_paired_thue_source_obstruction/evidence
desc: |
  Exact finite checks of paired and complementary Thue sources, original-bank series, and doubling identities.
tags: []
sources: []
created: 2026-10-26T16:50:00Z
updated: 2026-10-26T16:44:47Z
---

# theory/g1_tower/L3342_paired_thue_source_obstruction/evidence

[[theory/g1_tower/L3342_paired_thue_source_obstruction/_index|..]]

[[theory/g1_tower/L3342_paired_thue_source_obstruction/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python` on [main.py](main.py) from the repository
root. The default check takes a few seconds and needs no input assets.
It recomputes the two one-step resets, checks their paired and
complementary sources for both multipliers and signs, and compares the
direct bank prefix with its quadratic-series decomposition. It also
checks exact finite doubling decompositions.
For the uniform-truncation continuation it computes the complete
coefficient gcd, exact compatible dyadic value, ordinary norm bound,
and negative margins at the stated cutoff test orders.

These checks cover the formulas and conventions. The infinite
finite-alphabet argument and nonperiodicity proof are mathematical text,
not extrapolations of these finite tests. No bank irrationality,
all-prime content estimate, or positive-integer exclusion is tested.
