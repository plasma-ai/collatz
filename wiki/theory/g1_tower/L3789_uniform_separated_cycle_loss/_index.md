---
name: theory/g1_tower/L3789_uniform_separated_cycle_loss
desc: Open uniform bound on the mean charged loss of positive separated generalized integer cycles.
tags: []
sources: []
id: L3789
statement: |
  There exist an integer h>=1 and a finite real A>=0 such that every cycle
  2^K_i m_(i+1)=3^D_i m_i+C_i (0<=i<t, m_t=m_0), where t>=1,
  D_i,K_i are integers at least h and all m_i,C_i are positive integers prime to 6, satisfies
  ((99/100)sum_i K_i-sum_i log_2 C_i)/t<=A.
  The bound is uniform in the period, all banks, exponents and coefficients.
  No actual-word hypothesis is imposed on this generalized class.
status: open
depends_on: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T19:54:03Z
---

# theory/g1_tower/L3789_uniform_separated_cycle_loss

[[theory/g1_tower/_index|..]]

***

[[theory/g1_tower/L3787_separated_loss_cycle_equivalence/_index|L3787 identifies this with the source-one separated loss supplier]]. [[theory/g1_tower/L3786_paid_h_separated_normal_form/_index|L3786 pays the normalization needed by actual deep chains]]. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/_index|conditional application]] shows why this bound for even one h would imply L527. [[theory/g1_tower/L3790_positive_generalized_cycle_loss/_index|L3790 forces A>8.8 when h<=10]], but does not refute the existence of some finite A. The claim is not identified as equivalent to L527 or as a strictly weaker keystone.

**Standing.** Open. No proof, refutation, or verification tier is claimed.

**How to verify.** The linked research account states the exact missing estimate and its controls.

## Roadmap

Prove the uniform bound for at least one fixed h, or construct an unbounded
cycle-mean family for each h. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/_index|retained 17-edge cycle]]
forces A>109/10 at h=2 but supplies no unbounded family.
[[theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/_index|Exact fixed-horizon return and access potentials fail]],
as do [[theory/g1_tower/L3793_continuous_horizon_blend_obstruction/_index|continuous blends of finitely many such values]].
The penalized full-history potential and the cofinal coherent-tree estimate
remain open alternatives. None of these scoped failures refutes this claim.
