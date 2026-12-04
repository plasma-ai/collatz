---
name: theory/models_computation/moving_height_blocks/L9762_paired_source_budget_cut
desc: |
  L9762: Exact paired inverse carries give a safe remaining-depth pruning rule; temporary size dominance alone is insufficient.
tags: []
sources: []
id: L9762
statement: |
  For two native 3x+1 inverse paths at a common reverse depth write m=2^delta*n+d, with integer delta and rational d. If their next inverse valuations are respectively b and a, then delta'=delta+b-a and d'=(2^b*d+2^delta'-1)/3, and m'=2^delta'*n'+d'. Suppose a greedy reference has R further native edges, each of valuation 1 or 2. If delta>=R and d>0, every companion continuation of length at most R, using native valuations b>=1, stays strictly above the corresponding reference value. It therefore cannot improve the minimum on that full reference path. This cut is only for the stated remaining-depth budget; delta>=0 alone is insufficient.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T12:55:00Z
updated: 2026-10-28T13:15:06Z
---

# theory/models_computation/moving_height_blocks/L9762_paired_source_budget_cut

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9762_paired_source_budget_cut/_proof|_proof]]: Argument for L9762, with exact native guards and its stated limitations.

***

**Standing.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent or formal verification is asserted.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the exact affine inverse-edge relation from which the pair update is derived]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared exact evidence entry point]] checks the retained words, finite obligations and native controls. From the repository root, run
`uv run --no-sync python wiki/theory/models_computation/moving_height_blocks/evidence/main.py --envelopes-only`.
Finite samples alone do not establish universal quantifiers.

## Roadmap

The stated result has no remaining mathematical obligation. The [[research/moving_height_block_potential/inverse_envelope|inverse-envelope construction states the separate uniform selection gap]]. [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
