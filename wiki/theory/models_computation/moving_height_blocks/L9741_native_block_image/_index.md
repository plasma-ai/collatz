---
name: theory/models_computation/moving_height_blocks/L9741_native_block_image
desc: |
  L9741: every allowable odd endpoint has an unbounded native block fibre; endpoint congruences alone do not impose a source cutoff.
tags: []
sources: []
id: L9741
statement: |
  The image of the moving-height accelerated 3x+1 block map on odd
  positive sources greater than 1 is exactly the positive odd integers
  not divisible by 3. Each odd endpoint z>1 not divisible by 3 has an
  unbounded family of positive odd preimages whose complete native words
  are (1,...,1,A-t+1), with t fixed and A in one arithmetic progression.
status: proved
tier: 0
depends_on: [L9734]
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:24:50Z
---

# theory/models_computation/moving_height_blocks/L9741_native_block_image

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9741_native_block_image/_proof|_proof]]: A geometric carry word and prime-power exponent lifting construct every allowable block endpoint.

***

**Standing.** Author-recorded, tier 0; [_proof.md](_proof.md) constructs
the sources and checks their moving clocks.

**Dependency role.**
[[theory/models_computation/moving_height_blocks/L9734_native_valuation_insertion/_index|L9734's proof derives the order of 2 modulo powers of 3]],
which supplies the exponent progression. No distribution theorem about
integer trajectories is used.

For sufficiently large progression parameters the constructed source
already exceeds z and descends in one block. Thus unbounded fibre size
does not guarantee a preimage below an independently imposed original-source
cutoff. The full source-height coupling remains essential.

**Evidence.** The
[[theory/models_computation/moving_height_blocks/evidence/_index|checker constructs 402 finite native examples across the target and control maps]],
and handles the seven large endpoint families symbolically without
allocating their enormous powers of 2.

## Roadmap

The image statement is proved at tier 0. The bounded-source fibre
intersections in the block potential problem require further inequalities.
