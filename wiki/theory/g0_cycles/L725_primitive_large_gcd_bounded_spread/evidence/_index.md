---
name: theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/evidence
desc: |
  Dispatcher to exact checks of the decorated words, their original
  numerators and gcds, primitivity, spread, and rational denominator.
tags: []
sources: []
created: 2026-10-20T19:32:10Z
updated: 2026-10-20T19:32:10Z
---

# theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/evidence

[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/_index|..]]

[[theory/g0_cycles/L725_primitive_large_gcd_bounded_spread/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python evidence/main.py` from the claim directory
in the repository's prepared Python environment. The entry point
dispatches to the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/ideal_relation/evidence/_index|canonical
ideal-relation battery]], where its exact finite coverage and runtime
are documented. It adds no mathematical check and preserves failure status.

For this claim, the battery rebuilds the six words with
\((p,q)=(8,9),(9,10),(11,12),(15,16),(19,20),(31,32)\).
It verifies the literal original numerator and gcd, the geometric quotient,
primitivity, spread 1, the original denominator bound, and strict
nonintegrality. The construction has no external data dependency.
The proof, rather than this finite sample, supplies the all-\(n\) statement
and the relation-determinant lower bound.
