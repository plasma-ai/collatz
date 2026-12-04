---
name: theory/models_computation/moving_height_blocks/L9746_common_head_descent
desc: |
  L9746: An unbounded native class satisfies D16: originals entering either of two exact heads within four block boundaries.
tags: []
sources: []
id: L9746
statement: |
  Put H_a=2600012049341427823 and H_b=3466682732455237097 for the
   actual moving-height 3x+1 block map. Every odd x>1 satisfying
   B^j(x) in {H_a,H_b} for some j in {1,2,3,4} has a boundary below x
   by boundary 16. The full unpaid one-block fibres are exactly
   {739683900832185455,1479367801664370911} at H_a and
   {493122600554790303,986245201109580607,1972490402219161213} at H_b;
   at either head the full unpaid J-block fibres are empty for J=2,3,4.
   The class is unbounded, but no coverage of all originals is asserted.
status: proved
tier: 0
depends_on: [L9742, L9743, L9734, L9736]
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:39:41Z
---

# theory/models_computation/moving_height_blocks/L9746_common_head_descent

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9746_common_head_descent/_proof|_proof]]: An unbounded native class satisfies D16: originals entering either of two exact heads within four block boundaries.

***

**Standing.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent or formal verification is asserted.

**Dependency roles.**
[[theory/models_computation/moving_height_blocks/L9742_source_interval_cover/_index|L9742 makes each full-cutoff query finite and complete]];
[[theory/models_computation/moving_height_blocks/L9743_minimum_source_bellman/_index|L9743 justifies source-label dominance at common native heads]];
[[theory/models_computation/moving_height_blocks/L9734_native_valuation_insertion/_index|L9734 supplies unbounded original-source families at either head]].
The finite witnesses are the
[[theory/models_computation/moving_height_blocks/L9736_fifteen_block_descent/_index|five counterexamples refuting L9736]],
whose exact first descent at sixteen is checked again here. The refuted
fifteen-boundary proposition is not a premise.

This certificate covers a specified unbounded class of actual originals. The uniform D16 claim remains open and no independent review is asserted.

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point rebuilds the exact finite inputs and checks]].

## Roadmap

The stated scope is retained at tier 0. The [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|uniform sixteen-boundary claim remains open]].
