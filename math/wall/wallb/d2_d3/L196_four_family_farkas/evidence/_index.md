---
name: wall/wallb/d2_d3/L196_four_family_farkas/evidence
desc: |
  Machine evidence for L196: vendored evaluator slice re-deriving the
  four family responses on grids to 2^196-2^207, the anchor equality
  refutation, descent cp = 0 exact, the Farkas closure over symbolic
  L3-pairs at five rationals in (0, 1), and the D_{x+2}
  counter-instantiation with j >= 2 re-basing. Exact arithmetic;
  quick = full, < 5 s.
tags: []
sources: []
created: 2026-07-24T02:32:33Z
updated: 2026-07-24T02:32:33Z
---

# wall/wallb/d2_d3/L196_four_family_farkas/evidence

[[wall/wallb/d2_d3/L196_four_family_farkas/_index|..]]

[[wall/wallb/d2_d3/L196_four_family_farkas/evidence/main.py|main.py]]:
Exact verifier (exit 0 = green, < 5 s, --quick identical to full): the
L3 enclosure, the four family response profiles (ANCHOR, JUMP_X1, DESC,
JUMP_X) asserted against their closed forms on grids with members to
2^207 (affineness by vanishing second differences, cp > 0 with the
strictly decreasing equality-refutation bound, DESC's cp = 0 exact),
the Farkas closure over symbolic a + b*L3 pairs at five rationals in
(0, 1) cancelling B1 and B0 exactly, and the U_PRIMARY scope fence --
the family-tuned D_{x+2} read grows at j = 1 and re-bases to a constant
at j = 2. Big-integer power comparisons throughout.

***

main.py (17 checks, exit 0 = green, --quick identical to full,
runtime < 5 s): the four forced rows machine-asserted, the closure
verified over exact a + b*log2(3) pairs, and the scope fence
(D_{x+2} growth at j = 1, constancy at j = 2) asserted.
