---
name: theory/models_computation/moving_height_blocks/L9750_unbounded_internal_valleys
desc: |
  L9750: An unpaid actual block can have arbitrarily deep internal descent relative to its original.
tags: []
sources: []
id: L9750
statement: |
  For every integer s>=1, put m_s=2^(4s+1)-1 and
  x_s=(2^(2s)*m_s-1)/3. Then x_s is a positive odd integer of bit length
  6s. Its actual first 3x+1 moving-height block has valuations
  (2s,1,...,1), with 4s copies of 1, and endpoint 2*3^(4s)-1>x_s.
  Its minimum pre-edge odd iterate is m_s and x_s/m_s tends to infinity.
  Consequently no fixed R covers the internal floor of every unpaid block.
  No assertion of sixteen unpaid boundaries is made for this family.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T09:45:00Z
updated: 2026-10-28T09:56:53Z
---

# theory/models_computation/moving_height_blocks/L9750_unbounded_internal_valleys

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9750_unbounded_internal_valleys/_proof|_proof]]: Proof of L9750, with its precise native scope and remaining limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in
[_proof.md](_proof.md). No independent or formal verification is asserted.

This is a counterexample to promoting a tested internal-floor bound to a
universal premise for D16. It is an actual integer orbit. The
[[theory/models_computation/moving_height_blocks/L9751_floor_minimum_source_operator/_index|ordinary-descent consumer]]
discharges each member at its first odd edge; its uniform D16 behavior is
not settled by that observation.

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence entry point]] checks the
finite obligations with exact arithmetic. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --construction-only`.
Finite examples do not establish the universal quantifiers by themselves.

## Roadmap

[[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
