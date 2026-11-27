---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/evidence
title: Exact evidence for full coefficient norms
desc: |
  Portable reconstruction of actual lifts, aligned squares, original-bank comparisons and the critical H1 counterexample.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:53:10Z
---

# Exact evidence for full coefficient norms

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/evidence/main.py
```

The default reconstructs all inputs and checks original coefficient equations,
literal evaluated polynomials, integer roots, full content, exact primitive
orders, norm inequalities, six complete-block corrections, and thirteen
aligned squares. It also reconstructs the critical word through 383 anchors
and the exact finite-realizer comparisons. Expected runtime is a few minutes;
python-flint uses one thread. All obligations survive `python -O`.

The word formulas and selected domains are exact inputs in the source. The
entry point rebuilds every intermediate in ignored `output/` before consuming
it. It uses the retained `evaluation_fibers` and `signed_values` utilities
through paths resolved from the repository. No private file or saved success
summary is needed. Decimal logarithms are displays only; threshold comparisons
use integer and rational arithmetic.

The helpers retain both the full integer-kernel construction and the literal
witness checker. The kernel generator proves no optimum from LLL reduction.
`critical_word.py` checks the first-tail valuations, primitive gcds, pd
inequalities and word coefficient rule. The infinite H1 theorem and uniform
128 bound are proved on the claim page; the finite sample is not their proof.
The checker also retains the triangular $L=1,M=21$ zero-kernel counterexample,
the doubled residuals of all squares and the signed integer controls.

These are author checks for
[[theory/g1_tower/L3496_full_coefficient_norm/_index|the norm and square theorem]]
and [[theory/g1_tower/L3497_critical_h1_bounded_truncations/_index|the critical word theorem]],
with the finite scope stated in the
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/_index|research argument]].
No independent verification or cofinal H1 supplier is claimed.
