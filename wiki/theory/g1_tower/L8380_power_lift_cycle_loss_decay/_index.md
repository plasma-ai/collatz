---
name: theory/g1_tower/L8380_power_lift_cycle_loss_decay
desc: A common integer power lift of a positive generalized cycle preserves the natural coprimality domain and strictly decreases its mean charged loss.
tags: []
sources: []
id: L8380
statement: |
  Let q>=3 be an odd integer, s in {-1,1}, t>=1, and
  2^K_i m_(i+1)=q^D_i m_i+s C_i be a closed cycle with
  m_t=m_0, D_i,K_i>=1, and all m_i,C_i positive integers prime to 2q.
  Put mu=((99/100)sum_i K_i-sum_i log_2 C_i)/t.
  For every integer r>=1, the banks m_i^r, exponents rD_i,rK_i,
  and tolls C_i(r)=abs((2^K_i m_(i+1))^r-(q^D_i m_i)^r)
  form a cycle with the same q and s in the same coprimality domain.
  Its mean charged loss satisfies
  mu_r<=mu-(r-1)((sum_i K_i)/(100t)+(sum_i log_2 m_i)/t).
  In particular mu_r tends to minus infinity as r tends to infinity,
  even though the minimum exponent tends to infinity.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:20:00Z
updated: 2026-10-27T19:21:11Z
---

# theory/g1_tower/L8380_power_lift_cycle_loss_decay

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8380_power_lift_cycle_loss_decay/_proof|_proof]]: Factor the difference of powers and retain its first positive summand to charge the common-power lift.

***

This excludes a common power lift as a way to turn one finite generalized-cycle
loss record into an unbounded family. It does not bound arbitrary cycles or
exclude nonhomogeneous constructions. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/small_toll_cycles/_index|small-toll cycle searches supply concrete native and control fixtures]].

**Standing.** Author-recorded proof, tier 0. No independent verification or
formalization is claimed.

**How to verify.** Read the [elementary proof](_proof.md). The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/small_toll_cycles/evidence/_index|cycle evidence checks finite power lifts and the exact toll inequality]],
without treating those samples as the proof of the universal statement.

## Roadmap

The stated common-power construction is settled at author standing. Uniform
loss over arbitrary positive generalized cycles remains open.
