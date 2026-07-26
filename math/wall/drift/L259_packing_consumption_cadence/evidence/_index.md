---
name: wall/drift/L259_packing_consumption_cadence/evidence
desc: |
  Machine evidence for L259: the schedule base q_0 and e-enclosures
  re-derived and certified, the reciprocal-R and dwell-count
  ledgers at every prefix of long rides (full mode adds a
  2^181-scale anchor), the 6x identity with all four path-cap
  kills at their explicit p*, the band exclusion at M* = 2 and
  every M in [2, 60], the decade comparison with K* = 2, the
  overshoot brackets g(6) > 3 > g(10), and the division-of-labor
  legs.
tags: []
sources: []
created: 2026-07-23T20:40:19Z
updated: 2026-07-23T20:40:19Z
---

# wall/drift/L259_packing_consumption_cadence/evidence

[[wall/drift/L259_packing_consumption_cadence/_index|..]]

[[wall/drift/L259_packing_consumption_cadence/evidence/main.py|main.py]]: Exact
integer/Fraction verifier (one-sided fixed-point sums so every comparison
certifies; ~0.3 s full): q_0 and the e-enclosures re-derived and certified
from the exact series, the reciprocal-R and dwell-count ledgers at every
prefix of the 27 and 703 Syracuse rides (full mode adds the 2^181-scale
anchor), the 6x identity and cover certificate with all four path-cap kills
at their explicit p*, the one-mark-ahead band firing at exactly M* = 2 and
every M in [2, 60] against the two-marks-ahead not-fired sweep, the decade
staircase at K* = 2 with the g(6) > 3 > g(10) brackets, and the
division-of-labor legs.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit
0 = green; `--quick` ~0.1 s, full ~0.3 s) is self-contained: the
schedule (q_0 = 78007953752 asserted from its defining search) and
the decade staircase are re-derived, and the e-enclosures
2718281/10^6 < e < 2719201/10^6 = (1649/1000)^2 are certified
against exact rational series bounds before use. It checks, in
order: the ledger identity sum 1/R_j = 3 (y_p - x_0) at every
prefix of the Syracuse rides of 27 and 703 (full mode adds the
anchor 2^180 * 5 - 1, 140 blocks) with monotone y, distinct values,
the packing cap in lower-enclosure form P_p^6 <= E_LO^3 p, and the
dwell-count ledger at V in {0, 1, 2}; the 6x identity and the
9/10-cover certificate; the path-cap kills asserted at exactly
p* = 2 and 73 (j_0 = 1; full mode adds 225 and 84372 at j_0 = 100)
by certified fixed-point lower sums; the one-mark-ahead band firing
at exactly M* = 2 and every M in [2, 60], the two-marks-ahead
not-fired sweep with the 445/100 vs 326/100 margin brackets; the
decade band firing at exactly K* = 2 with its own two-ahead
not-fired sweep; the per-term 6th-power brackets for
g(6) > 3 > g(10) with the geometric identity behind g; and the
division-of-labor legs (counting kill 10 q_m > 2^{u_m} + 1 at every
mark, the odd-harmonic vs packing-shadow comparison on the p grid,
and the 703 R <= 1 dwell-set exhibit, exactly 12 steps).
