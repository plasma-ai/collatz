---
name: theory/g2_divergence/L4787_polynomial_approximation_module
title: Degrees and evaluation rank of a polynomial approximation module
desc: Two polynomial generators have complementary row degrees, evaluation rank is the number of degree-eligible rows, and exact zero evaluations factor through aX-b.
tags: []
sources: []
id: L4787
statement: |
  Fix m>=1 and F in Z[X] with deg(F)<m. Let M_m be the Q[X]-module
  of pairs (A,B) satisfying A=B F modulo X^m. It has a Q[X]-basis
  V_1,V_2 with determinant X^m and distinct leading positions
  (ties between the two coordinates choose the second).
  With delta_i=max(deg(A_i),deg(B_i)), delta_1+delta_2=m and
  deg(P V_1+Q V_2)=max(deg(P)+delta_1,deg(Q)+delta_2).
  For d>=0, its subspace of pairs of degree at most d consists
  exactly of these combinations with deg(P)<=d-delta_1 and
  deg(Q)<=d-delta_2. Evaluation at any nonzero rational x has
  Q-rank equal to the number of indices i with delta_i<=d.
  Let K_d be the integer pairs in that subspace, with K_(-1)={0}.
  For coprime integers a,b with ab nonzero and x=b/a,
  ker(ev_x on K_d)=(aX-b)K_(d-1).
status: proved
tier: 0
depends_on: []
created: 2026-10-28T11:53:37Z
updated: 2026-10-28T15:03:48Z
---

# Degrees and evaluation rank of a polynomial approximation module

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4787_polynomial_approximation_module/_proof|_proof]]: Leading-position cancellation preserves the monomial determinant and gives predictable degrees; primitive linear divisibility identifies the integer evaluation kernel.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0, without
independent verification or Lean warrant. The [proof](_proof.md)
gives elementary polynomial row reduction and primitive divisibility.

This is a rational polynomial basis theorem. Clearing denominators
does not make the two resulting integer rows a saturated integer
basis, and supplies no small-height theorem. That distinction is
essential in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/_index|the positive approximation construction]],
where the sign criterion
[[theory/g2_divergence/L4786_paid_polynomial_sign/_index|L4786]]
requires coefficient bounds in addition to rank.

## Roadmap

The stated algebraic results are complete at author standing.
Coefficient bounds for two evaluated directions remain open.
[[theory/g2_divergence/L4788_unbounded_balanced_orders/_index|L4788]]
supplies unbounded balanced orders for nonrational infinite series;
it does not bound the waiting time or any integer coefficient.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/evidence/_index|exact finite module evidence]]
checks five binary prefixes, their monomial determinants,
integer row heights and the evaluation-zero factor.
