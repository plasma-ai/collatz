---
name: theory/models_computation/L10960_correlated_collision_moments/evidence
title: "Exact evidence"
desc: "Finite domains, exact arithmetic and replay limits."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# Exact evidence

[[theory/models_computation/L10960_correlated_collision_moments/_index|..]]

[[theory/models_computation/L10960_correlated_collision_moments/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10960_correlated_collision_moments/evidence/main.py
```

The first helper enumerates complete literal collision families through t=16. The 36-dimensional moment operator is reconstructed, its characteristic polynomials and exact dominant coefficients are checked, and its recurrence is compared with fresh enumeration and continued through t=40. The 108-dimensional operator is independently reconstructed with all carries and source residues, its diagonal stochastic classes and aperiodicity checked, and its rational projection and dominant coefficients verified. Independent enumeration checks every accepted source through t=12; its recurrence continues through t=30. These exact finite operators, together with the spectral argument in the proof, justify only the two stated asymptotics.

Runtime is approximately ten seconds. The repository's existing Python
environment supplies the dependencies; no optimizer or network access is
needed. Python integers, object-integer NumPy arrays, FLINT integers and
rationals, and SymPy exact arithmetic are used where applicable. No floating
value supplies a theorem check. `--quick` has the same full finite coverage.
Explicit failures and the shared Checker retain nonzero exits under
`python -O`. Inputs resolve relative to their scripts. Disposable reports
go only to ignored `output/`; cached success is never an input.

These are author checks, not an independent examination. They do not prove
an infinite structural theorem or the Collatz conjecture. Infinite claims
rest on the owning proof and its stated dependencies.
