---
name: g2_divergence/bx/L98_bx2_ancestry_structure/evidence
desc: |
  Machine evidence for L98: the dichotomy preimage laws exhaustive
  on genuine T and T_minus, ray exactness by forward iteration at
  zero-label roots, the repaired count bound on a sweep of
  zero-label roots with the small-x witness showing the range
  hypothesis is load-bearing, the Ax2 even-tail contraction, the
  odd-step landing law, and the ghost-set facts of the
  satisfiability leg.
tags: []
sources: []
created: 2026-07-23T21:31:23Z
updated: 2026-07-24T01:27:34Z
---

# g2_divergence/bx/L98_bx2_ancestry_structure/evidence

[[g2_divergence/bx/L98_bx2_ancestry_structure/_index|..]]

[[g2_divergence/bx/L98_bx2_ancestry_structure/evidence/main.py|main.py]]:
Exact-integer verifier (deterministic, exit 0 = green, ~0.3 s full /
~0.1 s --quick): the dichotomy preimage laws exhaustive on genuine T
and T_minus, ray exactness by forward classification at zero-label
roots, the repaired zero-branch count bound 2^(c-1)(u - 2) <= x on a
root sweep with the u = 6, x = 1 witness that the range hypothesis is
load-bearing, the Ax2 even-tail contraction, Lemma B's odd-step
landing law both signs, and the ghost-ray growth and log-thinness
facts in integer form.

[[g2_divergence/bx/L98_bx2_ancestry_structure/evidence/verify/_index|verify/]]:
Second-route check for L98, preserved from the fresh-context adversarial
verification round: the zero-branch count bound on a perturbed size gauge
(s(n) = n + (n mod 7), C1 = 16) exercised near tightness, T_minus ray exactness
recomputed by forward classification against the three attractor cycles, and a
reality probe of the unit-label periodic fence at u = 1 in T_minus. Exit 0 = all
checks green.

***

One entry point. `main.py` inverts both maps by a single forward
pass to check the preimage laws exhaustively, decides ancestry by
forward iteration at zero-label roots and compares against the even
ray exactly, checks the repaired count bound in integer form
2^(c-1)(u - 2) <= x on a sweep of zero-label roots (and that the
bound FAILS at u = 6, x = 1 without the range hypothesis), verifies
the even-step contraction and odd-step landing laws, and re-computes
the ghost-ray growth and log-thinness in exact integers. ~0.1 s
quick, ~0.3 s full.
