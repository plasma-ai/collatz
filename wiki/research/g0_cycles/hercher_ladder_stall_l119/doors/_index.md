---
name: research/g0_cycles/hercher_ladder_stall_l119/doors
desc: |
  Doors on L119: the conditional ladder formalization (open -- mint
  "(floor >= 2^71 - 1) -> no m-cycles m <= 91" plus per-m floor-price
  conditionals at kernel grade), the uniform-margin route (walled --
  refuted by exhibited witness convergents at every computed m), and
  the surviving integrality route at the witnessed convergents (open
  -- per-witness exclusions with the sign 2^{K+L} > 3^K consumed
  explicitly).
tags: []
sources: []
created: 2026-07-23T17:39:29Z
updated: 2026-10-07T21:17:13Z
---

# research/g0_cycles/hercher_ladder_stall_l119/doors

[[research/g0_cycles/hercher_ladder_stall_l119/_index|..]]

[[research/g0_cycles/hercher_ladder_stall_l119/doors/conditional_ladder_formalization/_index|conditional_ladder_formalization/]]: Door (open): mint the Hercher ladder as a conditional kernel
theorem -- "(verified floor >= 2^71 - 1) -> no m-cycles with
m <= 91" plus per-m conditionals for m = 92.. keyed to their
certified floor prices -- so every future raise of the verified
floor drops into a waiting kernel theorem instead of a paper
argument. The kernel eats the continued-fraction and
reciprocal-sum inequalities cheaply; formalization work only, no
research risk.

[[research/g0_cycles/hercher_ladder_stall_l119/doors/integrality_at_witnessed_convergents/_index|integrality_at_witnessed_convergents/]]: Door (open): the surviving amplifier route past the stall. For
each m, exclude the witness pairs (K, K+L) = (q_n, p_n) at the
odd-index convergents of delta inside (entry(m), ceiling(m)) by
integrality/counting input -- the exact cycle equation x Delta = S
with Delta = 2^{K+L} - 3^K, cell emptiness at terminal integrality,
or count bounds at the specific pair -- never by margin size. Sign
duty: the input must consume Delta > 0; a sign-blind input
transports to the 3n-1 twin and excludes realized cycles.

[[research/g0_cycles/hercher_ladder_stall_l119/doors/margin_route_uniformity/_index|margin_route_uniformity/]]: Door (walled): no uniform-in-m margin lower bound can close the
per-m window at any fixed verified floor. Refuted by exhibited
witnesses -- at every computed m (92..160 dense, 200/300/400/500),
the odd-index convergents p_n/q_n of delta in (entry, 0.8999*ceiling)
give cycle-shaped pairs whose margin Lambda_n = p_n ln 2 -
q_n ln 3 already lies below the cycle-equation upper bound
U(q_n, m). By exhibited pairs, not constants: no two-log
refinement changes it.

***

At the floor 2^71 - 1 the ladder stalls at m = 92, and any fixed
floor leaves every large m open (L119's part E prices each further
m at a verified floor of bit-length ~0.66 m); these doors carry the
three routes past it. The formalization door hardens what is
already proved into a floor-conditional kernel theorem; the margin
door records why the uniform-in-m margin route is dead (an m-aware
margin bound is a separate ask, L116's N2 door); the integrality
door is the surviving amplifier shape, with the sign duty every
candidate input must discharge.
