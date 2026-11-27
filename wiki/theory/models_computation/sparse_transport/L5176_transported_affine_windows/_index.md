---
name: theory/models_computation/sparse_transport/L5176_transported_affine_windows
title: "L5176: Affine windows bounded by the unchanged source"
desc: "A later affine phase is charged to the same original integer and its actual previous cumulative exponent, with no reset of source height."
tags: []
sources: []
id: L5176
statement: "Let one positive integer Z_0 execute t closed-return macros with k_i>=19, and put K_t=sum_(i=1)^t k_i. If its next 5r+1 macros have centers b_*+di for i=0,...,5r, where r>=1,b_*>=19,d>=1 are integers, set lambda=127/80, D_r=(13r^2-r)/2, V_r=d(21r^2+3r)/2+(b_*+11)(5r+1), and Delta_lambda=V_r-lambda(dD_r+3b_*r). Then log2(Z_0+100)>Delta_lambda-30-(47/80)K_t+11t. In the L5170 entry family with unchanged rank R=2^15v the bound is log2(R)>Delta_lambda-38-(47/80)K_t+11t. The accumulated K_t is retained; no bound on every phase or total occupation is asserted."
status: proved
tier: 0
depends_on: ["L5172", "L5175", "L5170"]
created: 2026-10-27T00:29:33Z
updated: 2026-10-27T00:53:05Z
---

# L5176: Affine windows bounded by the unchanged source

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5176_transported_affine_windows/_proof|_proof]]: A later affine phase is charged to the same original integer and its actual previous cumulative exponent, with no reset of source height.

***

Let one positive integer Z_0 execute t closed-return macros with k_i>=19, and put K_t=sum_(i=1)^t k_i. If its next 5r+1 macros have centers b_*+di for i=0,...,5r, where r>=1,b_*>=19,d>=1 are integers, set lambda=127/80, D_r=(13r^2-r)/2, V_r=d(21r^2+3r)/2+(b_*+11)(5r+1), and Delta_lambda=V_r-lambda(dD_r+3b_*r). Then log2(Z_0+100)>Delta_lambda-30-(47/80)K_t+11t. In the L5170 entry family with unchanged rank R=2^15v the bound is log2(R)>Delta_lambda-38-(47/80)K_t+11t. The accumulated K_t is retained; no bound on every phase or total occupation is asserted.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5172_return_code_seed/_index|L5172 supplies the exact affine recurrence]], [[theory/models_computation/sparse_transport/L5175_affine_return_codes/_index|L5175 supplies the finite affine-prefix integer forms]], and [[theory/models_computation/sparse_transport/L5170_finite_original_return_chains/_index|L5170 supplies the original-rank specialization]].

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
