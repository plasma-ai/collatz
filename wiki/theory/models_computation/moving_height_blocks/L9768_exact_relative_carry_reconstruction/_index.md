---
name: theory/models_computation/moving_height_blocks/L9768_exact_relative_carry_reconstruction
desc: |
  L9768: An exact relative carry together with its original source retains the entire finite native word.
tags: []
sources: []
id: L9768
statement: |
  For a positive odd 3x+1 source x and any finite native prefix of T>=1 odd edges with cumulative valuation A and positive carry C, let R=C/(3^T*x). The exact pair (x,R) determines T,C,A, the odd endpoint and every valuation of the prefix. In particular, rewriting a block transfer using R and the current fractional height does not by itself remove the original coefficient or word information. This assertion concerns exact rationals, not a finite-precision or interval abstraction.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T16:47:10Z
---

# theory/models_computation/moving_height_blocks/L9768_exact_relative_carry_reconstruction

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9768_exact_relative_carry_reconstruction/_proof|_proof]]: Recovering count, carry, endpoint and native valuations from an exact relative carry.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is exact
arithmetic; no state-size or computational-complexity conclusion is made.

**Dependency role.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the affine carry and its native parser]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point]] with `--native-selection-only` reconstructs
the cumulative words of the seven originals and native controls through
at most twenty-one actual boundaries. The result excludes only the
inference that the exact reset identity necessarily forgets history.

## Roadmap

The stated result has no remaining mathematical obligation.
