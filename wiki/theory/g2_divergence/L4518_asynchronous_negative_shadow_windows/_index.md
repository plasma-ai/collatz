---
name: theory/g2_divergence/L4518_asynchronous_negative_shadow_windows
title: "Rational windows around an already expanding output"
desc: "A uniformly expanding bounded-run output admits arbitrarily long reset-free rational negative-gap windows against any divergent H2 input."
tags: []
sources: []
id: L4518
statement: |
  Let x_t be an ordinary positive divergent shortcut 3x+1 orbit
  with cofinal pd anchors of depth at most V. Let y_s be an already
  given positive integer orbit. Suppose A>0,rho>1 and an integer R>=0
  satisfy P_y(s+i)/P_y(s)>=A*rho^i for all s,i>=0 and every odd run
  of y has length at most R. Set e=(2/3)^R and M=1/(2*A*(rho-1)).
  For any prescribed cofinal output cuts s_j and finite lengths N_j,
  there are strictly increasing cofinal input pd cuts t_j and rational
  positive slopes a_j such that the exact affine branch transport on
  each synchronous window of length N_j has every pole gap in
  [-M-e/2,-e/2]. The original normalized starting coefficients satisfy
  C_j=a_j*P_x(t_j)/P_y(s_j)<=K_y(infinity)/(x_0+1), where
  K_y(infinity)=lim_s (y_s+1)/P_y(s)<infinity. No reset is needed
  inside a window and the ordinary output source is unchanged.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:50:24Z
---

# Rational windows around an already expanding output

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4518_asynchronous_negative_shadow_windows/_proof|_proof]]: A uniformly expanding bounded-run output admits arbitrarily long reset-free rational negative-gap windows against any divergent H2 input.

***

**Standing.** Author-recorded proof, tier 0. No independent review is asserted.

The output hypotheses already imply divergent H2 behavior. Arbitrarily long windows around such an output do not construct a source with smaller ordinary or completed height.

## Conventions

Here $T(x)=x/2$ for even integers and $(3x+1)/2$ for odd integers,
$P_x(t)=3^{O_x(t)}/2^t$, and $d_t=v_2(x_t+1)$. An input time $t$
is pd when $3d_{t+h}-2h\le3d_t$ for every $h\ge0$.
H2 means cofinally many such times with one fixed depth bound.
The pole gap of an affine relation is
$\delta=y+1-a(x+1)$; exact transport means composing that relation
with the actual input and output affine branches at each step.

## How to verify

The [proof](_proof.md) gives the exact argument and its scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared evidence]] recomputes the associated finite controls;
it does not establish an ordinary divergent input or the missing source supplier.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|whole-target descent sketch]] still requires an ordinary output
with the stated source budget and cofinal depth control for arbitrary H2 input.
