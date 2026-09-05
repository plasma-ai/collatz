---
name: research/g2_divergence/b1/power_law_size_floor_l81/doors/theta_ladder
desc: |
  Open door: raise the floor exponent by consuming sharper
  root-uniform predecessor floors through the same mod-3 bridge --
  the bridge is floor-agnostic, so every new ladder rung lands an
  L81-analogue by a two-line consumption. First materialized rung:
  L104 at theta = 27/64.
tags: []
sources: []
status: open
created: 2026-07-23T20:55:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/b1/power_law_size_floor_l81/doors/theta_ladder

[[research/g2_divergence/b1/power_law_size_floor_l81/doors/_index|..]]

***

The route: _proof.md's Steps 1-3 (the mod-3 bridge) never reference
which counting floor is applied at the shifted root m' = 3m + 1 --
only that 3 does not divide m'. Any root-uniform predecessor floor
with L40-shaped quantifiers (every positive-integer root not
divisible by 3, every real x >= root, absolute constants; even roots
included, since m' is even) therefore yields the corresponding B-size
floor by exactly the two-line consumption of Step 4. Raising the
uniform exponent theta raises the B-floor exponent with it.

Materialized: the first sharpened rung, theta = 27/64 with certified
constant c_*, is consumed as
[[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]] (this
door's product; it graduated to its own claim). Further rungs of the
predecessor-floor ladder (deeper class systems over
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]'s
tree machinery; the 27/64 rung is
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]], the
sharpened floor L104 consumes) each land an L104-analogue the same
way.

What this door does NOT do: no ladder rung with theta < 1 closes the distance to
the density inventory -- see the
[[research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash/_index|density_clash
door]] for the terminal target and its fences. The ladder's own measured
frontier at each fixed class depth is recorded on the consuming rung's page (for
27/64: [[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]]).
