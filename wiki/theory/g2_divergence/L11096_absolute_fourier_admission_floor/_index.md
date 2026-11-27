---
name: theory/g2_divergence/L11096_absolute_fourier_admission_floor
title: "Absolute Fourier admission has an exact unit floor"
desc: "Absolute Fourier admission has an exact unit floor. Exact scope and author standing."
tags: []
sources: []
id: L11096
statement: |
  Let a,M be odd integers and b=2^t>=2. For N>=1 put Q=b^N,
  c_j=-M*b^j*a^(-j-1) mod Q, and
  F_N(h)=product_(j<N)(1+exp(2*pi*i*h*c_j/Q)). The 2^N binary
  subset sums of the c_j are distinct modulo Q, and zero is
  represented only by the empty sum. Hence Q^(-1)*sum_h F_N(h)=1,
  Q^(-1)*sum_h |F_N(h)|>=1, and the same absolute sum with h=0
  omitted is at least 1-(2/b)^N. The exact admission indicator
  A_N(y) instead satisfies A_0=1 and
  A_(N+1)(y)=sum_(e in {0,1},b divides a*y+M*e)
  A_N((a*y+M*e)/b), with at most one summand. Thus for b>2 the
  absolute error majorant cannot be o(1); retaining phase gives the
  original pointwise admission recursion, not a contraction theorem.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:23:23Z
---

# Absolute Fourier admission has an exact unit floor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11096_absolute_fourier_admission_floor/_proof|_proof]]: Complete author argument, exact dependencies and limitations.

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
