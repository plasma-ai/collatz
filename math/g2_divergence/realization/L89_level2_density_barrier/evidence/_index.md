---
name: g2_divergence/realization/L89_level2_density_barrier/evidence
desc: |
  Machine evidence for L89: shared-lift steering rigidity (k <= 5,
  both signs), the level-2 availability and lift tables, the 512/341
  drop witness, the exhaustive 27-schedule sweep both signs with the
  sigma* minimizer and its L16 mirror, the entrywise Perron
  certificate T v <= (191/250) v, the exact cap-constant comparison
  against root size 907, M* fragment laws and honest lower-bound
  census, and the bracket decimals by integer powers. Exact
  arithmetic; ~0.2 s quick, ~0.3 s full.
tags: []
sources: []
created: 2026-07-23T21:03:59Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/realization/L89_level2_density_barrier/evidence

[[g2_divergence/realization/L89_level2_density_barrier/_index|..]]

[[g2_divergence/realization/L89_level2_density_barrier/evidence/main.py|main.py]]:
Exact verifier (exit 0 = green, ~0.2 s --quick, ~0.3 s full): shared-lift
steering rigidity for k <= 5 both signs, the level-2 availability and
lift tables with the forced-dead classes, the 512/341 drop witness with
341's true-tree membership and fourth-child position, the exhaustive
27-schedule sweep both signs (sigma* attaining an exact 3-way tie, the
+1 tie set the negation mirror, certified bounds <= 191/250), the
entrywise Perron certificate T v <= (191/250) v, the cap-constant
comparison against root size 907, the M* fragment laws and anchor ray,
the honest lower-bound census, and the bracket decimals by integer
powers. Fractions only, no floats.

[[g2_divergence/realization/L89_level2_density_barrier/evidence/verify/_index|verify/]]:
Second-route check for L89 from the fresh-context adversarial round: a two-sided
Collatz-Wielandt bracket on the live-block restriction (confirming the 191/250
slack), the exact 3-way minimizer-tie structure verified by live-block identity,
strict trace certificates separating the remaining 24 schedules; census_legs.py
is the cleaned companion with the cap-constant, census-margin, deep-rigidity,
and minimum-element-size legs. Exit 0 = all attacks survived.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.2 s, full ~0.3 s) checks, in order: shared-lift
steering rigidity for k = 2..5 both signs; the level-2 availability
and lift tables with the forced-dead classes; the 512/341 drop
witness including 341's true-tree membership and fourth-child
position; the exhaustive 27-schedule sweep both signs (minimizer
sigma*, mirror = N(sigma*), certified bounds <= 191/250); the
entrywise certificate T v <= (191/250) v; the cap-constant comparison
against root size 907; the anchor ray and M* fragment laws; the
honest lower-bound census; and the bracket decimals by exact integer
powers.
