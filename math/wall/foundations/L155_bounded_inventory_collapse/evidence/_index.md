---
name: wall/foundations/L155_bounded_inventory_collapse/evidence
desc: |
  Machine evidence for L155: exact reproduction of the witness
  family (100)^j (10)^j to j = 40 (word validity, closed-form fixed
  point, valuation 2j + 1, realizability, inventory blow-up, the
  bounded orbit 1 -> 4 -> 2 arriving at depth 2j + 1), the pinned
  B = 200 necessity contrast, and the corrected floor with read-out
  determinism on the full bounded-inventory germ grid.
tags: []
sources: []
created: 2026-07-23T20:55:27Z
updated: 2026-07-23T20:55:27Z
---

# wall/foundations/L155_bounded_inventory_collapse/evidence

[[wall/foundations/L155_bounded_inventory_collapse/_index|..]]

[[wall/foundations/L155_bounded_inventory_collapse/evidence/main.py|main.py]]:
Exact-Fraction verification of the witness family at j = 1..40 (golden-mean
words, closed-form fixed points, realizability, v_2(x_j - 1) = 2j + 1, the
2^{2j+1} inventory growth), the necessity pin against the concrete bound B =
200, and the corrected floor with read-out determinism over the full
bounded-inventory germ grid against the 27-orbit and 15099's first 60 values.
`--quick` ~0.2 s, full ~1.5 s.

***

`main.py` (exact integer/Fraction arithmetic on the shared tools
harness, deterministic, exit 0 = green; `--quick` ~0.2 s, full
~1.7 s) checks, in order: the necessity witness family exactly at
j = 1..40 (quick: 1..20) -- each word (100)^j (10)^j is golden-mean
and expanding, its fixed point x_j is recomputed in closed form with
v_2(x_j - 1) = 2j + 1, the bounded orbit 1 -> 4 -> 2 realizes
arrival depth 2j + 1 at x_j while values stay <= 4, and the
inventory q_j + |r_j| >= 2^{2j+1} blows up; the necessity contrast
pinned at B = 200 (wherever the sequence-level floor (2^d - B)/B
would exclude the realized orbit value 1 -- from j = 5 the floor
exceeds 9 -- the family inventory already exceeds B, so it is the
hypothesis, not the floor, that fails); and the
corrected floor n >= (2^d - B)/B with read-out determinism
d = v_2(q n - r) at every arrival of the test orbits against the
full bounded-inventory germ grid (B = 60 quick, 200 full).
