---
name: theory/g2_divergence/L9391_integer_return_code_complexity
title: "Ordinary expanding return codes require high complexity"
desc: "Equal return-code windows force integer separation; positive completion of the two expanding branches has complexity at least 19/(13 log2 3-20) times the window length."
tags: []
sources: []
id: L9391
statement: |
  Let a positive integer parameter follow the two partial maps R_0,R_1
  of L9390 for all time, with binary itinerary w and return parameters
  s_i. Put z_i=7153s_i+194439 and gamma=13 log_2(3)-20>0.
  If length-L itinerary windows agree at i<j, then
  7153*2^(19L) <= z_j-z_i < z_0*2^(gamma*j).
  Consequently, if p_w(L) counts distinct length-L factors of w,
  liminf_{L to infinity} p_w(L)/L >= 19/gamma.
  No itinerary eventually equal to the Thue--Morse fixed point,
  the Fibonacci fixed point, or a fixed point of a binary
  constant-length substitution of length at least two can be
  realized by such a positive integer parameter.
status: proved
tier: 0
depends_on: [L9390]
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:24:48Z
---

# Ordinary expanding return codes require high complexity

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9391_integer_return_code_complexity/_proof|_proof]]: Repeated windows give nonzero integer differences divisible by long binary cylinders, while centered counters have a uniform growth ceiling.

***

**Standing.** Author-recorded proof, tier 0. The
[argument](_proof.md) has no independent examination or Lean warrant.

**Scope.** This is a necessary condition on a hypothetical positive integer completion. It does not exclude high-complexity itineraries or show that any completion exists.

**Dependency roles.**
[[theory/g2_divergence/L9390_expanding_pole_grammar/_index|L9390 supplies the exact literal return maps and their binary cylinders]].

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ordinary_completion|ordinary-completion sketch states the remaining construction obligations]].
The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|executable evidence replays the exact witnesses and controls]]
from retained inputs; passing it confers no verification tier.
