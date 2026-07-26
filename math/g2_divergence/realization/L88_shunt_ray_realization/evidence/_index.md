---
name: g2_divergence/realization/L88_shunt_ray_realization/evidence
desc: |
  Machine evidence for L88: the level-1 lift degeneration, the
  structural axioms of Definition R1 node by node on the generated
  shunt-ray model, the cap at every event size <= 2^40 with exact
  maxima of n(x)/x (6/31 and 9/34), integer sufficient forms of both
  Theta((log x)^2) bounds, the crossover, the (viii)-violation
  witnesses, and negation equivariance. Exact arithmetic; ~0.1 s
  quick, ~0.3 s full.
tags: []
sources: []
created: 2026-07-23T21:03:59Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/realization/L88_shunt_ray_realization/evidence

[[g2_divergence/realization/L88_shunt_ray_realization/_index|..]]

[[g2_divergence/realization/L88_shunt_ray_realization/evidence/main.py|main.py]]:
Exact-arithmetic verification of the level-1 lift degeneration, the R1 axioms
on the generated models to spine depth 60, the event cap with exact maxima 6/31
and 9/34, the integer count bounds and crossover, the (viii)-violation
witnesses, and negation equivariance.

[[g2_divergence/realization/L88_shunt_ray_realization/evidence/verify/_index|verify/]]:
Second-route check for L88, preserved from the fresh-context adversarial
verification round: a fully independent census to 2^45 with the closed-form n(x)
cross-checked at every event both signs, independent reproduction of the 399/418
pins at 2^40, count-bound stress, an exhaustive class-0 gap sweep to 2^30 (all
sub-3 gaps exactly the x1/x2 dyadic multiples of the forced collisions), and max
n(x)/x by a different traversal. Exit 0 = all attacks survived.

***

`main.py` (exact integer/Fraction arithmetic, deterministic, exit 0 =
green; `--quick` ~0.1 s, full ~0.3 s) checks, in order: the level-1
lift degeneration; the structural axioms (E)/(O)/(F)/(A) on the
generated model to spine depth 60 (30 quick), both signs; the cap (C)
at every event size <= 2^40 (2^24 quick) with the exact maxima of
n(x)/x -- 6/31 at x = 31/3 (+1), 9/34 at x = 34/3 (-1) -- and the
event counts 399/418 at the full bound; the integer sufficient forms
of both count bounds; the crossover (m+2)^2 <= 2^m with its induction
step; the (viii)-violation identities and concrete witnesses; and the
negation equivariance of the transition data.
