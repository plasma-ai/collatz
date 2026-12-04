---
name: theory/models_computation/moving_height_blocks/L12160_terminal_class_unit_domination
desc: |
  L12160: Unit native/reference pairing in a fixed terminal class.
tags: []
sources: []
id: L12160
statement: |
  For every h>=2, set ell=ceil(3(h-1)/8). Fix a terminal word with
  d ones and a total count k with 0<=k-1-d<=h-1-ell. Let
  N=binom(h-1-ell,k-1-d). The actual two-block homogeneous sum on
  the native forced-odd height-h class, killed below x_ref=2^h*z/3^k,
  is at most N times the uniform average of the same observable over
  the 3^(k-d) endpoints z in [3^k,2*3^k) satisfying the terminal
  congruence. All conventions are given in the refutation.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T06:22:23Z
---

# theory/models_computation/moving_height_blocks/L12160_terminal_class_unit_domination

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12160_terminal_class_unit_domination/_refutation|_refutation]]: Exact argument and scoped mathematical limitations.

***

**Standing.** Author-recorded, tier 0. The [refutation](_refutation.md)
states the exact scope and limitations. No independent review or formal
verification is claimed. This is not a proof or refutation of Collatz,
D16, HIGH, OH, CORE2, AW or the high-height relative continuation.

**Evidence.** The [[research/moving_height_block_potential/source_carry_phase/evidence/_index|shared construction evidence]]
recomputes the finite certificates using exact integers and rational or
radical bounds. Run its `main.py --phase terminal` from the
repository root with `uv run --no-sync python`. Unbounded conclusions
follow from the written proof, not from the finite cases.

## Roadmap

The [[research/moving_height_block_potential/source_carry_phase/_index|source/carry construction]] identifies the
remaining signed population estimate and the original-source guards it
must retain. The target's global descent gap remains open.
