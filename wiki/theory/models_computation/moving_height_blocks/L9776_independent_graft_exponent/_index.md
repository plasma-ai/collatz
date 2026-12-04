---
name: theory/models_computation/moving_height_blocks/L9776_independent_graft_exponent
desc: |
  L9776: A precisely specified independent-graft surrogate has the same block-survival exponent with unlimited incoming depth.
tags: []
sources: []
id: L9776
statement: |
  In the real multiplicative spine and independent cyclic-label graft model G0 defined in the proof, fix an integer J>=1. Put L=log2(3), theta=log2(L/(L-1)), M=3^(theta-1)/(2^theta-1) and I=-log_3(M). For height-h originals, the expected number of failures through J moving-height boundaries has exponential rate 1-J*I, both for ordinary boundary descent and for incoming-source selection with any reserve, including unlimited inverse depth. This is a theorem about G0 only, not a native Collatz count or a refutation of D16 or R16.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:13:20Z
---

# theory/models_computation/moving_height_blocks/L9776_independent_graft_exponent

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9776_independent_graft_exponent/_proof|_proof]]: A precisely specified independent-graft surrogate has the same block-survival exponent with unlimited incoming depth.

***

**Standing.** Author-recorded, tier 0. No independent verification is claimed.

## Roadmap

Define the full joint random model before using conditional independence. A rational three-phase event gives a positive infinite graft-survival probability. A tilted spine in a wide band gives the matching lower exponent; a Chernoff sum gives the upper exponent. The [[research/moving_height_block_potential/model_limits|native-to-model bridge remains absent]].

The [proof](_proof.md) supplies the argument, including its quantifiers
and limitations. The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence]]
with `--credit-only` checks the exact finite obligations and parameter
examples. Finite panels do not replace the unbounded arguments.
