---
name: theory/models_computation/growing_burst_arithmetic/L8189_constant_eight_weighted_kernel_bound
title: "L8189: A constant-eight weighted kernel bound"
desc: "A constant-eight weighted kernel bound."
tags: []
sources: []
id: "L8189"
statement: "For every integer m>=2 and binary word epsilon_0,...,epsilon_(2m-2) with nonzero Hankel determinant det(epsilon_(i+j))_(i,j<m), realized by one positive odd Collatz original with complete paired bursts (3,1),(2,1) for digit zero and (2,1),(3,1) for digit one, put t=floor(2m/3), n=2m-t-1, rho=243/128 and M_(h,i)=epsilon_(h+i) for 0<=h<t, 0<=i<=n. There exists a finite family of integer vectors spanning ker_Q M with max_c sum_i |c_i|rho^i <= 8rho^n."
status: "refuted"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T05:12:07Z
---

# L8189: A constant-eight weighted kernel bound

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8189_constant_eight_weighted_kernel_bound/_refutation|_refutation]]: Exact author argument with its finite hypotheses and remaining source-height gap.

***

For every integer m>=2 and binary word epsilon_0,...,epsilon_(2m-2) with nonzero Hankel determinant det(epsilon_(i+j))_(i,j<m), realized by one positive odd Collatz original with complete paired bursts (3,1),(2,1) for digit zero and (2,1),(3,1) for digit one, put t=floor(2m/3), n=2m-t-1, rho=243/128 and M_(h,i)=epsilon_(h+i) for 0<=h<t, 0<=i<=n. There exists a finite family of integer vectors spanning ker_Q M with max_c sum_i |c_i|rho^i <= 8rho^n.

This is author-recorded, tier 0. No independent review or formal verification
is asserted. The [complete argument](_refutation.md) fixes every finite
hypothesis and the limits of the conclusion.

The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/_index|shared exact evidence]] reconstructs the
native witnesses, full integer relations and original coefficients. From
the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/evidence/main.py
```

## Roadmap

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/weighted_kernels|Weighted kernel selection]] gives the
consumer, the attempted constructions and the missing cofinal estimate.
Neither this claim nor the finite computations exclude all divergent
Collatz orbits.
