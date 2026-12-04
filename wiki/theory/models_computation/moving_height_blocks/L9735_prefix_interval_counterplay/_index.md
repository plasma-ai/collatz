---
name: theory/models_computation/moving_height_blocks/L9735_prefix_interval_counterplay
desc: |
  L9735: even a linear number of exact initial valuations leaves an infinite expanding play when the remaining carry support is replaced by an interval.
tags: []
sources: []
id: L9735
statement: |
  There exists an infinite strictly increasing sequence of odd positive
  integers y_j with changing heights h_j>=720 whose proposed block
  transfers satisfy the exact original-source affine recurrence, endpoint
  oddness, the integer cap z<=3^t-2, the carry bounds and source reserve
  of L9733, and a genuine initial prefix of floor(h_j/5) native valuations,
  with the residual carry constrained by its exact minimum and maximum.
  The sequence is admitted by this prefix-plus-interval relaxation; no claim
  is made that it is a Collatz orbit. Thus these relaxed guards cannot force
  descent in any fixed number of boundaries.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:24:50Z
---

# theory/models_computation/moving_height_blocks/L9735_prefix_interval_counterplay

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9735_prefix_interval_counterplay/_proof|_proof]]: An invariant expanding region for the exact-prefix and residual-interval relaxation, with all moving-height estimates.

***

**Standing.** Author-recorded, tier 0. The
[_proof.md](_proof.md) gives an invariant region at all heights h>=720.

**Dependency role.**
[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 specifies the carry envelopes, exact transfers, and reserve retained by the relaxation]].

The finite replay begins at x=2^720+2^145-1. Its actual first block
already descends, whereas the sixteen proposed expanding transfers all fail
the complete native carry parser. This is an obstruction to the stated
relaxation, not a refutation of D16 or of potentials retaining full words.

**Evidence.** The
[[theory/models_computation/moving_height_blocks/evidence/_index|shared checker rebuilds every synthetic integer and tests the full parser separately]].

## Roadmap

The relaxed forcing implication is false. The
[[theory/models_computation/moving_height_blocks/L9734_native_valuation_insertion/_index|full native family construction]]
retains information omitted here and is not excluded by this result.
