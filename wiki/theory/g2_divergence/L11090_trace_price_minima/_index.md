---
name: theory/g2_divergence/L11090_trace_price_minima
title: "Two exact minima on one original source"
desc: "Two exact minima on one original source. Exact scope and author standing."
tags: []
sources: []
id: L11090
statement: |
  For a positive ordinary path 128*y_(n+1)=243*y_n+115*e_n
  with initial word 0110 and y_0=106 modulo 115, take h=2,K=1,
  ell=4 and Lambda={(v,w,-w):v,w in Z}. Set q=59049*v+14720*w,
  u=(v*y_3+w*y_2-w*y_1)/128, Q=|v|+|w| and
  P=A*|q|+Q/243, where A=Xi*243/128^4 and
  Xi>=y_0+(115/243)*[(128/243)+(128/243)^2].
  If A>73769/243, u(Lambda)=Z and the minimum over u!=0 is
  73769/243, attained at (14720,-59049,59049), with q=0,u=-115.
  The minimum over q!=0,u!=0 is A+485/27, attained at
  (-871,3494,-3494), with q=1. Every u=1 vector has q=37
  modulo 115 and price at least 37*A. Thus minimizing the
  nonzero source price cannot be restricted to an image generator.
  The retained 254-digit trace source satisfies these hypotheses.
status: proved
tier: 0
depends_on: ["L11084"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:23:23Z
---

# Two exact minima on one original source

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11090_trace_price_minima/_proof|_proof]]: Complete author argument, exact dependencies and limitations.

***

**Standing.** Complete author argument, tier 0. No independent review or
Lean warrant is claimed. No literal exclusion or L528 solution follows.

The [complete argument](_proof.md) gives the hypotheses, deductions and
limitations. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|shared evidence page specifies the runnable finite checks]].
The written proof carries the universal conclusions.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/quotient_prices|quotient-price construction retains all nonzero source and real images]],
while [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/endpoint_limits|the endpoint account separates exact barriers from the open arithmetic supplier]].

## Roadmap

The stated result is closed at author standing. The selected infinite
source-price bound and unrestricted-H2 coverage remain open.
