---
name: theory/models_computation/moving_height_blocks/L12157_terminal_relaxation_overcount
desc: |
  L12157: Exponential excess in interval-only terminal classes.
tags: []
sources: []
id: L12157
statement: |
  For each integer q>=1 put h=400q+1, k=392q, m=1, ell=150q,
  M=250q and e=242q-1. For the 3x+1 shortcut map, the native height-h
  originals with prefix 1, terminal word 1^ell and odd count k number
  binom(M,e). The interval-congruence relaxation (TG2)-(TG3), without
  its middle carry-membership condition, admits more than 2^(368q-2)
  originals. Its population divided by the native population exceeds
  2^(118q-2), although 100k<99h. These are pre-survival word populations.
status: proved
tier: 0
depends_on: [L12156]
created: 2026-10-29T05:45:00Z
updated: 2026-10-29T06:22:23Z
---

# theory/models_computation/moving_height_blocks/L12157_terminal_relaxation_overcount

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L12157_terminal_relaxation_overcount/_proof|_proof]]: Exact argument and scoped mathematical limitations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md)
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

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L12156_terminal_carry_reconstruction/_index|L12156 supplies the interval and congruence being relaxed]].
