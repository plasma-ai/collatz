---
name: g2_divergence/bx/L97_backward_tree_floor/evidence
desc: |
  Machine evidence for L97: the mod-9 steering tables entry by
  entry (both signs, worst distance exactly 3), the four root
  certificates, the derived binary tree of the proof built exactly
  to depth 12 with all invariants checked, and the x^(1/4) floor
  verified by exact integer comparison on exactly computed ancestor
  sets of all four roots.
tags: []
sources: []
created: 2026-07-23T21:05:10Z
updated: 2026-07-25T00:56:51Z
---

# g2_divergence/bx/L97_backward_tree_floor/evidence

[[g2_divergence/bx/L97_backward_tree_floor/_index|..]]

[[g2_divergence/bx/L97_backward_tree_floor/evidence/main.py|main.py]]:
Exact-integer checks of the mod-9 steering tables entry by entry at both signs,
the root certificates with the three disjoint T_minus cycles, the derived
binary tree to depth 12 for all four roots (steering distances <= 3, 2^d
distinct vertices per level, the size bound, non-periodicity on the data), and
the floor itself -- ancestor counts >= (1/2)(x/s~)^(1/4) in cleared-denominator
integer form on exactly computed ancestor sets. `--quick` ~0.2 s, full ~1 s.

[[g2_divergence/bx/L97_backward_tree_floor/evidence/verify/_index|verify/]]:
Second-route check for L97, preserved from the fresh-context adversarial
verification round: the theorem's full root quantifier verified by a sweep over
ALL 144 unit-label off-cycle roots u0 <= 120, with the floor checked at every
integer x in [s~, 6000] by exact integers on independently computed ancestor
sets, plus the derived tree rebuilt to depth 14. Exit 0 = attack fails to kill.

***

One entry point. `main.py` re-computes the steering tables from the
definitions (never hard-coding the live sets it tests), certifies the
roots, constructs D_0..D_12 for all four applications exactly as in
_proof.md Steps 1-3 (steering distance, branch types, unit labels,
2^d disjoint counts, the 16^d size bound, and return paths without
revisits), and checks the floor as the integer inequality
(2 count)^4 s~ >= x on true ancestor sets decided by forward
iteration. Exact integers throughout; ~0.2 s quick, ~0.4 s full.
