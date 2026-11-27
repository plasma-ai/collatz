---
name: theory/models_computation/sparse_transport/L5175_affine_return_codes
title: "L5175: Irrational affine return seeds and finite source bounds"
desc: "Unequal q-binomial Pad\u00e9 degrees exclude affine growing centers and bound the length and clock of a finite affine phase on its own positive integer."
tags: []
sources: []
id: L5175
statement: "For integers b>=19,d>=1 the L5172 seed of k_i=b+d(i-1) is irrational in Q_2. If a positive integer Z_0=Y_0+8 executes L>=6 of these guarded macros, put r=floor((L-1)/5) and Delta_r=(d/10)r^2+(23d/10)r+(b/5+55)r+b+11. Then log2(Z_0+1)>Delta_r-30, L<5sqrt(10(log2(Z_0+1)+30)/d)+6, and the literal macro clock M_L<500(log2(Z_0+1)+30). More precisely, for any lambda>log2(3), every 5r+1 prefix satisfies log2(Z_0+1)>V_r-lambda(dD_r+3br)-30, where D_r=(13r^2-r)/2 and V_r=d(21r^2+3r)/2+(b+11)(5r+1). For the L5170 entry Z_0=3^14v+7, R=2^15v, the first and clock bounds hold with log2(R), Delta_r-38 and 500(log2(R)+38), respectively."
status: proved
tier: 0
depends_on: ["L5172", "L5170"]
created: 2026-10-27T00:29:33Z
updated: 2026-10-27T00:53:05Z
---

# L5175: Irrational affine return seeds and finite source bounds

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5175_affine_return_codes/_proof|_proof]]: Unequal q-binomial Padé degrees exclude affine growing centers and bound the length and clock of a finite affine phase on its own positive integer.

***

For integers b>=19,d>=1 the L5172 seed of k_i=b+d(i-1) is irrational in Q_2. If a positive integer Z_0=Y_0+8 executes L>=6 of these guarded macros, put r=floor((L-1)/5) and Delta_r=(d/10)r^2+(23d/10)r+(b/5+55)r+b+11. Then log2(Z_0+1)>Delta_r-30, L<5sqrt(10(log2(Z_0+1)+30)/d)+6, and the literal macro clock M_L<500(log2(Z_0+1)+30). More precisely, for any lambda>log2(3), every 5r+1 prefix satisfies log2(Z_0+1)>V_r-lambda(dD_r+3br)-30, where D_r=(13r^2-r)/2 and V_r=d(21r^2+3r)/2+(b+11)(5r+1). For the L5170 entry Z_0=3^14v+7, R=2^15v, the first and clock bounds hold with log2(R), Delta_r-38 and 500(log2(R)+38), respectively.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5172_return_code_seed/_index|L5172 supplies the finite and infinite seed formulas]]. [[theory/models_computation/sparse_transport/L5170_finite_original_return_chains/_index|L5170 supplies the original entry and rank used in the final specialization]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is asserted. The mathematical argument and its exact
scope are retained in that proof. Finite checks are supplied by
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/_index|the return-code evidence]], whose checks do not
establish the universal statements by themselves. From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its use and the
unresolved all-code and occupation estimates are set out in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/return_code_arithmetic|the arithmetic of changing return codes]].
No convergence theorem or all-source occupation bound is claimed here.
