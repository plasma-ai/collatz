---
name: theory/g2_divergence/L4843_fixed_word_lag_collision
title: "A fixed-word integer equation for lag collisions"
desc: "Every equal lag displacement is an affine integer equation with odd nonzero determinant; this gives a span-dependent size bound without a logarithmic mass converse."
tags: []
sources: []
id: L4843
statement: |
  For T_(a,c)(x)=x/2 when x is even and (ax+c)/2 when odd,
  where a>=3 is odd and c is either 1 or -1, let x_t be an integer history.
  Fix g,h>=1. Write (e_h,c_h) for the affine data of its first h steps
  from t, (e_g,c_g) for its first g steps, and (e_prime,c_prime)
  for the h steps starting at t+g, so a length-m block sends x to
  (a^e x+c_m)/2^m. Define
  D=2^g a^(e_h)+a^(e_g) 2^h-2^(g+h)-a^(e_g+e_prime) and
  Num=(a^(e_prime)-2^h)c_g+2^g(c_prime-c_h).
  Then x_(t+h)-x_t=x_(t+g+h)-x_(t+g) if and only if x_t D=Num.
  The integer D is odd and nonzero. Every collision with x_t>0 obeys
  x_t<=4(2a)^(g+h). On a distinct-state history its nonzero displacement
  must encounter an opposite-parity pair during the g forward pair steps.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:47:37Z
updated: 2026-10-28T00:49:07Z
---

# A fixed-word integer equation for lag collisions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4843_fixed_word_lag_collision/_proof|_proof]]: Author proof of L4843: Every equal lag displacement is an affine integer equation with odd nonzero determinant; this gives a span-dependent size bound without a logarithmic mass converse.

***

**Standing.** Author-recorded proof, tier 0; no independent examination or formal verification.

This is a direct affine-word calculation. [[theory/g2_divergence/L4823_lag_collision_price_and_finite_lifts/_index|The logarithmic-mass collision price is only a necessary aggregate condition]]; no per-pair supply or converse is claimed.

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/packet_reset/_index|The packet construction states the remaining permanent mass payment]]. [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/packet_reset/evidence/_index|Exact integer and rational evidence replays the finite controls]].

## Roadmap

This result supplies identities or necessary constraints and does not prove L528 or its logarithmic supplier.
