---
name: theory/models_computation/moving_height_blocks/L9737_finite_inverse_exclusions
desc: |
  L9737: complete inverse block searches exclude one-block orbit mergers and specified two-block prefixes under exact original-source cutoffs.
tags: []
sources: []
id: L9737
statement: |
  Let B be the actual moving-height 3x+1 block map with 1 absorbing. Let
  Z={493122600554790303,739683900832185455,986245201109580607,
  1479367801664370911,1972490402219161213}. No z in Z has an odd block
  preimage 1<u<=z. Let F be the union of the odd forward orbits, before 1,
  of Z and {1008932249296231,180352746940718527,1236472189813512351,
  2602714556700227743}. No D16 counterexample has its first B endpoint
  in F. For each z in Z not divisible by 3, there is no odd u with
  1<u<2^44 and v>=u satisfying B(u)=v and B(v)=z. These are finite
  exclusions with the exact source cutoffs specified, not uniform descent.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T06:39:41Z
---

# theory/models_computation/moving_height_blocks/L9737_finite_inverse_exclusions

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9737_finite_inverse_exclusions/_proof|_proof]]: Complete finite inverse-fibre bounds, original-clock pruning, and the reduction of the stated exclusions to exact enumeration.

***

**Standing.** Author-recorded, tier 0, using exact finite enumeration and
the completeness reduction in [_proof.md](_proof.md). Exhausted search
limits raise failure; they never certify exclusion.

**Dependency role.**
[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 bounds the odd-edge count, valuation sum, and integer endpoint]].
The finite orbit union contains 2,902 states greater than 1. Its absorbing
endpoint is excluded from that count; including 1 would be harmless but
would give 2,903 states. No source above the stated two-block cutoff is
excluded by that part of the computation.

**Evidence.** The full command in the
[[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence index]]
reconstructs the union and reruns every required fibre. Quick mode uses a
smaller two-block cutoff and does not prove the whole statement.

## Roadmap

The finite exclusions are complete at tier 0. The four full-cutoff questions
u<=z are settled by the separate
[[theory/models_computation/moving_height_blocks/L9745_full_source_merger_exclusions/_index|complete source-window exclusions]],
which also include the corresponding three-block queries. The uniform
native-source guard and remaining endpoint cover are described in the
[[research/moving_height_block_potential/_index|research sketch]].
