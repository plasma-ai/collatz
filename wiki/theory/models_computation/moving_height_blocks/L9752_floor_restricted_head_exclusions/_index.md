---
name: theory/models_computation/moving_height_blocks/L9752_floor_restricted_head_exclusions
desc: |
  L9752: Complete internal-floor fibres through six blocks at two specified heads.
tags: []
sources: []
id: L9752
statement: |
  Let F_J^16(z;z) consist of odd originals 1<x<=z with J unpaid
  native 3x+1 blocks ending at z and every pre-edge odd iterate >=x/16.
  At H_a=2600012049341427823 its J=1 fibre is
  {739683900832185455,1479367801664370911}; at
  H_b=3466682732455237097 it is
  {493122600554790303,986245201109580607,1972490402219161213}.
  For each head and each J=2,3,4,5,6 this fibre is empty. Together with
  L9746, every original entering either head by boundary six satisfies
  D16 if, when its first such entry is at boundary five or six and all
  previous boundaries are unpaid, its entering prefix has floor >=x/16.
  The floor restriction at lengths five and six is essential to the scope.
status: proved
tier: 0
depends_on: [L9746, L9749]
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:56:53Z
---

# theory/models_computation/moving_height_blocks/L9752_floor_restricted_head_exclusions

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9752_floor_restricted_head_exclusions/_proof|_proof]]: Proof of L9752, with its precise native scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md). No independent or formal verification is asserted.

[[theory/models_computation/moving_height_blocks/L9749_internal_floor_source_windows/_index|L9749 supplies the complete cover]],
[[theory/models_computation/moving_height_blocks/L9746_common_head_descent/_index|L9746 supplies the unrestricted entry-through-four result, the five one-block sources and their first-descent indices]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence entry point]] checks the
finite obligations with exact arithmetic. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --construction-only`.
Finite examples do not establish the universal quantifiers by themselves.

## Roadmap

[[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
