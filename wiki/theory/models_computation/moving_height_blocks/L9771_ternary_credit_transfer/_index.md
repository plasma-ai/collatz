---
name: theory/models_computation/moving_height_blocks/L9771_ternary_credit_transfer
desc: |
  L9771: A proper ternary-credit potential with exact original-source and reset-carry transfers.
tags: []
sources: []
id: L9771
statement: |
  For positive odd n let r(n)=v3(n+1) and Phi(n)=n^2/3^r(n). Then Phi(n)>n-1, so every sublevel set is finite. For every odd n>1 outside n=5 modulo 12, Phi(S(n))<Phi(n). For any native prefix from x with length T, valuation A and affine carry C, put D=C+2^A-3^T. Then 2^A(n+1)=3^T(x+1)+D, D>=0 and D_next=3D+2^A(2^a-2). The exact piecewise valuation interface and original-source Phi ratio are those in the proof. If V_D(y) is the minimum Phi price of a positive odd native source reaching y within D edges, then every native t-edge path y to z gives V_(D+t)(z)<=V_D(y).
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:13:20Z
---

# theory/models_computation/moving_height_blocks/L9771_ternary_credit_transfer

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9771_ternary_credit_transfer/_proof|_proof]]: A proper ternary-credit potential with exact original-source and reset-carry transfers.

***

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

## Roadmap

Use [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 for the full affine identity]]. Shift by one to isolate ternary resets, prove properness, and transport an earned price along the actual native tail. The residue cover and its remaining selector are in [[research/moving_height_block_potential/ternary_credit|the ternary-credit sketch]].

The [proof](_proof.md) supplies the argument, including its quantifiers
and limitations. The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence]]
with `--credit-only` checks the exact finite obligations and parameter
examples. Finite panels do not replace the unbounded arguments.
