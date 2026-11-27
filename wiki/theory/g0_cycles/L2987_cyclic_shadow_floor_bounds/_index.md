---
name: theory/g0_cycles/L2987_cyclic_shadow_floor_bounds
desc: "Explicit lower and upper heights for rational cyclic shadows cover only their stated ordinary floor premises."
tags: []
sources: []
id: L2987
statement: >-
  For a positive exponent word of length K and sum A with D=2^A-3^K>0, let x_i be its positive rational unit cyclic labels and m their minimum. Put Lambda=A log 2-K log 3, Y=(3^K-2^K)/D and C=1/(3(exp(Lambda/K)-1)). Then every x_i>=Y and m<=C. Thus Y>=1 implies every next-label floor 3x_i+1>=2^a_i, and Y+1>=2^(L+1) implies the displayed ordinary height floor at the start of any L consecutive one-exponents. The strict verified-range premise m>X follows if Y>X; Y>=X alone is insufficient. These implications cover only the specified floors and do not assert ordinary integrality or an exhaustive arithmetic obstruction.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:06:04Z
---

# theory/g0_cycles/L2987_cyclic_shadow_floor_bounds

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2987_cyclic_shadow_floor_bounds/_proof|_proof]]: Explicit lower and upper heights for rational cyclic shadows cover only their stated ordinary floor premises.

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
