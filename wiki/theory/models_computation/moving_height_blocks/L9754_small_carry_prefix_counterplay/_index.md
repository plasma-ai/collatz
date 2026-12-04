---
name: theory/models_computation/moving_height_blocks/L9754_small_carry_prefix_counterplay
desc: |
  L9754: Constant full carry and a linear native prefix still admit an infinite nonnative expanding play.
tags: []
sources: []
id: L9754
statement: |
  Consider the 3x+1 block relaxation retaining odd integer endpoints,
  actual starting heights, a floor(h/5)-edge native prefix, exact full
  source/carry transport, the cap z<=3^t-2 and residual carry extrema,
  but replacing the rest of the word support by its interval. For every
  h>=720 and odd y of height h with y=-1 mod 2^(floor(h/5)+1) and
  2^(h+1)-y>=2^(floor(h/5)+3), the construction in the proof gives a
  transfer with t=h,a=h+1,y<z,1<c/3^h<4/3 and the same invariant at z.
  Every transfer lies in a gap of the full one-extra-bit carry support.
  The resulting infinite synthetic play from x=2^720+2^145-1 has cumulative
  C/3^T<16/9, while every proposed boundary exceeds its unchanged original.
  It is not a native orbit and is not a D16 counterexample.
status: proved
tier: 0
depends_on: [L9733, L9749, L9755]
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:56:53Z
---

# theory/models_computation/moving_height_blocks/L9754_small_carry_prefix_counterplay

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9754_small_carry_prefix_counterplay/_proof|_proof]]: Proof of L9754, with its precise native scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md). No independent or formal verification is asserted.

[[theory/models_computation/moving_height_blocks/L9755_exact_extra_bit_support/_index|L9755 supplies the complete discrete one-extra-bit support]].
This refutes the stated small-carry interval relaxation, including a linear
native prefix. It does not refute exact native Bellman guards.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the native prefix parser and integer cap]]; [[theory/models_computation/moving_height_blocks/L9749_internal_floor_source_windows/_index|L9749 supplies the floor-window relaxation being tested]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence entry point]] checks the
finite obligations with exact arithmetic. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --construction-only`.
Finite examples do not establish the universal quantifiers by themselves.

## Roadmap

[[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
