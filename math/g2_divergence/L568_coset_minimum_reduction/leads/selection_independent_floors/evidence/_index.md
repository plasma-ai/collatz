---
name: g2_divergence/L568_coset_minimum_reduction/leads/selection_independent_floors/evidence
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
updated: 2026-07-31T17:21:34Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/selection_independent_floors/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/selection_independent_floors/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/selection_independent_floors/evidence/main.py|main.py]]: Entry point: runs the exact slab/floor driver and its
separate verifier from util/ into a temporary directory (no outputs
are committed) and exits 0 only if the recorded figures reproduce --
the slab histogram (176 at slab 0, exactly 28/1705 at every slab
9..60), the replica floor (1689 bits), the 2|Lambda| supply cap for
s >= 2, the exact integer ceilings 3,303,690 at (46,29) and
20,173,760,239,158,637 at (84,53), the two-exponent scales 21,343.7
and 2.60358e9 bits, and the conservativity of the coarse sqrt(1.52 P)
form against log2(3).  util/ carries the driver (driver.py) and the
independent 10-check verifier (verify.py).

***

The two-floor battery: one exact driver and one independent
verifier, run together by main.py into a temporary directory and
exiting 0 only when the slab census, the replica floor, the supply
cap, and the rational cardinality floors with their two-exponent
scales all reproduce. No outputs are committed; the figures
regenerate on demand.
