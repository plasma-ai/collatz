---
name: theory/g2_divergence/L4790_power_aligned_support
title: "Paid auxiliary values on a power-aligned support"
desc: A diagonal monomial support retains the original power and yields a paid integer bound in its width, coefficients and source core, conditional on nonvanishing.
tags: []
sources: []
id: L4790
statement: |
  Fix positive integers o,t,m,c_0, an integer nu>=0, and
  a=3^o>b=2^t. Let Y_m in Z[X] have degree less than m and
  v_2(Y_m(b/a)+c_0*3^nu)>=tm. Let S be a finite nonempty set of
  nonnegative pairs (i,j), and P=sum_S c_ij X^i Y^j in Z[X,Y]
  satisfy P(X,Y_m(X))=0 modulo X^m. Write L_-=min_S(nu*j-o*i)
  and L_+=max_S(nu*j-o*i), I=max_S i, K=max_S j, C=sum_S |c_ij|.
  Then J=3^(-L_-)P(b/a,-c_0*3^nu) is an integer divisible by b^m.
  If J is nonzero, b^m<=sum_S |c_ij| c_0^j b^i 3^(nu*j-o*i-L_-)
  <=C b^I c_0^K 3^(L_+-L_-). No nonvanishing or small-coefficient
  conclusion is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T15:03:48Z
---

# Paid auxiliary values on a power-aligned support

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4790_power_aligned_support/_proof|_proof]]: Complete author argument with its scope and coefficient costs.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
verification or Lean warrant is claimed. The [proof](_proof.md) establishes
exactly the statement above.



**Research role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/_index|The paid auxiliary construction]]
uses this result with its coefficient and coverage obligations still open.

## Roadmap

The stated implication is proved at author standing. It does not provide
a uniform coefficient bound or prove L528.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/_index|finite exact evidence]] checks the indicated
instances and controls; it is not a verification of an asymptotic supplier.
