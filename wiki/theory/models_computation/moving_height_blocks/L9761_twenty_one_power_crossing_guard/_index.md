---
name: theory/models_computation/moving_height_blocks/L9761_twenty_one_power_crossing_guard
desc: |
  L9761: The published logarithm separation pays the first native power crossing through twenty-one blocks, without forcing such a crossing.
tags: []
sources: []
id: L9761
statement: |
  On the native accelerated 3x+1 orbit of odd x>1, write h=floor(log2 x) and cumulative odd-edge and valuation counts T,A. If h>=64, the first boundary among the first twenty-one with 3^T<2^A, if any, is also the first boundary below x. If h>=40, the first odd edge with 3^T<2^A, if it occurs within the first twenty-one blocks, is also the first odd iterate below x. The proof uses the published Matveev logarithm bound specialized in L9753. Neither crossing existence nor D16 or D21 is proved.
status: proved
tier: 0
depends_on: [L9733, L9753]
created: 2026-10-28T12:55:00Z
updated: 2026-10-28T13:15:06Z
---

# theory/models_computation/moving_height_blocks/L9761_twenty_one_power_crossing_guard

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9761_twenty_one_power_crossing_guard/_proof|_proof]]: Argument for L9761, with exact native guards and its stated limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent or formal verification is asserted.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the native count cap and fixed-source carry reserve]]. [[theory/models_computation/moving_height_blocks/L9753_first_power_crossing_pays/_index|L9753 supplies the published logarithm specialization and the exact rational separation method]]; the constants below extend that argument's horizon.

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared exact evidence entry point]] checks the retained words, finite obligations and native controls. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --envelopes-only`.
Finite samples alone do not establish universal quantifiers.

## Roadmap

The stated result has no remaining mathematical obligation. The [[research/moving_height_block_potential/inverse_envelope|inverse-envelope construction states the separate uniform selection gap]]. [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
