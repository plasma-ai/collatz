---
name: theory/models_computation/growing_burst_arithmetic/L8172_real_completion_product_floor
title: "L8172: The positive completion gap blocks a two-form product"
desc: "The positive completion gap blocks a two-form product."
tags: []
sources: []
id: "L8172"
statement: "For a positive Collatz trajectory let O_t count odd steps before t and\ntheta_t=3^{O_t}/2^t. Suppose theta_t tends to infinity and\nL=lim_t (n_t+1)/theta_t is finite. Then lambda_t=L theta_t-n_t>1 at every\nt. After the first odd step, the product of the infinity forms X-LY,Y and\nthe coordinate forms at two and three, evaluated at (2^t n_t,3^{O_t}),\nis lambda_{t+v_2(n_t)}>1. Thus these forms do not give a small-product\nSubspace Theorem application, even if algebraicity of L is granted."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# L8172: The positive completion gap blocks a two-form product

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8172_real_completion_product_floor/_proof|_proof]]: The positive completion gap blocks a two-form product; complete author proof and scope.

***

For a positive Collatz trajectory let O_t count odd steps before t and
theta_t=3^{O_t}/2^t. Suppose theta_t tends to infinity and
L=lim_t (n_t+1)/theta_t is finite. Then lambda_t=L theta_t-n_t>1 at every
t. After the first odd step, the product of the infinity forms X-LY,Y and
the coordinate forms at two and three, evaluated at (2^t n_t,3^{O_t}),
is lambda_{t+v_2(n_t)}>1. Thus these forms do not give a small-product
Subspace Theorem application, even if algebraicity of L is granted.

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
