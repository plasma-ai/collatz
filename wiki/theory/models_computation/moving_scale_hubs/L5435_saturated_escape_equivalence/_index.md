---
name: theory/models_computation/moving_scale_hubs/L5435_saturated_escape_equivalence
title: "Saturated fork mass and complete escape mass"
desc: "A summable root cap preserves fixed-root pressure without imposing a quantitative record rate, but its decay remains equivalent to boundedness."
id: "L5435"
statement: "For dyadic A=2^i define S(A)=sum over odd v<2A of min(omega(v) f_(2A)(v) B_K(v)/2^floor(41i/32),1/(v(v+1))), with W conventions from L5434. Every positive integer orbit is bounded iff S(A) tends to zero, iff liminf S(A)=0. For mu(n)=2^(-2 floor(log_2 n)-1), F(H)=1/H+sum_(n<H)mu(n) f_H(n) at dyadic H decreases to the mu-mass of unbounded starts and S(A)<=2F(2A)."
status: "proved"
tier: 0
depends_on: ["L5434"]
created: "2026-10-27T01:20:00Z"
updated: 2026-10-27T01:22:07Z
---

# Saturated fork mass and complete escape mass

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5435_saturated_escape_equivalence/_proof|_proof]]: A summable root cap preserves fixed-root pressure without imposing a quantitative record rate, but its decay remains equivalent to boundedness.

***

The [[theory/models_computation/moving_scale_hubs/L5434_single_height_fork_floor/_index|fixed-root single-height pressure]]
survives capping each root by a summable mass. This gives an exact finite-graph
reformulation of boundedness, not an asymptotic upper estimate. Unlike a power
upper bound for the uncapped statistic, the equivalence itself imposes no
polynomial record rate.

The complete argument is in [[theory/models_computation/moving_scale_hubs/L5435_saturated_escape_equivalence/_proof|_proof.md]].

## How to verify

The [[research/models_computation/moving_scale_hubs/evidence/_index|shared evidence]] reconstructs the exact finite certificates and counterexamples. From the repository root:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py
~~~

Finite graph checks do not establish an asymptotic upper estimate.

## Roadmap

The argument is author-recorded at tier 0; no independent verification is claimed.
