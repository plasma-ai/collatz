---
name: theory/models_computation/moving_height_blocks/L12159_killed_reference_unit_domination
desc: |
  L12159: Unit domination by the fully guarded residue reference.
tags: []
sources: []
id: L12159
statement: |
  For every integer h>=1 and 1<=j<=32, Q_proxy_j(h)<=R_kill_j(h),
  where Q_proxy_j is the homogeneous weighted sum on actual first-word
  representatives, and R_kill_j averages the same literal continuation
  over [3^k,2*3^k) with mass binom(h-1,k-1)/3^k. Both retain the same
  x_ref=2^h*z/3^k at every boundary, with the exact convention in the
  refutation.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T06:22:23Z
---

# theory/models_computation/moving_height_blocks/L12159_killed_reference_unit_domination

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12159_killed_reference_unit_domination/_refutation|_refutation]]: Exact argument and scoped mathematical limitations.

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
