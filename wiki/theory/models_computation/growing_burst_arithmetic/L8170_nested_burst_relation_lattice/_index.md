---
name: theory/models_computation/growing_burst_arithmetic/L8170_nested_burst_relation_lattice
title: "L8170: The integral relation lattice of nested bursts"
desc: "The integral relation lattice of nested bursts."
tags: []
sources: []
id: "L8170"
statement: "For any r>=2 complete bursts of a positive odd Collatz source, the nested\ncoordinates defined in the proof have a source-bearing bidiagonal relation\nmatrix. If its rows are divided by their gcds rho_i, its row lattice has\nindex I=(product_{j=0}^{r-3}(2^{e_j}-1)) gcd(X,U_0,...,U_{r-2})/(product_i rho_i)\nin the full integral relation lattice. If every intervening e_j belongs to\n{1,2}, then I=1. Under bounded k_j and e_j its non-anchor rows have bounded\ncoefficients, independently of r; its anchor depends only on the original.\nThe coordinate lines are compatible under successive projections. None of\nthese properties asserts that an arbitrary formal label sequence satisfies\nthe native positive-integer conductor conditions."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# L8170: The integral relation lattice of nested bursts

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8170_nested_burst_relation_lattice/_proof|_proof]]: The integral relation lattice of nested bursts; complete author proof and scope.

***

For any r>=2 complete bursts of a positive odd Collatz source, the nested
coordinates defined in the proof have a source-bearing bidiagonal relation
matrix. If its rows are divided by their gcds rho_i, its row lattice has
index I=(product_{j=0}^{r-3}(2^{e_j}-1)) gcd(X,U_0,...,U_{r-2})/(product_i rho_i)
in the full integral relation lattice. If every intervening e_j belongs to
{1,2}, then I=1. Under bounded k_j and e_j its non-anchor rows have bounded
coefficients, independently of r; its anchor depends only on the original.
The coordinate lines are compatible under successive projections. None of
these properties asserts that an arbitrary formal label sequence satisfies
the native positive-integer conductor conditions.

## Standing and verification

The [proof](_proof.md) is complete at author standing, tier 0. No independent
review or formal verification is claimed. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/_index|shared research evidence]] checks exact finite
instances and control cases, not the universal theorem by enumeration.
Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/evidence/main.py
```

## Roadmap

The statement is proved at the stated standing. Its use and limits in the
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/_index|one-source divergence sketch]] are explicit.
No exclusion of every divergent Collatz orbit follows from this claim alone.
