---
name: theory/g0_cycles/L2990_dyadic_rounding_cycle_rigidity
desc: "Dyadic floor and ceiling transforms with an exponent coboundary produce no strict nontrivial ordinary unit target."
tags: []
sources: []
id: L2990
statement: >-
  Let x_i and y_i be positive ordinary odd unit cycles of the same length K, with exponents a_i,b_i>=1. Suppose integer scales T_i give alpha_i=2^T_i, x_i=alpha_i*y_i+beta_i, and b_i=a_i+T_(i+1)-T_i. If at every phase y_i is the floor, the ceiling, or the least odd integer at least x_i/alpha_i, using one fixed rounding convention, then the floor case has every T_i=0. In either ceiling case, every T_i=0 or both source and target are identically one. The exponent-coboundary hypothesis is essential to the stated class; arbitrary phase-dependent or word-changing transformations are not covered.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:06:04Z
---

# theory/g0_cycles/L2990_dyadic_rounding_cycle_rigidity

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2990_dyadic_rounding_cycle_rigidity/_proof|_proof]]: Dyadic floor and ceiling transforms with an exponent coboundary produce no strict nontrivial ordinary unit target.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) supplies
the stated implication. No independent examination or resolution of the
full positive-cycle target is asserted.

**Conventions.** A unit odd row is \(2^{a_i}x_{i+1}=3x_i+1\), with
\(a_i\ge1\). Shortcut phases also include the intervening divisions by two.
Ordinary labels are integers. All phases and both cyclic seams belong to
the same source.

## How to verify

Read the proof and run, from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/evidence/_index|The evidence owner states the exact finite coverage and inputs]].
The finite replay tests the formulas and controls; the written argument
supplies the universal deduction.

## Roadmap

The stated implication has no open mathematical obligation at author
standing. [[research/g0_cycles/cyclic_lag_minors/residue_circuit_selection/_index|The closed-source selection sketch]] retains the exact gap to L526.
