---
name: theory/models_computation/burst_compression/L4478_paid_polynomial_pair_supplier
title: "A cofinal paid polynomial pair supplier for binary ramps"
desc: "A quadratic polynomial coefficient budget would buy two source-avoiding evaluated directions at the fully paid original anchor."
tags: []
sources: []
id: L4478
statement: |
  For every infinite binary sequence epsilon, for arbitrarily large n>=2
  put M=18n, d=2n, C_j=sum_{i<j}epsilon_i, q=8/9, z=128/243,
  u_h=h*(h-1)/2+C_{M+h}-C_M and A_ik(Y)=Y^u_{i-k},
  1<=i<=n and 0<=k<=d.
  There is a finite family of integral polynomial relations R with A(Y)R(Y)=0,
  component degrees at most n^2 and every coefficient of absolute value
  at most 2^(16n^2), such that the pairs (P(z),Q(z)) span Q^2,
  where r_k=9^(n^2)*R_k(8/9), Q(X)=sum_{k=0}^d r_k*q^(kM)*X^k,
  F(X)=sum_{j>=0}q^(j*(j-1)/2+C_j)*X^j and P=[QF]_(degree<=M).
status: open
depends_on: []
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T12:22:50Z
---

# A cofinal paid polynomial pair supplier for binary ramps

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4478_paid_polynomial_pair_supplier/consumer|consumer]]: The anchor at 18n pays the entire prefix and leaves a growing integer-divisibility margin.

***

**Statement.** For every infinite binary sequence epsilon, for arbitrarily large n>=2 put M=18n, d=2n, C_j=sum_{i<j}epsilon_i, q=8/9, z=128/243, u_h=h*(h-1)/2+C_{M+h}-C_M and A_ik(Y)=Y^u_{i-k}, 1<=i<=n and 0<=k<=d. There is a finite family of integral polynomial relations R with A(Y)R(Y)=0, component degrees at most n^2 and every coefficient of absolute value at most 2^(16n^2), such that the pairs (P(z),Q(z)) span Q^2, where r_k=9^(n^2)*R_k(8/9), Q(X)=sum_{k=0}^d r_k*q^(kM)*X^k, F(X)=sum_{j>=0}q^(j*(j-1)/2+C_j)*X^j and P=[QF]_(degree<=M).

**Standing.** Open. The conditional consumer is author-recorded; no uniform or cofinal supplier is proved.

**Evidence.** The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/evidence/_index|exact refinements checker]] retains the local words, complete coefficients, denominators, full evaluated gcds and finite coverage. Finite tests do not replace the infinite argument.

The [conditional consumer](consumer.md) proves that this supplier excludes
ordinary integer values of every binary-ramp series. It requires rank two
of the evaluated pairs, rather than full local-kernel spanning or a saturated
lattice basis. No implication from the earlier $M=8n$ supplier is asserted.

**Dependency roles.** [[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|L4476 gives one small relation and the degree filtration, but not this family-height bound]]. The complete prices below are derived for $M=18n$ explicitly.

## Roadmap

The missing input is a cofinal coefficient-height bound for enough relations
to escape one evaluation line. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/_index|unit-elimination repair and finite tests]] exploit the
Toeplitz structure and account for the nonunit residual. Generic determinant
bounds cost order $n^3\log n$, exceeding the quadratic budget. Even a proof
of this restricted supplier would leave arbitrary no-33 and H2 coverage open.

The [[theory/models_computation/burst_compression/L4482_odd_terminal_supplier/_index|odd terminal supplier]] is an alternative sufficient source-avoidance
condition. Its [[theory/models_computation/burst_compression/L4480_integral_forward_lift_bound/_index|forward elimination has a uniform coefficient bound]],
while the terminal integral height remains open. Neither supplier is
asserted to imply the other.

The alternative
[[theory/models_computation/burst_compression/L4492_six_paid_kernel_directions/_index|six-direction construction]]
supplies paid independent integer kernel vectors. Its exterior-polynomial
degrees can exceed this statement's degree cap, and its source pairs need
not span two dimensions, so it does not prove the supplier. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/selection|cofinal primitive-subspace selector]]
keeps the exact remaining choice and the coprime scalar counterexample
with its tested companion repair.
