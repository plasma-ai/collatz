---
name: theory/g0_cycles/L2988_residue_circuit_affine_selector
desc: "Balanced two-prime residue circuits give paid affine exclusion criteria with exact packing, content and local-lift costs."
tags: []
sources: []
id: L2988
statement: >-
  Fix actual shortcut phases of one ordinary unit source, precisions h,t>=0, and an independently justified root interval I=[l,H]. Join each phase residue modulo 2^h to its residue modulo 3^t, computed from its full future and past windows. Every integer edge circulation gives an integer label form F divisible by M=2^h*3^t. If its actual affine row is F(X)=(aX+b)/d, d=2^u*3^v, then a bound max(|al+b|,|aH+b|)<dM and nonvanishing on every integer X in I exclude the source. Fundamental-cycle pairs in a common endpoint unit square give such bounds, and three noncollinear affine candidates in one square exclude without a separate root test. Dividing g=gcd(a,b)>0 leaves the exact modulus N=dM/gcd(g,dM) for G=(aX+b)/g. For a complete local window [L,R] with L<=0<=R, the integer roots realizing its prescribed row parities at L,...,R-1 form one class r modulo Q=2^R*3^s, where s counts past odd rows; every supported form satisfies F(r+Qk)/M=uk+v with integers u,v. No uniform source-selection assertion is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:06:04Z
---

# theory/g0_cycles/L2988_residue_circuit_affine_selector

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2988_residue_circuit_affine_selector/_proof|_proof]]: Balanced two-prime residue circuits give paid affine exclusion criteria with exact packing, content and local-lift costs.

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
