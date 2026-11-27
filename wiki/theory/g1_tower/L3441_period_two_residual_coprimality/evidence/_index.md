---
name: theory/g1_tower/L3441_period_two_residual_coprimality/evidence
desc: Exact Newton-quotient, Gaussian-binomial, and finite-field Schur-complement checks for periodic residual coprimality.
tags: []
sources: []
created: 2026-10-26T20:35:00Z
updated: 2026-10-26T20:37:58Z
---

# theory/g1_tower/L3441_period_two_residual_coprimality/evidence

[[theory/g1_tower/L3441_period_two_residual_coprimality/_index|..]]

[[theory/g1_tower/L3441_period_two_residual_coprimality/evidence/main.py|main.py]]: ...

***

Run `main.py` with the repository environment from the repository root.
It reconstructs all inputs from the displayed formulas, using exact
rational arithmetic and finite fields through python-flint. The default
takes a few seconds; `--quick` reduces the grids.

The full check compares Newton-normalized determinants through order
8, tests Gaussian-binomial reduction and residual zero conditions at
primes 5,7,11,13,17,19,23,31,41, and checks 444 Schur block cases
over primes 5 through 19 and every nonzero h other than one. The
Schur grid includes k greater than the field characteristic. Both
parities are checked in every case. The quick Schur grid has eight
cases over primes 5 and 7. Integer residual gcds are also checked
through order 25.

These are author checks of finite identities. The all-order theorem
uses the written Newton, Hasse-interpolation, and base-rank argument,
not extrapolation from the checks. No stored success output is read.
