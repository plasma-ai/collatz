---
name: theory/g2_divergence/L4406_projected_outer_basin_bounds
title: Uniform projected outer factors on complete Collatz basins
desc: Every fixed orbit reaching the 1-2 cycle has a uniformly nonzero outer normalization and bounded spatial projection error; the signed 5-7-10 cycle obeys the same control.
tags: []
sources: []
id: L4406
statement: |
  Let x_t be one positive shortcut 3x+1 orbit which eventually reaches
  the cycle 1,2. Put F_N(s,u)=sum_(t<N)s^t*u^(x_t), N>=1. With normalized
  circle measure define the time outer function
  b_N(s,u)=exp[-(1/2) integral_(T_z) ((z+s)/(z-s))*log(1+|F_N(z,u)|^2)].
  Let P_+ project onto nonnegative spatial Fourier frequencies, and set
  c_N=integral_(T_u)b_N(0,u), h_N=P_+b_N,
  C_N=P_+(b_N*F_N)-h_N*F_N. Then inf_(N>=1)c_N>0 and
  sup_(N>=1)||C_N||_(H^2(D^2))<infinity. The constants may depend on
  the fixed source and its finite preperiod. The same conclusion holds
  for a positive shortcut 3x-1 orbit whose tail, at some time, is the
  cycle 5,7,10 in that order.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:30:00Z
updated: 2026-10-26T20:35:38Z
---

# Uniform projected outer factors on complete Collatz basins

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4406_projected_outer_basin_bounds/_proof|_proof]]: A uniform spatial L1 estimate for the time outer factor gives a square-integrable logarithmic time majorant, including the preperiod and terminal terms.

***

**Standing.** Author-recorded proof, tier 0. This validates a proposed
multiplier on complete control orbits. It does not assert that an
arbitrary source reaches either cycle, or supply the uniform estimate
needed for L528.

The [proof](_proof.md) controls the projection error using a spatial
sublevel estimate at the simple zeros of the cycle polynomial. It
retains the preperiod and any unmatched terminal monomial. The
constants are uniform in prefix length, not in the starting integer.
In particular the result applies separately to every complete source
(4^j-1)/3.

The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/projected_outer|projected
outer construction]] explains how this control fits the unresolved
same-source Hardy estimate. The
[[theory/g2_divergence/L4407_projected_outer_observability/_index|source-4
counterexample]] shows why the selected pd projections alone do not
control the same error.

**How to verify.** Read the analytic proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/evidence/_index|finite
evidence]] checks the exact source, branch and projection formulas and
the source-4 witness. Its finite calculations do not prove the uniform
bound; that bound follows from the displayed integrable majorants.

## Roadmap

The stated complete-basin control is proved at author standing. Its
extension to one orbit of unknown boundedness with H2 remains open.
