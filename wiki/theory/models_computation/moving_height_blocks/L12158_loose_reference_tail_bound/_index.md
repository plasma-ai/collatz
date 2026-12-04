---
name: theory/models_computation/moving_height_blocks/L12158_loose_reference_tail_bound
desc: |
  L12158: Loose reference domination of the absolute block tail.
tags: []
sources: []
id: L12158
statement: |
  For every integer h>=71, the loose reference R_loose_32(h) defined
  from z in [3^k,2*3^k), weight binom(h-1,k-1)/3^k, actual subsequent
  blocks and frozen absorption in the refutation satisfies
  R_loose_32(h)<=2^(h-1)*((7/3)*(29/30)^h)^32.
  Only its first boundary is required to exceed the original proxy
  x_ref=2^h*z/3^k.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T06:22:23Z
---

# theory/models_computation/moving_height_blocks/L12158_loose_reference_tail_bound

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12158_loose_reference_tail_bound/_refutation|_refutation]]: Exact argument and scoped mathematical limitations.

***

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md)
states the exact scope and limitations. No independent review or formal
verification is claimed. This is not a proof or refutation of Collatz,
D16, HIGH, OH, CORE2, AW or the high-height relative continuation.

**Evidence.** The [[research/moving_height_block_potential/source_carry_phase/evidence/_index|shared construction evidence]]
recomputes the finite certificates using exact integers and rational or
radical bounds. Run its `main.py --phase tail` from the
repository root with `uv run --no-sync python`. Unbounded conclusions
follow from the written proof, not from the finite cases.

## Roadmap

The [[research/moving_height_block_potential/source_carry_phase/_index|source/carry construction]] identifies the
remaining signed population estimate and the original-source guards it
must retain. The target's global descent gap remains open.
