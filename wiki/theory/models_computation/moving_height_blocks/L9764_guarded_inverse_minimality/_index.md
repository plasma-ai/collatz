---
name: theory/models_computation/moving_height_blocks/L9764_guarded_inverse_minimality
desc: |
  L9764: A suffix-carry guard proves full native inverse minimality for every finite binary expanding word.
tags: []
sources: []
id: L9764
statement: |
  Let n_0=y,n_1,...,n_T be a positive odd native reverse path for 3x+1 with inverse valuations a_l in {1,2}. Define Q_0=0 and Q_(l+1)=(2^a_(l+1)*Q_l+1)/3. If Q_l<=9/2 whenever a_(l+1)=2, then n_l is the unique smallest positive odd source reaching y in exactly l raw odd edges, for every 0<=l<=T. Consequently m_T(y)=min_l n_l, where m_T permits at most T edges and 1 is absorbing. In particular, for every k>=1, any positive odd integer x following k native words chosen from M0=(1,2,1,1,2) and M1=(1,1,2,1,2) to y satisfies m_(5k)(y)=x, uniquely attained by its reference word. Every actual boundary inside that prefix likewise satisfies m_T_j(B^j(x))=x at its original cumulative count T_j.
status: proved
tier: 0
depends_on: [L9757, L9762]
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T16:47:10Z
---

# theory/models_computation/moving_height_blocks/L9764_guarded_inverse_minimality

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9764_guarded_inverse_minimality/_proof|_proof]]: An integral paired-carry invariant and its application to all native M0/M1 concatenations.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) compares
with the full positive integral inverse tree, without a coefficient,
valuation or state ceiling. No independent verification is asserted.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9762_paired_source_budget_cut/_index|L9762 gives the exact paired inverse update]].
[[theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_index|L9757 defines the finite native envelope and common-tail transport]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence]] with `--native-selection-only` checks all binary
reference words through depth nine satisfying the guard, all binary
expanding words through five letters at four lifts, and the
[[theory/models_computation/moving_height_blocks/L9759_greedy_inverse_minimum/_index|counterexample to unguarded greedy minimality]].
The unrestricted numeric searches test the proof; finite searches are
not its all-length premise.

**Consequence.** An original-depth merger selector cannot pay before
escape from this language. The existence or exclusion of an infinite
positive integer path in it is open. A finite native word is not a
sixteen-boundary counterexample to D16.

## Roadmap

The stated result has no remaining mathematical obligation. The [[research/moving_height_block_potential/native_selection|native selection sketch states the remaining coverage problem]]. [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|D16 remains open]].
