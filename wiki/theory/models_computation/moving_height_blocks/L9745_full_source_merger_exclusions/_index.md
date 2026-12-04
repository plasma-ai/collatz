---
name: theory/models_computation/moving_height_blocks/L9745_full_source_merger_exclusions
desc: |
  L9745: Complete full-cutoff two- and three-block exclusions at four long-descent targets and 24 specified native orbit-merger tests.
tags: []
sources: []
id: L9745
statement: |
  Let Z={739683900832185455,986245201109580607,1479367801664370911,
   1972490402219161213}. For every z in Z and J in {2,3}, there is no
   odd original 1<x<=z whose first J moving-height 3x+1 boundaries are all
   at least x and whose J-th boundary is z. The 24 orbit_mergers rows in
   evidence/assets/source_queries.json likewise have no unpaid two-block
   original at their stated cutoffs U=min(z,B(z),...,B^14(z)). These are
   exactly the specified finite queries, not a uniform endpoint exclusion.
status: proved
tier: 0
depends_on: [L9742]
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:39:41Z
---

# theory/models_computation/moving_height_blocks/L9745_full_source_merger_exclusions

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9745_full_source_merger_exclusions/_proof|_proof]]: Complete full-cutoff two- and three-block exclusions at four long-descent targets and 24 specified native orbit-merger tests.

***

**Standing.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent or formal verification is asserted.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9742_source_interval_cover/_index|L9742 supplies the complete finite candidate cover]].

[[theory/models_computation/moving_height_blocks/L9737_finite_inverse_exclusions/_index|L9737 retains the separate finite orbit union and cutoff-limited inverse enumeration]]. These full-cutoff conclusions answer its four named two-block questions and add the specified three-block tests.

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point rebuilds the exact finite inputs and checks]].

## Roadmap

The stated scope is retained at tier 0. The [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|uniform sixteen-boundary claim remains open]].
