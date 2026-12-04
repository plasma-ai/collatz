---
name: theory/models_computation/moving_height_blocks/L9749_internal_floor_source_windows
desc: |
  L9749: An internal floor gives narrow full-carry source intervals and polynomial fixed-endpoint covers.
tags: []
sources: []
id: L9749
statement: |
  For a positive odd original x and (d,c) in {(3,1),(3,-1),(5,1)},
  let 2^A_i n_i=d^i x+C_i hold at its actual odd iterates. Suppose T>=1
  and n_i>=x/R for 0<=i<T, with R>=1. If c=1, then
  0<C_T/d^T<=x*((1+R/(d*x))^T-1), and, when RT<dx,
  C_T/d^T<=RT/(d-RT/x). If c=-1, 0<-C_T/d^T<=RT/d.
  The exact source intervals in the proof follow. For 3x+1, fixed J and
  fixed rational R, all x<=U with J unpaid native blocks ending at a fixed
  z>=U and this internal floor have a complete cover with O_(J,R)((log U)^3)
  candidate entries, plus a finite cost depending only on J,R. Native replay
  is still required; no search over all endpoints is asserted.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:56:53Z
---

# theory/models_computation/moving_height_blocks/L9749_internal_floor_source_windows

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9749_internal_floor_source_windows/_proof|_proof]]: Proof of L9749, with its precise native scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md). No independent or formal verification is asserted.

[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the native cap and affine identity]].
The floor is imposed on every pre-edge odd iterate, not merely at boundaries.
The comparison original is unchanged across all blocks. The same accounting
allows the signed and 5x+1 cycle controls.

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence entry point]] checks the
finite obligations with exact arithmetic. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --construction-only`.
Finite examples do not establish the universal quantifiers by themselves.

## Roadmap

[[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
