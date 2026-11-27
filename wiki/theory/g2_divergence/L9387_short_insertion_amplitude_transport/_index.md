---
name: theory/g2_divergence/L9387_short_insertion_amplitude_transport
title: "Short insertions and cofinal amplitude transfer divergent H2"
desc: "A local bound on inserted odd runs controls the whole depth envelope; a cofinal amplitude comparison transfers ordinary divergence."
tags: []
sources: []
id: L9387
statement: |
  Let x_t=T^t(a), y_t=T^t(b) be positive integer shortcut Collatz
  orbits. Write q_x(t),q_y(t) for their odd counts before t,
  P_x(t)=3^q_x(t)/2^t, F_x(t)=(x_t+1)/P_x(t), and similarly for y.
  Set d_x(t)=v2(x_t+1), D_x(t)=max_{s>=0}(3d_x(t+s)-2s).
  For an integer H>=0, the eventual condition d_y(t)<=H whenever
  x_t is even and y_t is odd is equivalent to eventual
  d_y(t)<=d_x(t)+H, and implies eventual D_y(t)<=D_x(t)+3H.
  Independently, if x_t tends to infinity and F_y(t)<=K F_x(t)
  cofinally for a fixed finite K>0, then y_t tends to infinity.
  Together these hypotheses transfer divergent H2 from x to y,
  where H2 means cofinally many pd times of bounded depth and
  pd means D(t)=3d(t).
status: proved
tier: 0
depends_on: [L4506, L9383]
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:02:37Z
---

# Short insertions and cofinal amplitude transfer divergent H2

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9387_short_insertion_amplitude_transport/_proof|_proof]]: The first unmatched zero controls excess depth; polynomial input amplitude cannot dominate a periodic output's exponential amplitude cofinally.

***

**Standing.** Author-recorded proof, tier 0. No independent examination
or Lean warrant is claimed. The [proof](_proof.md) is a conditional
consumer; it does not construct a proper output.

**Dependency roles.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 turns a full depth-envelope bound into H2]];
the proof of
[[theory/g2_divergence/L9383_sublinear_odd_count_loss/_index|L9383 supplies the harmonic input bound and positive-cycle deficit]]
used in the amplitude comparison.

**Construction role.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/gauge_returns|fixed-gauge return construction]]
seeks these two conditions on one paid ordinary pair. A finite return
or a depth bound on a finite prefix is insufficient.

## Roadmap

The stated consumer is proved at author standing. Source coverage and
cofinal recurrence remain obligations of the linked construction.
The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|finite evidence checks the local guard on complete ordinary pair cycles]];
the infinite implications are proved in the text.
