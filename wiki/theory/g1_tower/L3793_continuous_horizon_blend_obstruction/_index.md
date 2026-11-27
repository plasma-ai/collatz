---
name: theory/g1_tower/L3793_continuous_horizon_blend_obstruction
desc: No continuous asymptotic blend of finitely many exact arithmetic horizons supplies a generalized-edge potential.
tags: []
sources: []
id: L3793
statement: |
  Fix h>=1 and 0<epsilon<1 and use the generalized edge weights and finite
  return/access functions R_r and I_r defined in L3792. For any finite
  lists of positive integer horizons r_i and q_j, define for m>1 prime
  to 6 the vector Z(m)=(R_(r_i)(m)/log_2 m, I_(q_j)(m)/log_2 m).
  There are no finite real A, finite-valued function V on the positive
  integers prime to 6, and real-valued function F continuous on the closure
  of {Z(m)} such that V(m)/log_2 m=F(Z(m))+o(1) as m tends to infinity
  and w(m,n)<=A+V(m)-V(n) for every generalized edge. This includes finite
  affine blends with log_2 m and continuous positively homogeneous min/max
  combinations with an o(log m) error. It does not exclude a growing
  horizon, discontinuous arithmetic profile dependence, or the uniform
  cycle-loss bound itself.
status: proved
tier: 0
depends_on: [L3792]
created: 2026-10-27T19:45:00Z
updated: 2026-10-27T19:54:03Z
---

# theory/g1_tower/L3793_continuous_horizon_blend_obstruction

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3793_continuous_horizon_blend_obstruction/_proof|_proof]]: Two ordered limits force contradictory values at a common finite-horizon profile.

***

**Dependency roles.** [[theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/_index|L3792 supplies the finite values, integral polynomial families and four asymptotic profiles]].
The [proof](_proof.md) first fixes the degree and takes a clock limit,
then lets the degree grow. Both normalized feature families approach one
point, at which continuity would require a value at least one and at most
epsilon. No dimension-dependent constant is passed through the second limit.

**Standing.** Author-recorded proof, tier 0. No independent review or formal verification.

**How to verify.** Check the two path inequalities and the order of limits
in the proof; the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/evidence/_index|finite controls]]
check its inherited identities, not continuity or unrestricted optimization.

## Roadmap

The stated obstruction is closed at author standing.
[[theory/g1_tower/L3789_uniform_separated_cycle_loss/_index|The full-history loss supplier]]
remains open; this theorem is not a refutation of it or of L527.
