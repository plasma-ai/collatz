---
name: theory/models_computation/moving_height_blocks/L9760_fixed_residue_native_expanders
desc: |
  L9760: Every prescribed dyadic and mod-three source cell contains native blocks that more than double at all sufficiently large heights.
tags: []
sources: []
id: L9760
statement: |
  Fix k>=1, an odd residue rho with 0<rho<2^k, and eta in {0,1,2}. For every integer h>=3k+19 there is an actual positive odd x with 2^h<=x<2^(h+1), x=rho mod 2^k, x=eta mod 3, whose first moving-height block has total valuation exactly h+1 and B(x)>2x. Without prescribing eta, the same conclusion holds for every h>=3k+10. These are individual native blocks, not successive blocks of one original.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T12:55:00Z
updated: 2026-10-28T13:15:06Z
---

# theory/models_computation/moving_height_blocks/L9760_fixed_residue_native_expanders

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9760_fixed_residue_native_expanders/_proof|_proof]]: Argument for L9760, with exact native guards and its stated limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent or formal verification is asserted.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the native block clock and positive affine carry]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared exact evidence entry point]] checks the retained words, finite obligations and native controls. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --envelopes-only`.
Finite samples alone do not establish universal quantifiers.

## Roadmap

The stated result has no remaining mathematical obligation. The [[research/moving_height_block_potential/inverse_envelope|inverse-envelope construction states the separate uniform selection gap]]. [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
