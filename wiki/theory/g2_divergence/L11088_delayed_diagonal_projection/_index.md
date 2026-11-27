---
name: theory/g2_divergence/L11088_delayed_diagonal_projection
title: "Paid delay and integral diagonal projection"
desc: "Paid delay and integral diagonal projection. Exact scope and author standing."
tags: []
sources: []
id: L11088
statement: |
  Let a>b>=2 be coprime integers. For a positive ordinary binary
  affine path b*y_(j+1)=a*y_j+M*e_j with r=a/b in (1,3),
  c=M/(a-b)>0 and xi>=1, choose n>=1 and m>=1 with
  r^m*(r-1)^n>c*2^(n-1). Then every Delta^d y_m, 1<=d<=n,
  is positive. At h=m+n-1 the diagonal polynomials
  D_d=X^(n-d)(1-X)^d form an integral unimodular basis of
  (1-X)Z[X] of degree at most n. If B=(1-X)sum alpha_j X^j,
  its diagonal coefficients are c_d=sum_(j=0)^(n-d)
  alpha_j*binom(n-1-j,d-1). Complete coefficient content is
  preserved. A nonnegative diagonal contact combination of mass H
  has full price at most H*[xi*r^m*max_(1<=d<=n)(r-1)^d/b^K
  +c*2^(n-1)/a^K]. For n=2K and 1<r<2 the value and tail
  geometric factors at the least such delay are 4b/(a-b)^2
  and 4/a. This proves eligibility and cost, not face existence.
status: proved
tier: 0
depends_on: ["L11084", "L11079", "L11086"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:00:56Z
---

# Paid delay and integral diagonal projection

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11088_delayed_diagonal_projection/_proof|_proof]]: Complete argument, controls and exact limitations.

***

**Standing.** Complete author argument, tier 0. No independent review or
Lean warrant is claimed. This result does not settle L528 or any whole
literal language.

Read the [complete argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|shared evidence reconstructs the exact finite witnesses and source prices]].
The written argument, rather than finite enumeration, carries the universal
and limiting deductions.

**Research role.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/_index|selected-source sketch retains the missing nonzero quotient price and unrestricted-H2 bridge]].

## Roadmap

The stated result is closed at author standing. The general ordinary-source
supplier remains open.
