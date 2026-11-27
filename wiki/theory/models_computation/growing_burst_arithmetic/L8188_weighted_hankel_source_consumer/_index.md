---
name: theory/models_computation/growing_burst_arithmetic/L8188_weighted_hankel_source_consumer
title: "L8188: A full weighted Hankel kernel prices its source"
desc: "A full weighted Hankel kernel prices its source."
tags: []
sources: []
id: "L8188"
statement: "Let P=243, Q=128, rho=P/Q, m>=2 and 1<=t<m be integers, and n=2m-t-1. Let epsilon_0,...,epsilon_(2m-2) be binary digits with det(epsilon_(i+j))_(0<=i,j<m) nonzero, and let positive integers y_0,...,y_(2m-1) satisfy Q y_(j+1)=P y_j+115 epsilon_j. Put M_(h,i)=epsilon_(h+i) for 0<=h<t, 0<=i<=n. For any finite family of integer vectors c spanning ker_Q M, set B=max_c sum_(i=0)^n |c_i| rho^i. Then some c has sum_i c_i y_i nonzero, every such evaluation is divisible by Q^t, and y_0+1>Q^t/B."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T05:12:07Z
---

# L8188: A full weighted Hankel kernel prices its source

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8188_weighted_hankel_source_consumer/_proof|_proof]]: Exact author argument with its finite hypotheses and remaining source-height gap.

***

Let P=243, Q=128, rho=P/Q, m>=2 and 1<=t<m be integers, and n=2m-t-1. Let epsilon_0,...,epsilon_(2m-2) be binary digits with det(epsilon_(i+j))_(0<=i,j<m) nonzero, and let positive integers y_0,...,y_(2m-1) satisfy Q y_(j+1)=P y_j+115 epsilon_j. Put M_(h,i)=epsilon_(h+i) for 0<=h<t, 0<=i<=n. For any finite family of integer vectors c spanning ker_Q M, set B=max_c sum_(i=0)^n |c_i| rho^i. Then some c has sum_i c_i y_i nonzero, every such evaluation is divisible by Q^t, and y_0+1>Q^t/B.

This is author-recorded, tier 0. No independent review or formal verification
is asserted. The [complete argument](_proof.md) fixes every finite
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
