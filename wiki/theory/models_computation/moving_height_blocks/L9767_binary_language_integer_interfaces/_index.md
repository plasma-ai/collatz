---
name: theory/models_computation/moving_height_blocks/L9767_binary_language_integer_interfaces
desc: |
  L9767: Infinite native binary expansion is equivalent to a rational-floor remainder problem; periodic tails are impossible.
tags: []
sources: []
id: L9767
statement: |
  Let M0=(1,2,1,1,2), M1=(1,1,2,1,2) be odd valuation words for 3x+1. Existence of an infinite positive integer orbit concatenating these words is equivalent to existence of positive integers u_0,u_1,... with u_(k+1)=floor(243u_k/128) and 243u_k mod128 in {8,9} for every k. No such native orbit has an eventually periodic letter sequence. More precisely, if a word of m>=1 letters has affine map (243^m*x+C)/128^m and a positive native source follows N>=1 repetitions, then 128^(mN) divides (243^m-128^m)x+C, and 128^(mN)<243^m(x+3). No fixed number j of preceding letters, without an endpoint height bound, determines the next letter on all finite positive native realizations.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T16:30:00Z
updated: 2026-10-28T16:47:10Z
---

# theory/models_computation/moving_height_blocks/L9767_binary_language_integer_interfaces

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9767_binary_language_integer_interfaces/_proof|_proof]]: Native congruences, integer-floor conjugacy, periodic divisibility and the failure of height-free fixed memory.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) leaves
escape for aperiodic positive integer paths open.

**Dependency role.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies exact native affine composition]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point]] with `--native-selection-only` replays finite
periods, exact divisibility and the explicit suffix collision. The
all-period and all-suffix statements are proved arithmetically.

## Roadmap

The stated result has no remaining mathematical obligation; escape for aperiodic positive integer paths is open, as stated above.
