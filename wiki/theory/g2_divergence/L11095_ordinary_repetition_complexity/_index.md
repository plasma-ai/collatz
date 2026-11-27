---
name: theory/g2_divergence/L11095_ordinary_repetition_complexity
title: "Ordinary binary paths force a complexity floor"
desc: "Ordinary binary paths force a complexity floor. Exact scope and author standing."
tags: []
sources: []
id: L11095
statement: |
  Let a>b=2^t>=2 and a,M be positive odd integers, and let one
  positive ordinary infinite binary path satisfy b*y_(n+1)=a*y_n+M*e_n.
  Equal length-m factors starting at i<j are equivalent to
  y_i=y_j mod b^m. They force b^m<=y_j-y_i<xi*(a/b)^j,
  where xi=y_0+(M/a)*sum e_k*(b/a)^k. Consequently its subword
  complexity obeys p(m)>=(log b/log(a/b))*m-O(1).
  In particular the Thue-Morse word, which has p(m)<6m, cannot
  be the complete digit word of such a path for any of
  (a,b,M)=(9,8,1),(243,128,115),(2187,2048,1).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:23:23Z
---

# Ordinary binary paths force a complexity floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11095_ordinary_repetition_complexity/_proof|_proof]]: Complete author argument, exact dependencies and limitations.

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
