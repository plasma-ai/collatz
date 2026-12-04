---
name: theory/models_computation/moving_height_blocks/L9759_greedy_inverse_minimum
desc: |
  L9759: Greedy inverse-minimum pruning is refuted by an infinite native paired-word family inside the first block.
tags: []
sources: []
id: L9759
statement: |
  For every positive odd endpoint y and depth D, if the greedy inverse path remains native for D steps (choosing the least positive inverse valuation at each step), then its least visited value equals m_D(y), the minimum over all positive odd native ancestors of depth at most D.
status: refuted
tier: 0
depends_on: [L9733, L9757]
created: 2026-10-28T12:55:00Z
updated: 2026-10-28T13:15:06Z
---

# theory/models_computation/moving_height_blocks/L9759_greedy_inverse_minimum

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9759_greedy_inverse_minimum/_refutation|_refutation]]: Argument for L9759, with exact native guards and its stated limitations.

***

**Standing.** Author-recorded, tier 0. The complete counterexample and its all-parameter verification is in [_refutation.md](_refutation.md). No independent or formal verification is asserted.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_index|L9757 defines the complete inverse minimum and transfers a smaller source to the actual block boundary]]. [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the exact paired affine identities and block clock]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared exact evidence entry point]] checks the retained words, finite obligations and native controls. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --envelopes-only`.
Finite samples alone do not establish universal quantifiers.

## Roadmap

The stated refutation has no remaining mathematical obligation. The [[research/moving_height_block_potential/inverse_envelope|inverse-envelope construction states the separate uniform selection gap]]. [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
