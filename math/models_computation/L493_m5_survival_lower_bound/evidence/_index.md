---
name: models_computation/L493_m5_survival_lower_bound/evidence
desc: |
  Machine evidence for L493: the full certificate recomputed from
  the definitions -- DP to k0 = 600 with the exact death ledger, the
  weight laws at c = 17/13, the census (I3, the nu_5 floor identity,
  the 13-per-30-window law), the tail assembly with the gate
  D < f(600), exact c5, the block-bound spot check, and two mutation
  legs. Exact integer and Fraction arithmetic; quick ~0.6 s, full
  ~0.6 s.
tags: []
sources: []
created: 2026-07-23T16:43:53Z
updated: 2026-07-23T18:14:48Z
---

# models_computation/L493_m5_survival_lower_bound/evidence

[[models_computation/L493_m5_survival_lower_bound/_index|..]]

[[models_computation/L493_m5_survival_lower_bound/evidence/main.py|main.py]]:
Exact verifier (exit 0 = green, ~0.6 s both modes): recomputes the whole
certificate from the definitions -- the DP to k0 = 600 with the death
ledger exact at every level, the weight laws at c = 17/13, the census
(2^30 < 5^13, the two-sided nu_5 floor certificate, the 13-per-30-window
law), the tail assembly with the gate D < f(600) and f(k) >= c5 on the
whole range with c5 printed exactly, the block bound at j0 = 510, and
two mutation legs (a tightened census and a sub-unit weight, both
required to fail). Integer and Fraction arithmetic only.

[[models_computation/L493_m5_survival_lower_bound/evidence/verify/_index|verify/]]:
Second-route check for L493, preserved from the fresh-context adversarial
verification round: an independent closure of the every-k quantifier that never
uses the proof's own tail constant D -- exact f(k) to k = 3000 by its own
g-recursion, then a reciprocal-weight potential with the exact 30-window
contraction 30^30 < 2^30 13^13 17^17 bounding all deeper decay by 2.1e-12. Exit
0 = f(k) >= c5 for every k, margin 2.834e-3 beyond k = 3000.

***

`main.py` (exact integer and Fraction arithmetic, deterministic,
exit 0 = green; `--quick` ~0.6 s, full ~0.6 s; both modes run the
full k0 = 600 pipeline) checks, in order: the death ledger and
monotonicity at every level; the exact weight laws (equality at
non-jumps, the bound at jumps, g_j(0) <= V_j); the census (2^30 <
5^13, the two-sided nu_5 floor certificate, the window law with the
13-per-30 bound); the tail assembly (X < 1, the B recursion, S13, D)
with the gate D < f(600) and f(k) >= c5 on the whole computed range,
printing c5 exactly; the block bound at j0 = 510; and two mutations
(a tightened census must be violated on range; a sub-unit weight
must fail to contract), both required to be detected.
