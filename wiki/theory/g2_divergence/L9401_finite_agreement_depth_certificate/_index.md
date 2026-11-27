---
name: theory/g2_divergence/L9401_finite_agreement_depth_certificate
title: "A finite common window certifies the full output depth"
desc: "A common even endpoint and its height bound control the entire output future; cofinal joint certificates transfer divergent H2."
tags: []
sources: []
id: L9401
statement: |
  Let x_t=T^t(n), y_t=T^t(m) be positive integer orbits of the
  shortcut 3x+1 map. Put d_x(t)=v2(x_t+1),
  D_x(t)=max_{j>=0}(3d_x(t+j)-2j), and similarly for y.
  At a clock t with x_t!=y_t let L=v2(|x_t-y_t|).
  If D_x(t)<=V, V>=0, and some integer 0<=s<L has y_(t+s)
  even and (y_(t+s)+1)^3<=2^(V+2s), then D_y(t)<=V.
  Consequently, if x tends to infinity and a cofinal set of clocks
  satisfies these conditions with one finite V and also F_y(t)<=C F_x(t)
  with one finite C>0, then y is divergent H2. Here
  F_x(t)=(x_t+1)2^t/3^q_x(t), with q_x counting odd clocks before t,
  and H2 means cofinally many pd times of bounded depth, where D=3d
  defines pd. No cofinal supplier or proper output is asserted.
status: proved
tier: 0
depends_on: [L9387, L4506]
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:10:19Z
---

# A finite common window certifies the full output depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9401_finite_agreement_depth_certificate/_proof|_proof]]: A common even endpoint and its height bound control the entire output future; cofinal joint certificates transfer divergent H2.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
is a conditional consumer. It does not construct the cofinal set.

**Dependency roles.**
[[theory/g2_divergence/L9387_short_insertion_amplitude_transport/_index|L9387 transfers ordinary divergence from the cofinal amplitude bound]];
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 turns cofinally bounded full envelopes into H2]].

**Construction role.**
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/common_windows|The paid-window construction gives a literal renewal after the original bit length and identifies its missing recurrence rule]].
The full source bound is a hypothesis, even though the output bound is
certified from a finite common window.

## Roadmap

The consumer is proved at author standing. Supplying its hypotheses
cofinally on one proper paid output remains open in the linked construction.
