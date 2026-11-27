---
name: theory/g2_divergence/L4534_monotone_normalized_slope_transport
title: "Monotone normalized slopes on a fixed integer pair"
desc: "Exact interval selection and nondecreasing bounded normalized slopes give a conditional literal divergent-H2 transport, without changing either integer source."
tags: []
sources: []
id: L4534
statement: |
  Let x_t=T^t(n) and y_s=T^s(m) be positive shortcut Collatz orbits of
  fixed ordinary positive integers. Put P_x(t)=3^A_x(t)/2^t,
  P_y(s)=3^A_y(s)/2^s, and H_x(t)=(x_t+1)/P_x(t). Prescribe increasing
  integer input anchors t_0=0 and finite nonempty sets E_j of positive
  output increments, eventually contained in {1,...,L}. Fix 0<epsilon<=M
  and Cmax>0. Suppose every finite horizon admits s_0=0, increments
  s_(j+1)-s_j in E_j, and 0<C_0<=...<=C_j<=Cmax such that
  -M<=y_sj+1-C_j P_y(s_j)H_x(t_j)<=-epsilon. Then one infinite such
  certificate exists for this same pair n,m. If x is divergent and
  either sup_t x_t/P_x(t)<infinity or log(t_j+1)=o(j), y is divergent
  with eventually bounded odd runs, hence is H2. At fixed (t,s) the
  allowed C interval is [(y_s+1+epsilon)/(P_y(s)H_x(t)),
  (y_s+1+M)/(P_y(s)H_x(t))]. A finite feasibility recursion need retain
  only the least reachable C at each clock state: maximize the least
  predecessor C with the new lower endpoint, rejecting values above
  the new upper endpoint or Cmax. For a constant C, retain instead the
  union of all pathwise interval intersections; the same fixed-source
  infinite extraction and divergence conclusion hold without a chosen
  cap, since the time-zero interval is compact.
status: proved
tier: 0
depends_on: [L4512]
created: 2026-10-27T15:55:00Z
updated: 2026-10-27T16:02:42Z
---

# Monotone normalized slopes on a fixed integer pair

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4534_monotone_normalized_slope_transport/_proof|_proof]]: Pathwise interval feasibility, finite branching, and a nonpositive reset identity give the conditional transport.

***

**Standing.** Author-recorded conditional theorem by Plasma AI, tier 0.
No independent review or unconditional L528 result is asserted.

The integer output is chosen before selecting a slope or a clock.
The theorem does not supply that integer or prove feasibility at every
horizon. Its finite-horizon hypothesis refers to one pair, with one set
of bounds, throughout.

**Dependency role.**
[[theory/g2_divergence/L4512_negative_pole_strip_transport/_index|L4512 converts the negative strip, controlled resets and clock or completion bound into literal divergence and bounded output depth]].
Increasing the normalized slope makes every reset contribution
nonpositive, so its positive-reset allowance can be zero.

## How to verify

Read the [proof](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_transport/evidence/_index|exact finite checks]]
reconstruct an actual reset and a longer certificate; those checks do
not establish the infinite feasibility hypothesis.

## Roadmap

The conditional interface is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/adaptive_transport/_index|source-selection sketch]]
leaves whole-future feasibility and original arithmetic coverage open.
