---
name: g2_divergence/div/L327_occupancy_criterion_capacity/evidence
desc: |
  Machine evidence for L327: exhaustive per-block capacity counts
  (coprime-3 odds <= 2^j/3 + 2 and >= 2^j/3 - 2), occupancy within
  capacity on the four reference orbits, the criterion bracket
  split, enemy-profile arithmetic (harmonic and sparse profiles
  within capacity, non-summable), and the localization density
  floor per residue class. Exact integer/Fraction arithmetic;
  exit 0 = green.
tags: []
sources: []
created: 2026-07-23T23:14:52Z
updated: 2026-07-24T04:28:55Z
---

# g2_divergence/div/L327_occupancy_criterion_capacity/evidence

[[g2_divergence/div/L327_occupancy_criterion_capacity/_index|..]]

[[g2_divergence/div/L327_occupancy_criterion_capacity/evidence/main.py|main.py]]:
Exact int/Fraction verifier (no floats, exit 0 = green, ~0.2 s):
exhaustive per-block capacity counts (coprime-3 odds within
2^j/3 +/- 2 for j <= 20), occupancy within capacity on the four
reference orbits with the mod-3 strengthening, the criterion-(a)
bracket split at j0 = 4, enemy-profile arithmetic (the harmonic-rate
profile ceil(2^j/j) and the sparse power-of-2 profile both within
capacity with non-summable partial sums), and the localization
density floor for every residue class with q <= 24.

[[g2_divergence/div/L327_occupancy_criterion_capacity/evidence/verify/_index|verify/]]:
Second-route check for L327 from the fresh-context adversarial round: capacity
+/-2 constants by CLOSED FORM for all j <= 2000 at every alignment, the
localization density floor by closed form for q <= 500 and j in [5, 60] (both
far beyond the primary's enumerated ranges), and an in-vivo sweep of 19,999 full
orbits verifying capacity, the +2 strengthening, and the mod-3 lemma. Exit
0 = all attacks survived.

***

Run `python3 main.py --quick` (or full) from this folder; both modes
cover every check.
