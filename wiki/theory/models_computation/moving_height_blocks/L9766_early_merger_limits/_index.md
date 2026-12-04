---
name: theory/models_computation/moving_height_blocks/L9766_early_merger_limits
desc: |
  L9766: Exact native sources exclude universal first-letter merger and first-boundary merger with reserve four.
tags: []
sources: []
id: L9766
statement: |
  Under the accelerated 3x+1 map with 1 absorbing, source 423 follows M1=(1,1,2,1,2) to 805, but no positive odd p<423 reaches 805 at any incoming depth. Its next odd point and actual first boundary are 151<423. Source 603 has actual first boundary 1291 with seven odd edges and m_11(1291)=603. Source 2215 has first two actual boundaries 10651 and 115181 at cumulative odd counts 9 and 20, with m_13(10651)=m_24(115181)=2215; its third boundary is 961<2215. Thus a universal merger at the first binary expanding letter, even with unlimited incoming depth, and a universal first-boundary merger with initial reserve four are both false.
status: proved
tier: 0
depends_on: [L9757]
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T16:47:10Z
---

# theory/models_computation/moving_height_blocks/L9766_early_merger_limits

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9766_early_merger_limits/_proof|_proof]]: Exhaustive smaller-source orbit exclusion and complete finite inverse queries at actual boundaries.

***

**Standing.** Author-recorded, tier 0. These are complete finite
exclusions, not a statement about every later boundary. The
[argument and computation scope](_proof.md) explain both exclusions.

**Dependency role.** [[theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_index|L9757 defines the exact at-most-depth envelope]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared evidence]] with `--native-selection-only` reconstructs all
smaller-source orbits for 423 and the complete bounded inverse queries
for 603 and 2215. No cached success record is used.

The [[research/moving_height_block_potential/native_selection|repair queries later actual boundaries with the same original threshold]].
D16 and universal eventual reserve-four merger remain open.

## Roadmap

The stated result has no remaining mathematical obligation; D16 and universal eventual reserve-four merger are open, as stated above.
