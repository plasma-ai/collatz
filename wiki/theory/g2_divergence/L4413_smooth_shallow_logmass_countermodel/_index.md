---
name: theory/g2_divergence/L4413_smooth_shallow_logmass_countermodel
title: Smooth shallow integer supports can have unbounded logarithmic mass
desc: The quadratic tape 4(t+5)^2+1 has depth one, the ternary height margin, smooth spatial Abel sums, and diverging logarithmic mass, but fails the exact successor equation.
tags: []
sources: []
id: L4413
statement: |
  Set x_t=4(t+5)^2+1 for t>=0, F_N=sum_(t<N)s^t*u^(x_t),
  and M_N=integral_(T^2)log(1+|F_N|^2) with normalized Haar measure.
  These are distinct positive integers with x_0=101, all
  d_t=v_2(x_t+1)=1, and x_(t+1)+1<=(3/2)(x_t+1).
  Every time is pd: d_(k+h)<=d_k+floor(2h/3) for all h>=0.
  Every fixed positive lag has |x_(t+ell)-x_t| tending to infinity.
  For each |s|<1 the series F(s,u)=sum_(t>=0)s^t*u^(x_t)
  is smooth on the entire spatial unit circle. Nevertheless
  integral|F_N|^4=2N^2-N and
  M_N>=(1/8)log(1+N/2), so M_N tends to infinity.
  The sequence is not a shortcut Collatz orbit: x_1=145
  whereas T(101)=152.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:40:00Z
updated: 2026-10-26T23:49:45Z
---

# Smooth shallow integer supports can have unbounded logarithmic mass

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4413_smooth_shallow_logmass_countermodel/_proof|_proof]]: Equality of the time and spatial pair sums forces equality of unordered pairs, giving a logarithmic-mass lower bound despite spatial smoothness.

***

**Standing.** Author-recorded countermodel theorem, tier 0.
This is one infinite integer tape with a fixed starting value.
It refutes a support-and-continuity inference, not the same-source
Collatz implication in L528.

The [proof](_proof.md) computes the exact fourth moment and the
first forcing mismatch. The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/logarithmic_supply|dyadic
quadrature argument]] shows that accurate spatial sampling also
holds for this tape and therefore supplies no mass bound by itself.

**How to verify.** The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|shared
evidence]] checks the depth, height inequality and fourth moments
at N=3,8,20,64. The proof establishes the claims at every time
and every horizon.

## Roadmap

An estimate must use more than the retained shallow supports,
height margin and boundary smoothness. Exact forcing remains
available and is not contradicted by this example.
