---
name: theory/g2_divergence/L4804_graph_lag_collision_energy
title: "Logarithmic mass requires growing normalized lag-collision energy"
desc: "An exact fourth-moment formula gives a necessary mass condition, while distinct shallow parity words already collide on the complete source 27."
tags: []
sources: []
id: L4804
statement: |
  For any nonnegative integer sequence x_0,...,x_(N-1), set
  F_N=sum_(t<N)s^t u^x_t, M_N=integral log(1+|F_N|^2), E4=integral |F_N|^4, and
  r_d(b)=#{t<N-d:x_(t+d)-x_t=b}. Then
  E4=N^2+2 sum_(d=1)^(N-1)sum_b r_d(b)^2
  =2N^2-N+4 sum_(d,b) binomial(r_d(b),2), and
  M_N>=N^2 log(1+N/2)/(4E4).
  Thus bounded M_(N_j)<=C on N_j tending to infinity forces
  E4(N_j)/N_j^2>=log(1+N_j/2)/(4C) tending to infinity.
  For actual shortcut 3x+1 states with the same length-d parity word,
  equal lag-d differences imply equal initial states. This fails across
  different words even at full shallow pd starts: source 27 has
  x_56=61,x_58=46,x_64=20,x_66=5 and equal lag-two differences -15.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T09:26:53Z
---

# Logarithmic mass requires growing normalized lag-collision energy

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4804_graph_lag_collision_energy/_proof|_proof]]: An exact fourth-moment formula gives a necessary mass condition, while distinct shallow parity words already collide on the complete source 27.

***

**Standing.** Author-recorded proof, tier 0; no independent examination
or formal verification is claimed. This is a scoped result for the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/_index|same-source mixed logarithmic construction]],
not a proof or refutation of its uniform estimate or of L528.

The [proof](_proof.md) gives the exact hypotheses and all deductions.
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|local evidence]] records the finite
arithmetic controls and any required interval calculation separately
from the infinite reasoning.

## Roadmap

The stated proposition is complete at author standing. Its application
to the uniform mass supplier remains open on the linked research page.
