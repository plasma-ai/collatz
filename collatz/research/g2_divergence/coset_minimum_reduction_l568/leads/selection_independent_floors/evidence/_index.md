---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/selection_independent_floors/evidence
desc: |
  One exact driver plus a separate verifier for the two floors: the
  full (19,12) slab census (1705 offsets by 36 labels, slabs 0..60,
  slab 0 = 176, every slab 9..60 exactly 28/1705, first omitted
  replica at 1689 bits, cap 2|Lambda| = 72) and the exact rational
  cardinality floors at (46,29) and (84,53) with the two-exponent
  sqrt scales.
tags: []
sources: []
created: 2026-07-31T17:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/selection_independent_floors/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/selection_independent_floors/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/selection_independent_floors/evidence/main.py|main.py]]: ...

***

The two-floor battery: one exact driver and one independent
verifier, run together by main.py into a temporary directory and
exiting 0 only when the slab census, the replica floor, the supply
cap, and the rational cardinality floors with their two-exponent
scales all reproduce. No outputs are committed; the figures
regenerate on demand.
