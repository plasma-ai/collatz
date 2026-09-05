---
name: theory/g2_divergence/b1/L190_b_floor_theta3/evidence/verify
desc: |
  Second-route check for L190 from the fresh-context adversarial
  round: an independent high-precision enclosure of the irrational
  Step-F value certifying c_3's tightness (relative gap 1.94e-17; a
  1-ulp bump overshoots), exact crossover points by binary search
  on the D = 1280 comparison (both inside the claimed brackets),
  the vacuity boundary (the floor demand crosses 1 only at
  x/m' ~ 5.6e7), and a 50-root sparse fertile battery. Exit 0 = all
  attacks survived.
tags: []
sources: []
created: 2026-07-24T02:19:14Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b1/L190_b_floor_theta3/evidence/verify

[[theory/g2_divergence/b1/L190_b_floor_theta3/evidence/_index|..]]

[[theory/g2_divergence/b1/L190_b_floor_theta3/evidence/verify/main.py|main.py]]: ...

***

**Provenance.** `main.py` was written by the fresh-context verifier
of the synmint-zeta band during L190's adversarial verification
round and delivered as a self-contained script. One committer
addition, declared: a `--quick` gate that runs the sparse-root
battery in a reduced box (m odd <= 29 to x = 2^12; the full box is
m odd <= 99 to x = 2^14). Everything else is verbatim.

**What it closes.** The primary evidence's floor battery never binds
at tested scales (the demand crosses 1 only at x/m' ~ 5.6e7); the
vacuity-boundary leg certifies that threshold two-sided, and the c_3
tightness enclosure explains WHY the provenance identity is
boundary-exact rather than merely observing that it is. The
crossover points are located exactly by an independent route.

**Runtime.** ~26 s full, ~4.5 s --quick (the sparse-root battery
dominates).
