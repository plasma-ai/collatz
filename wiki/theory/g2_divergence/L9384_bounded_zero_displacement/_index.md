---
name: theory/g2_divergence/L9384_bounded_zero_displacement
title: "Bounded zero displacement transfers divergent H2 orbits"
desc: "An eventual ordered matching of parity zeros with bounded displacement controls the entire depth envelope and the odd-count level."
tags: []
sources: []
id: L9384
statement: |
  Let x,y be actual positive shortcut Collatz orbits. Suppose that after
  finite prefixes their ordered zero positions have an order-preserving
  bijection with displacement at most a fixed integer R>=0; a fixed shift
  of the zero indices is allowed. Set d_x(t)=v2(x_t+1) and
  D_x(t)=max_{s>=0}(3d_x(t+s)-2s), and likewise for y. Eventually
  d_y(t)<=d_x(t+R)+2R and D_y(t)<=D_x(t+R)+6R, and q_y(t)-q_x(t)
  is bounded. Consequently, if x is divergent and H2, y is divergent
  and H2, where H2 means cofinally many pd times of bounded depth
  and pd means D(t)=3d(t).
status: proved
tier: 0
depends_on: [L4506, L9383]
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T03:55:36Z
---

# Bounded zero displacement transfers divergent H2 orbits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9384_bounded_zero_displacement/_proof|_proof]]: A zero-free inner interval gives a bound on every future odd run, hence on the full depth envelope.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean warrant is claimed. See the [argument](_proof.md).

**Dependency roles.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 identifies H2 with a cofinal bounded depth envelope]];
[[theory/g2_divergence/L9383_sublinear_odd_count_loss/_index|L9383 transfers divergence from the bounded odd-count difference]].

**Role.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/_index|fixed-output construction sketch]]
uses this full-future consumer for guarded zero slides and a larger zero
buffer. Neither construction is known to cover a hypothetical least
divergent H2 input.

## Roadmap

The conditional statement is proved. A supplier of one smaller ordinary
output is open. Read the interval argument in the proof; the linked
research evidence checks finite ordinary zero matchings and native cycles,
not the divergent-input existence obligation.
