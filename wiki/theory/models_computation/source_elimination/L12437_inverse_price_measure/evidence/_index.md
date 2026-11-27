---
name: theory/models_computation/source_elimination/L12437_inverse_price_measure/evidence
title: "A squared-price bound for inverse ternary cylinders: evidence"
desc: "Exact arithmetic and reproducible witnesses for the stated mathematical scope."
tags: []
sources: []
created: 2026-10-29T20:21:45Z
updated: 2026-10-29T20:24:54Z
---

# A squared-price bound for inverse ternary cylinders: evidence

[[theory/models_computation/source_elimination/L12437_inverse_price_measure/_index|..]]

[[theory/models_computation/source_elimination/L12437_inverse_price_measure/evidence/main.py|main.py]]: ...

***

The proof carries the all-word and all-K quantifiers. `main.py`
independently enumerates every ternary cylinder modulo 3^B for B=5,...,8
and K=2,4,8, with up to B admitted O letters. Pruning uses the best
possible remaining homogeneous contraction, so no clock cap truncates
this finite-cylinder test. At B=8 the three hit proportions are
329/2187, 53/2187 and 1/243. The four complete control cycles are
replayed with their own affine constants and inverse blocks.

The checker uses only exact integers and fractions, the shared harness,
and the declared numerical-completion utility home. Run from the repository
root as on the claim card; runtime is seconds. The controls test the proof's
mechanism, not a stronger ordinary-source conclusion. No cached success
or generated output is read.
