---
name: g2_divergence/b1/L191_b_floor_theta4/evidence/verify
desc: |
  Second-route check for L191 from the fresh-context adversarial
  round: an independent enclosure of the Step-F value K4 certifying
  c_4's tightness (relative gap ~6.5e-14; a 1-ulp bump overshoots,
  the provenance pin boundary-exact), exact crossover points by
  binary search on the D = 1280 comparison (both inside the claimed
  brackets), and the vacuity boundary (the c_4 demand crosses 1
  only at t ~ 4.9e18). Exit 0 = all attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-07-24T02:19:14Z
---

# g2_divergence/b1/L191_b_floor_theta4/evidence/verify

[[g2_divergence/b1/L191_b_floor_theta4/evidence/_index|..]]

[[g2_divergence/b1/L191_b_floor_theta4/evidence/verify/main.py|main.py]]:
Certifies c_4's tightness by an independent integer-root enclosure of
K4 (the filed constant sits just below, boundary-exact), locates both
crossover points of the D = 1280 comparison by its own exact
bisection on 10^128-scale integers instead of consuming the pinned
brackets, and pins the vacuity boundary where the c_4 demand
crosses one. The committer's --quick gate verifies the crossover
brackets by endpoint sign-flip instead of full bisection.

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the synmint-zeta band during L191's adversarial verification
round and delivered as a self-contained script (a code family shared
with L190's second route — the floor pair was verified together).
One committer addition, declared: a `--quick` gate that verifies the
crossover brackets by endpoint sign-flip instead of full bisection
(the full run pins t* exactly on 10^128-scale integers). Everything
else is verbatim.

**What it closes.** The primary evidence's crossover brackets are
consumed as pinned constants; this route locates both crossover
points exactly by an independent bisection, certifies c_4's
tightness by enclosure (explaining the boundary-exact mutant
behavior), and pins the vacuity boundary the battery never reaches.

**Runtime.** ~40 s full (the exact bisections dominate), <1 s
--quick.
