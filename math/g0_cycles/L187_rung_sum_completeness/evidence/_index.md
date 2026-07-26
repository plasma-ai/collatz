---
name: g0_cycles/L187_rung_sum_completeness/evidence
desc: |
  Machine evidence for L187: exact certified recomputation of the
  log2-3 convergent ladder and the four numeric legs, the sharpness
  witness as an integer identity, and a complete adjacency-aware
  branch-and-bound enumeration of all sub-eps* hits in [1, q_22)
  confirming exactly the 159 admissible pairs, cross-checked against
  a direct scan and a widened-bar mutation.
tags: []
sources: []
created: 2026-07-23T16:45:13Z
updated: 2026-07-23T16:45:13Z
---

# g0_cycles/L187_rung_sum_completeness/evidence

[[g0_cycles/L187_rung_sum_completeness/_index|..]]

[[g0_cycles/L187_rung_sum_completeness/evidence/main.py|main.py]]: Exact
verifier (exit 0 = green, < 1 s quick, ~2 s full): recomputes the log2(3)
convergent ladder through q_23 with certified sign pattern and beta
monotonicity, the eps* = beta_18 + beta_21 threshold with its 15/10/1 stack
identity, the wrap-exclusion bound max E < 1/2, and the 159-pair table with
exact additive margins. The completeness leg is an independent adjacency-aware
branch-and-bound enumeration over Ostrowski digit space returning all sub-eps*
hits in [1, q_22) -- exactly the 159 pairs -- with the sharpness witness
b* = q_21 - q_18 attaining eps* as an integer identity; the enumerator is
cross-checked against a direct scan at a small cap and a widened-bar mutation
that must admit new hits. Integers and Fractions only, no floats.

***

***

Run `python main.py` (--quick for the reduced cross-check scan).
Exact arithmetic only; exit 0 means every check passed.
