---
name: theory/models_computation/growing_burst_arithmetic/L8173_small_twisted_height_full_rank_example
title: "L8173: Two independent small points at one small twisting parameter"
desc: "Two independent small points at one small twisting parameter."
tags: []
sources: []
id: "L8173"
statement: "Over the rationals in dimension two, use coordinate forms at infinity\nand all finite places except two, and forms X+Y,Y at two. Give the latter\nweights -1/2,1/2 and give every other form weight zero. At Q=2 both\n(1,1) and (1,-1) have twisted height 2^{-1/2}<Q^{-1/4}, although their\ndeterminant is -2. Both form determinant invariants are one and the sum\nof local maximum weights is 1/2. Thus a single proper rational subspace\ncannot contain all small points at this Q. This does not contradict a\nfinite-union conclusion."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T16:31:59Z
---

# L8173: Two independent small points at one small twisting parameter

[[theory/models_computation/growing_burst_arithmetic/_index|..]]

[[theory/models_computation/growing_burst_arithmetic/L8173_small_twisted_height_full_rank_example/_proof|_proof]]: Two independent small points at one small twisting parameter; complete author proof and scope.

***

Over the rationals in dimension two, use coordinate forms at infinity
and all finite places except two, and forms X+Y,Y at two. Give the latter
weights -1/2,1/2 and give every other form weight zero. At Q=2 both
(1,1) and (1,-1) have twisted height 2^{-1/2}<Q^{-1/4}, although their
determinant is -2. Both form determinant invariants are one and the sum
of local maximum weights is 1/2. Thus a single proper rational subspace
cannot contain all small points at this Q. This does not contradict a
finite-union conclusion.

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
