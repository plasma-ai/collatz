---
name: theory/g2_divergence/L4789_paid_auxiliary_values
title: "Paid polynomial values at one ordinary source"
desc: Independent polynomial values give a sign-free integer source bound; higher auxiliary degree pays the corresponding power of the complete source height.
tags: []
sources: []
id: L4789
statement: |
  Let t,m>=1 and d>=0 be integers.
  Let a>b=2^t>=2 be integers with a odd, let A_0,M be positive
  integers, and let F_m in Z[X] have degree less than m>=1 and
  v_2(A_0+M F_m(b/a))>=tm. Suppose P(X,Y)=sum_(j=0)^k P_j(X)Y^j
  has integer coefficients, k>=1, deg P_j<=d, and
  P(X,F_m(X))=0 modulo X^m. Then
  J=a^d sum_j P_j(b/a)(-A_0)^j M^(k-j) is an integer divisible by b^m,
  and |J|<=a^d C(A_0+M)^k, where C=max_j ||P_j||_1.
  If k+1 such auxiliaries have independent evaluated coefficient
  vectors, some J is nonzero. In particular two degree-at-most-d
  integer pairs (A_i,B_i) with B_i F_m=A_i modulo X^m and independent
  evaluations imply b^m<=(A_0+M)a^d max_i(||A_i||_1,||B_i||_1).
  No sign condition on the evaluations is required.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T15:03:48Z
---

# Paid polynomial values at one ordinary source

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4789_paid_auxiliary_values/_proof|_proof]]: Complete author argument with its scope and coefficient costs.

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
