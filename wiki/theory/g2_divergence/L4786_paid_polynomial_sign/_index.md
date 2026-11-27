---
name: theory/g2_divergence/L4786_paid_polynomial_sign
title: A paid two-polynomial sign criterion
desc: A determinant and a real triangle force a nonnegative approximant when both coefficient norms are paid; a fixed positive source then bounds its gain.
tags: []
sources: []
id: L4786
statement: |
  Let a>b>0 be coprime integers, x=b/a, m>=1 and 0<=d<m.
  Let F(X)=sum_(j<m) epsilon_j X^j with epsilon_j in {0,1} and F(x)>0.
  For i=1,2 let A_i,B_i in Z[X] have degree at most d and
  X^m divide B_i F-A_i. Suppose
  A_1(x)B_2(x)-A_2(x)B_1(x) is nonzero. Put L_i=||B_i||_1.
  If L_1 L_2 < (1-x)^2 F(x) a^(2(m-d))/b^m,
  at least one ratio A_i(x)/B_i(x) is finite and nonnegative.
  If moreover a is odd, b=2^t with t>=1, A_0,M are positive
  ordinary integers, delta=v_2(M), and
  v_2(A_0/M+F(x))>=tm-delta, then each such nonnegative pair,
  with C=max(||A_i||_1,||B_i||_1), obeys
  tm-d log_2(a)-log_2(C)<=log_2(A_0+M).
  All valuations use v_2(0)=+infinity.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:53:37Z
updated: 2026-10-28T11:53:37Z
---

# A paid two-polynomial sign criterion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4786_paid_polynomial_sign/_proof|_proof]]: Formal order gives an arithmetic determinant lower bound; a real triangle bounds two negative ratios, and a positive ordinary integer pays the source.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. There is
no independent verification or Lean warrant. The [proof](_proof.md)
is elementary and includes the full coefficient and source costs.

The criterion is sufficient, not necessary. It supplies neither
the two polynomial pairs nor an upper bound for their coefficients.
Its application to a fixed literal macro future is developed in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/_index|the coefficient-sensitive selection sketch]].
The source congruence used there is the transport in
[[theory/g2_divergence/L4783_thue_morse_macro_exclusion/_index|L4783's positive integer certificate]].

## Roadmap

The stated implication is complete at author standing. A uniform
supply of suitably small pairs, the single-direction cases, arbitrary
P5 coverage and unrestricted H2 remain open.

**How to verify.** Read the proof and run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/_index|finite fixed-source witnesses and adverse coefficient controls]].
Their finite scope does not establish the missing supplier.
