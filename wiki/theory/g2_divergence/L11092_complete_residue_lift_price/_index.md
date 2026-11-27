---
name: theory/g2_divergence/L11092_complete_residue_lift_price
title: "Complete residue lifts retain the source-index cost"
desc: "Complete residue lifts retain the source-index cost. Exact scope and author standing."
tags: []
sources: []
id: L11092
statement: |
  For a finite positive ordinary binary source with a>b=2^t,
  a,M positive odd, let Lambda be its complete contact lattice,
  q(Lambda)=g*Z with g>0, u(Lambda)=gamma*Z with gamma>0,
  and P the full source price. Put m=M/gcd(a*y_0*g,M).
  For a lift q(t)=g and complete V=Lambda intersect ker q,
  Lambda_m=<m*t,V>={B:u(B)=0 mod M}, of index m in Lambda,
  and u(Lambda_m)=m*gamma*Z. If 1<=r<m, every element of
  r*t+Lambda_m has q!=0 and u!=0. For any complete basis w_i
  of Lambda_m and t=sum theta_i*w_i, integral rounding gives
  v_r=r*t-sum round(r*theta_i)*w_i and
  P(v_r)<=sum |r*theta_i-round(r*theta_i)|*P(w_i)
  <=sum P(w_i)/2. The last bound is at least m*gamma/2.
  Complete coefficient division preserves integrality and divides q,u,P
  together, but can change the residue class. The m=1 branch gives no
  nonzero residue class, and the g=0 branch gives no real-nonzero vector.
status: proved
tier: 0
depends_on: ["L11084"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T13:23:23Z
---

# Complete residue lifts retain the source-index cost

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11092_complete_residue_lift_price/_proof|_proof]]: Complete author argument, exact dependencies and limitations.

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
