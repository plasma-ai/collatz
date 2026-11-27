---
name: theory/g2_divergence/L4864_fixed_expanding_phase_budget/evidence
title: "An original-source budget for finitely many expanding phases — evidence"
desc: "Re-runnable exact finite checks, with their mathematical scope and limitations."
tags: []
sources: []
created: 2026-10-27T17:10:00Z
updated: 2026-10-27T17:16:24Z
---

# An original-source budget for finitely many expanding phases — evidence

[[theory/g2_divergence/L4864_fixed_expanding_phase_budget/_index|..]]

[[theory/g2_divergence/L4864_fixed_expanding_phase_budget/evidence/main.py|main.py]]: ...

***

From the repository root, run the command on the claim card. The driver
uses Python integers and fractions, the standard library and `tools.Checker`.
It accepts the common evidence flags; quick and full modes use the same domain.
Expected runtime is under a minute on an ordinary workstation.

The phase-vector checks cover forty exact configurations: multipliers 3 and 5;
word lists (1,110), (110,1), (1,110,1110,110,1), (110,110,1), and
(U_29,110,1); base repeat counts 1,2,5,11, with the jth count increased by
j modulo three. They check ordinary residue realization, positive fixed-point
numerators, divisibility, complete and partial sums, signed form products and
every consecutive grouping. They also check the complete-return identity and
its exact valuations for q=0,...,100, the contracting fixed-point maximum,
the rational exponent inequalities, 243 positive conjugations and an explicit
vanishing grouped coefficient. The 3x-1 cycle 5,7,10 checks the precise failure
of the positive-numerator premise.

All exact inputs are encoded in the local modules. No private input, cached
success or numerical logarithm is used. The checks do not prove the imported
Subspace Theorem, its application to infinitely many tuples, or any effective
constant. Those assertions rest on the written proof at its stated standing.
