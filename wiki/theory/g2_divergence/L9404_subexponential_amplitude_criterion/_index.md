---
name: theory/g2_divergence/L9404_subexponential_amplitude_criterion
title: "Ordinary divergence is equivalent to subexponential amplitude"
desc: "The monotone shifted amplitude has polynomial growth on a divergent positive orbit and positive exponential rate on an eventually periodic one."
tags: []
sources: []
id: L9404
statement: |
  For a positive ordinary shortcut Collatz orbit x_t=T^t(n), put
  P(t)=3^q(t)/2^t and F(t)=(x_t+1)/P(t), where q(t) counts
  odd clocks before t. Then F is nondecreasing and
  F(t)=n+1+sum_{0<=s<t, x_s even}2^s/3^q(s).
  If x tends to infinity, n+1<=F(t)<=C_n(t+1)^(1/3) for some C_n.
  Otherwise x is eventually periodic, and if its eventual cycle has
  length h and b odd clocks then lim log F(t)/t=log2-(b/h)log3>0.
  Thus x tends to infinity iff liminf log F(t)/t=0.
  For a divergent positive source x and any positive ordinary output y,
  y diverges iff liminf log(F_y(t)/F_x(t))/t<=0.
status: proved
tier: 0
depends_on: [L9383]
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:10:19Z
---

# Ordinary divergence is equivalent to subexponential amplitude

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9404_subexponential_amplitude_criterion/_proof|_proof]]: The monotone shifted amplitude has polynomial growth on a divergent positive orbit and positive exponential rate on an eventually periodic one.

***

**Standing.** Author-recorded proof, tier 0. The
[proof](_proof.md) uses
[[theory/g2_divergence/L9383_sublinear_odd_count_loss/_index|L9383's distinct-positive-integer harmonic estimate and positive-cycle deficit]].

**Construction role.**
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/amplitude|The amplitude analysis distinguishes this exact divergence criterion from the stronger bounded-ratio supplier]].
It does not give H2 or construct a suitable smaller output.

## Roadmap

The criterion is proved at author standing. Supplying it for one proper
paid output at every hypothetical least divergent H2 original remains open.
