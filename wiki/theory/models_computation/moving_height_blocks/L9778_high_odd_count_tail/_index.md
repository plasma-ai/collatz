---
name: theory/models_computation/moving_height_blocks/L9778_high_odd_count_tail
desc: |
  L9778: an explicit high-odd-count region satisfies an all-height native two-block weight budget, with full carry retained.
tags: []
sources: []
id: L9778
statement: |
  For the moving-height accelerated odd 3x+1 block B, let h>=71,
  c_h=(7/3)(29/30)^h and W_0=2^(h-1). Among odd originals x of height h,
  let k(x) count odd steps in the first h unabsorbed shortcut steps.
  The sum of sqrt(B^2(x)/x) over those with k(x)>=99h/100 and both
  B(x)>=x and B^2(x)>=x is less than 4*2^(22h/25), which is less than
  W_0*c_h^2/2. Also, on every actual path surviving against x through
  1<=J<=32 boundaries, its cumulative carry obeys 0<C/(3^T*x)<2^-38.
  No bound on the remaining source region or uniform boundary descent is asserted.
status: proved
tier: 0
depends_on: [L9733, L9777]
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T23:10:58Z
---

# theory/models_computation/moving_height_blocks/L9778_high_odd_count_tail

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9778_high_odd_count_tail/_proof|_proof]]: A source reserve and binomial counting pay the extreme first-word region without resampling the second block.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) bounds the
second block by its maximal expansion, without a mixing assumption.

**Dependency roles.**
[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the sharp carry sum and source reserve]],
of which the displayed 32-block constant is an explicit corollary.
[[theory/models_computation/moving_height_blocks/L9777_native_first_block_weight/_index|L9777 supplies the native first-parity bijection and the bound t_1<=k+1]].

The [[research/moving_height_block_potential/weighted_population|remaining critical first-word region]]
still needs a native incidence estimate. This absolute two-block budget
does not give a relative inequality against the actual W_1, and does not
iterate by itself.

**Evidence.** The
[[theory/models_computation/moving_height_blocks/evidence/_index|shared checker]]
with `--weighted-only` verifies the integer constants, all selected tail
words at heights 71,90,100, unchanged-source calibrations, and controls.

## Roadmap

The extreme region is proved. Aggregate control of the intermediate
odd-count region and its later-block continuation remain open.
