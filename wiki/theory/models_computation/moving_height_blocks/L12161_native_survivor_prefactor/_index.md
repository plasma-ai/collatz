---
name: theory/models_computation/moving_height_blocks/L12161_native_survivor_prefactor
desc: |
  L12161: A square-root prefactor for first-block survivor counts.
tags: []
sources: []
id: L12161
statement: |
  Let N_1(h) count the odd x in [2^h,2^(h+1)) whose first actual
  moving-height accelerated 3x+1 block ends at or above x, with 1
  absorbing. For every integer h>=1, putting p=1/log2(3),
  I=1-H_b(p) and W_0=2^(h-1), one has
  N_1(h)/W_0 < 12*2^(-I*h)/sqrt(h). This is an upper bound only.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T06:22:23Z
---

# theory/models_computation/moving_height_blocks/L12161_native_survivor_prefactor

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12161_native_survivor_prefactor/_proof|_proof]]: Exact argument and scoped mathematical limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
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
