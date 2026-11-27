---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/alphabet_and_moments/evidence
title: "Exact evidence for binary structure and moments"
desc: "Exact integer kernels, guarded sources, cone certificates and delayed-family checks."
tags: []
sources: []
created: "2026-10-29T01:20:00Z"
updated: 2026-10-29T01:40:10Z
---

# Exact evidence for binary structure and moments

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/alphabet_and_moments/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/alphabet_and_moments/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/alphabet_and_moments/evidence/main.py
```

The full deterministic check uses Python integers, Fraction and python-flint,
with one arithmetic thread. Allow two minutes. Assets contain exact candidate
rows, primitive rays, integer separating functionals and the input words;
the checker reconstructs constraints, source banks, conductors and relevant
ranks. It uses no floating feasibility decision and claims no shortest vector.
The moment files cover21 cases, the cone file25, and the separator file three
guarded prefixes and five actual affine cycles. Delayed-family formulas,
ranks and non-jump conditions are recomputed at the declared finite sizes.
Finite witnesses do not establish an infinite supplier or promote standing.
The proofs of [[theory/models_computation/growing_burst_arithmetic/L8218_ceiling_moment_control/_index|L8218]] and [[theory/models_computation/growing_burst_arithmetic/L8219_binary_nonjump_skew_family/_index|L8219]]
carry the respective infinite statements.
