---
name: theory/g1_tower/L3197_weighted_kernel_circuits
desc: Support-minimal kernel vectors describe the entire weighted-l1 section and its projected quotient polygon.
tags: []
sources: []
id: L3197
statement: |
  Let A be a real matrix with finitely many columns and nonzero kernel,
  and let all weights w_i be positive. A circuit is a nonzero vector in
  ker A with inclusion-minimal support. The extreme points of
  {p in ker A: sum_i w_i |p_i|<=1} are exactly the two weighted-normalized
  signs of the circuit directions. For every linear map F, the image of
  this ball is the convex hull of the images of those normalized circuits.
  In particular this describes the full carry quotient polygon; images
  of individual circuits need not themselves be extreme after projection.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T20:28:47Z
---

# theory/g1_tower/L3197_weighted_kernel_circuits

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3197_weighted_kernel_circuits/_proof|_proof]]: Support-minimal kernel vectors describe the entire weighted-l1 section and its projected quotient polygon.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
is complete at the stated scope; the finite checks are author evidence,
not an independent verification of the infinite argument.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/_index|integer-carry sketch]] states how this result
changes the remaining primitive-height problem and what it does not prove.

## How to verify

Read the proof and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/evidence/_index|exact finite coverage and controls]].
From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/evidence/main.py
```

## Roadmap

The stated result is complete; no independent review is recorded.
