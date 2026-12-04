---
name: theory/models_computation/moving_height_blocks/L9763_native_unit_folds
desc: |
  L9763: Native half-source and third-source folds give original-price merger classes beyond a first-run plateau.
tags: []
sources: []
id: L9763
statement: |
  Let c be 1 or -1 and S_c(n)=(3n+c)/2^v2(3n+c) on positive odd integers, with 1 absorbing. Write y+c=2^s*v with v positive odd and beta=v2(3^s*v-c)>=2, and put z=(3^s*v-c)/2^beta. If s>=2, the positive odd source p2=(y-c)/2 reaches z in at most s edges; if 3 divides y+c, p3=(y-2c)/3 reaches z in at most s+1 edges. Their raw native words are respectively (1^(s-2),2,beta-1) and (1^(s-1),2,beta-1); absorption can shorten these costs. If y occurs R edges into an original x, these sources reach the first actual boundary at or after z within T-R and T-R+1 edges, where T is that boundary's original cumulative count. Their original-price guards are y<2x+c and y<3x+2c. For c=1, the eight half-prefix classes and four third-prefix classes specified in the proof satisfy these guards uniformly and meet by at most the sixth actual boundary.
status: proved
tier: 0
depends_on: [L9757, L9758]
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T16:47:10Z
---

# theory/models_computation/moving_height_blocks/L9763_native_unit_folds

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9763_native_unit_folds/_proof|_proof]]: Exact native words, original-price tests and moving-boundary placement for the unit folds.

***

**Standing.** Author-recorded, tier 0. The [complete argument](_proof.md)
retains both native words and comparison with the original source.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9757_bounded_depth_inverse_envelope/_index|L9757 transports a smaller incoming source through an actual common tail]].
[[theory/models_computation/moving_height_blocks/L9758_first_run_source_fold/_index|L9758 supplies the complete-run coordinates and the complementary first-run plateau]].

**Evidence.** Run the [[theory/models_computation/moving_height_blocks/evidence/_index|shared exact evidence]] with `--native-selection-only`.
The signed panels, eight exact threshold comparisons, native parameter
families and actual-boundary witnesses are rebuilt. The all-height
quantifiers follow from the proof, not the panels.

## Roadmap

These guarded branches do not cover every original.
The [[research/moving_height_block_potential/native_selection|native selection sketch states the remaining coverage problem]].
