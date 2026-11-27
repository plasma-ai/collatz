---
name: theory/g2_divergence/L9394_bernoulli_gauge_seven_drift
title: "Positive mismatch drift for Bernoulli gauge-seven input"
desc: "Independent biased input bits force positive linear level drift in the fixed gauge-seven formal chain; no assertion is made about a selected ordinary integer."
tags: []
sources: []
id: L9394
statement: |
  Fix an integer j_0, E_0 in Z[1/3], and rho with 1/2<rho<1.
  In the formal gauge-seven chain, read independent Bernoulli(rho)
  bits e_t, put delta_t=(e_t+E_t) mod 2, j_(t+1)=j_t+e_t-delta_t,
  and use E'=(E+3^j-7)/2, 3E/2, 3(E+3^j)/2, (E-7)/2
  on branches 00,11,10,01 respectively. Parity of an odd-denominator
  rational is its image modulo 2. If M_t counts mismatches before t,
  then almost surely liminf M_t/t >= (1-rho)/3,
  (j_t-j_0)/M_t tends to 2rho-1, and
  liminf j_t/t >= (2rho-1)(1-rho)/3 > 0.
  This is a theorem for the specified probability law, not for one
  fixed ordinary source orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T10:12:00Z
updated: 2026-10-28T10:24:48Z
---

# Positive mismatch drift for Bernoulli gauge-seven input

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9394_bernoulli_gauge_seven_drift/_proof|_proof]]: A three-clock residue bound forces mismatches with positive frequency, and mismatch times select fresh independent input bits.

***

**Standing.** Author-recorded proof, tier 0. The
[argument](_proof.md) has no independent examination or Lean warrant.

**Scope.** Biased iid input does not establish a sampling law for a fixed integer after its seed is known. The theorem neither supplies nor rules out an ordinary transport path.

## Roadmap

The stated result is proved at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/ordinary_completion|ordinary-completion sketch states the remaining construction obligations]].
The shared
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|executable evidence replays the exact witnesses and controls]]
from retained inputs; passing it confers no verification tier.
