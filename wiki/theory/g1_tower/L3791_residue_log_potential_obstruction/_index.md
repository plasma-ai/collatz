---
name: theory/g1_tower/L3791_residue_log_potential_obstruction
desc: A logarithmic bank potential with finitely many residue-dependent slopes cannot bound every generalized reset edge.
tags: []
sources: []
id: L3791
statement: |
  Fix integers h>=1, Q>=1 and epsilon=1/100. There are no finite A and finite
  nonnegative Phi on the positive integers prime to 6 that both satisfy
  e<=A+Phi(m)-Phi(n) for every edge 2^K n=3^D m+C with integers D,K>=h
  and positive m,n,C prime to 6, where
  e=(1-epsilon)K-log_2 C+epsilon log_2 m-epsilon log_2 n,
  and satisfy Phi(m)=kappa_r log_2 m+o(log m) along every admissible
  residue class r modulo Q for some real slopes kappa_r.
  An arbitrary arithmetic potential without those asymptotic slopes is not excluded.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:48:59Z
updated: 2026-10-27T17:48:59Z
---

# theory/g1_tower/L3791_residue_log_potential_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3791_residue_log_potential_obstruction/_proof|_proof]]: A logarithmic bank potential with finitely many residue-dependent slopes cannot bound every generalized reset edge.

***

[[theory/g1_tower/L3787_separated_loss_cycle_equivalence/_index|L3787 makes a finite arithmetic potential equivalent to the loss supplier]]. The result excludes a specific extension of a finite bank table, while leaving potentials with unbounded within-class fluctuations open.

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification is claimed.

**How to verify.** Read the [proof](_proof.md) and replay the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/evidence/_index|exact controls with their stated finite scope]].

## Roadmap

The stated proposition is closed at author standing; the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/_index|uniform cycle-loss supplier]] remains open.
