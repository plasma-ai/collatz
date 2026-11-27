---
name: theory/g2_divergence/L11082_anchored_affine_source_price
title: "The affine source image and an optimal anchored Abel price"
desc: "An exact author result with its full primitive content and source scope."
tags: []
sources: []
id: L11082
statement: |
  On one fixed positive ordinary path of L11076, let Lambda be
  the full weighted-contact kernel, Q generate q(Lambda), and delta
  generate u(Lambda intersect ker q). In rank two the image (q,u) has
  generators (Q,rho),(0,delta), 0<=rho<delta, and index Q*delta,
  with integral lifts and the double kernel retained. For Z_t=X_(K+t),
  gamma in increasing original time, R_t=sum_(s>t)gamma_s and
  F=2^(-h-K-1), every anchor j gives
  u=F*(q*Z_j+sum_(t=1)^h (R_t-q*1_(t<j))*Delta Z_t).
  The triangle price P_j is minimized at an endpoint where Z is smallest,
  and abs(u)<=min_j P_j<=P_var, including q!=0. The rank-one,
  vertical, zero-image and singular-contact branches use their actual
  ranks and make no division by a zero index.
status: proved
tier: 0
depends_on: ["L11076"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:09:13Z
---

# The affine source image and an optimal anchored Abel price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11082_anchored_affine_source_price/_proof|_proof]]: The complete author argument and its exact limits.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/L11076_variable_multiplier_source_price/_index|L11076 supplies actual weighted transport and the midpoint price]].

**How to verify.** Read the [complete argument](_proof.md) and run the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|exact finite evidence]]. The evidence checks finite identities and witnesses; the displayed infinite deductions require the written proof.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/_index|selected-source price sketch]] retains the missing ordinary-source inequality, all three literal exclusions and unrestricted-H2 coverage.

## Roadmap

The stated result is closed at author standing. Its consuming infinite supplier remains open.
