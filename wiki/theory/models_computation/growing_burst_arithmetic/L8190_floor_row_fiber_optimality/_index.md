---
name: theory/models_computation/growing_burst_arithmetic/L8190_floor_row_fiber_optimality
title: "L8190: Floor-row optimality in a congruence fiber"
desc: "Floor-row optimality in a congruence fiber."
tags: []
sources: []
id: "L8190"
statement: "For every pair of integers V>=1 and b>=1, write 2^b=qV+r with 0<=r<V. Among all integer pairs (a,c) satisfying aV+c=2^b, the pair (q,r) minimizes |a|+|c|."
status: "refuted"
tier: 0
depends_on: ["L8187"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T05:12:07Z
---

# L8190: Floor-row optimality in a congruence fiber

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8190_floor_row_fiber_optimality/_refutation|_refutation]]: Exact author argument with its finite hypotheses and remaining source-height gap.

***

For every pair of integers V>=1 and b>=1, write 2^b=qV+r with 0<=r<V. Among all integer pairs (a,c) satisfying aV+c=2^b, the pair (q,r) minimizes |a|+|c|.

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
