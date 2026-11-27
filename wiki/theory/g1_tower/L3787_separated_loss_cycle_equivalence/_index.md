---
name: theory/g1_tower/L3787_separated_loss_cycle_equivalence
desc: The separated loss bound is equivalent to a source-one bound, a bounded mean over positive generalized cycles, and a finite arithmetic potential.
tags: []
sources: []
id: L3787
statement: |
  Fix an integer h>=1 and epsilon=1/100. An edge is
  2^K n=3^D m+C with integers D,K>=h and m,n,C positive integers prime to 6.
  For a path of t edges from M to m_t put N=sum K_i and
  R=(1-epsilon)N-log_2 M-sum log_2 C_i-epsilon log_2 m_t.
  The following are equivalent: (i) finite A>=0 and finite B(M) give
  R<=At+B(M) for all paths and sources; (ii) such a linear bound holds
  for paths from M=1 only; (iii) the mean of (1-epsilon)sum K_i-sum log_2 C_i
  over all positive integer cycles is uniformly bounded above; (iv) the
  same is true just for cycles based at one; (v) there are finite A>=0
  and a finite nonnegative function Phi on the positive integers prime to 6
  such that e<=A+Phi(m)-Phi(n) for every edge, where
  e=(1-epsilon)K-log_2 C+epsilon log_2 m-epsilon log_2 n.
  Moreover (ii) implies (i) with B independent of M. These are exactly the
  corresponding loss bounds for positive separated rows with source coefficient
  C_0, all coefficients prime to 6, opposite phase gaps at least h, first toll
  binary phase zero, and every complete-prefix binary valuation equal to the
  next phase, including the terminal valuation N. No equivalence to L527 is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T17:48:59Z
---

# theory/g1_tower/L3787_separated_loss_cycle_equivalence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3787_separated_loss_cycle_equivalence/_proof|_proof]]: The separated loss bound is equivalent to a source-one bound, a bounded mean over positive generalized cycles, and a finite arithmetic potential.

***

This is an exact reformulation of the arithmetic supplier, not an estimate for it. [[theory/g1_tower/L3789_uniform_separated_cycle_loss/_index|L3789 states the unproved uniform cycle bound]].

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

**How to verify.** Read the [proof](_proof.md) and replay the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/evidence/_index|exact controls with their stated finite scope]].

## Roadmap

The stated proposition is closed at author standing; the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/_index|uniform cycle-loss supplier]] remains open.
