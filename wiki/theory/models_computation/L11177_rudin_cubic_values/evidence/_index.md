---
name: theory/models_computation/L11177_rudin_cubic_values/evidence
title: "Exact cubic Rudin determinant certificate"
desc: "The complete integer matrix is checked against 180 contacts, its determinant, row norms, coefficient constant and strict ratio thresholds."
tags: []
sources: []
created: 2026-10-29T09:08:58Z
updated: 2026-10-29T09:08:58Z
---

# Exact cubic Rudin determinant certificate

[[theory/models_computation/L11177_rudin_cubic_values/_index|..]]

[[theory/models_computation/L11177_rudin_cubic_values/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/L11177_rudin_cubic_values/evidence/main.py`.
Replacing `python` by `python -O` retains all checks. The complete check
takes about a second; there is no reduced mode. Dependencies are the
repository Python package and python-flint. No network, private input or
search output is required.

The exact input `assets/basis.json` is an integer15 by15 polynomial
matrix of degree at most12. It was constructed from the saturated kernel
of180 contact equations on195 coefficients and integer lattice reduction.
This construction is provenance, not the evidence: the checker independently
reconstructs the Rudin coefficients and all15 monomial series and checks
every one of the2700 contact equations on the retained matrix. It also
checks its nonzero determinant at1, the row norms, the largest-twelve
product C, and the three strict ratio inequalities and3/2 control failure.
It also reconstructs the full shortcut cycles at3x-1 originals5,17 and
5x+1 originals13,17, and checks that no phase of those periodic tapes
equals the first180 Rudin or complementary Rudin digits for either R or S.

The [proof](../_proof.md) shows why the degree ceiling and contact equations
force the determinant to be c X^180. Its three relation rows have degrees
3,4,4; twelve approximant rows give the full155t-11 denominator exponent.
These infinite deductions are author arguments, not outputs of a finite
census. The evidence checks this one matrix and does not promise a balanced
matrix for arbitrary polynomial degree or order.

All predicates use exact integers. The shared Checker makes rejected
obligations fail under ordinary or optimized Python. No cached success,
per-file digest or external theorem is consulted. No independent
verification tier is asserted.
