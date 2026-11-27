---
name: theory/g2_divergence/L11080_value_zero_normal_abel_price
title: "Value-zero normal classes and their full Abel price"
desc: "An exact author result with its full primitive content and source scope."
tags: []
sources: []
id: L11080
statement: |
  In the notation of L11076, at h>=1 and K=h-1 the matrix with
  rows (v,s,D_0,...,D_(h-2)) has determinant
  (-1)^(h*(h+1)/2)*g^(h*(h-1)/2+sum_(t=1)^(h+1)O(t))
  /2^(h^2-h+1) times det(Delta X_(i+j+1))_(0<=i,j<h).
  A hypothetical positive divergent ordinary shortcut-three path has
  unbounded nonzero such determinants. Their complete primitive
  cofactors satisfy q=0 and 0!=u=S_0/2^(h-1) in Z. For any integer
  weighted-contact vector at h,K with q=0, write gamma in increasing
  original time and R_t=sum_(s>t)gamma_s.
  Then u=sum_(t=1)^h R_t*epsilon_(K+t)*2^(t-h-1)/g^O(K+t+1),
  and the sum of the absolute values of these terms is a full price
  between abs(u) and the midpoint price of L11076.
status: proved
tier: 0
depends_on: ["L11076", "L11077"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T07:09:13Z
---

# Value-zero normal classes and their full Abel price

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11080_value_zero_normal_abel_price/_proof|_proof]]: The complete author argument and its exact limits.

***

**Standing.** Complete author argument by Plasma AI, tier 0. No independent review or Lean warrant is claimed.

**Dependency roles.** [[theory/g2_divergence/L11076_variable_multiplier_source_price/_index|L11076 supplies actual weighted transport and the midpoint price]]. [[theory/g2_divergence/L11077_full_tape_normal_source_classes/_index|L11077 supplies the nonrationality and normal-index argument]].

**How to verify.** Read the [complete argument](_proof.md) and run the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|exact finite evidence]]. The evidence checks finite identities and witnesses; the displayed infinite deductions require the written proof.

**Research role.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/_index|selected-source price sketch]] retains the missing ordinary-source inequality, all three literal exclusions and unrestricted-H2 coverage.

## Roadmap

The stated result is closed at author standing. Its consuming infinite supplier remains open.
