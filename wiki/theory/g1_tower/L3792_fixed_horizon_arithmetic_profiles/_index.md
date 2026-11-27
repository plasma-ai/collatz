---
name: theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles
desc: Exact profiles of finite return and access optimizers on two integer polynomial families rule out fixed arithmetic lookahead.
tags: []
sources: []
id: L3792
statement: |
  Fix an integer h>=1 and a real 0<epsilon<1. On positive integers prime
  to 6, allow every edge 2^K n=3^D m+C with integers D,K>=h and positive
  C prime to 6, of weight w=(1-epsilon)K-log_2 C+epsilon log_2 m-epsilon log_2 n.
  For each positive integer r, let R_r(m) be max(0, the supremum of total
  weights of returns m->1 in at most r edges), and let I_r(m) be minus
  the supremum of total weights of accesses 1->m in at most r edges.
  Both are finite. Put a0=3^h, z=2^k, f_0=1, f_j=z f_(j-1)-a0^(j-1),
  and M_s=f_s(z)/a0^s along k->infinity with 2^k congruent to a0+1
  modulo 3^(hs+1). Put b=2^h, c=1 if h=1 and c=b-3 otherwise,
  U_0=1 and b U_j=3^d U_(j-1)+c along d->infinity with
  3^d congruent to b-c modulo 2^(hs+1). For every fixed r,s>=1 and
  sufficiently large admissible clocks, all canonical prefixes are
  positive integral banks prime to 6, with legal exponents at least h, and
  R_r(M_s)/k -> min(r,s), I_r(M_s)/k -> (1+epsilon)s,
  R_r(U_s)/(d log_2 3) -> 0, and
  I_r(U_s)/(d log_2 3) -> max(s-r,0)+epsilon*s.
  Neither R_r nor I_r can satisfy w<=A+V(m)-V(n) on every edge for
  any finite A. The profiles and failures persist for exactly-r paths,
  bounded corrections, and any fixed per-edge penalty in the optimization.
  No estimate uniform in the horizon or polynomial degree is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T19:45:00Z
updated: 2026-10-27T19:54:03Z
---

# theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/_proof|_proof]]: Fixed-dimensional minimal-component proof of the finite return and access profiles, with every prefix and coefficient paid.

[[theory/g1_tower/L3792_fixed_horizon_arithmetic_profiles/cross_profiles|cross_profiles]]: Positive rearrangements give the complementary access and return profiles without discarding any outside coefficient.

***

The [minimal-component argument](_proof.md) controls unrestricted
fixed-horizon optimizers, including every possible vanishing-component
pattern. The [positive cross identities](cross_profiles.md) complete the
four-profile table. The incoming quantity is the **negative** maximal
access weight.

**Standing.** Author-recorded proof, tier 0, importing the published
[[../library/evertse_1984_sums_of_s_units/_index|fixed-dimensional Theorem 2 of Evertse]].
There is no independent verification or formal proof.

**Significance.** [[theory/g1_tower/L3787_separated_loss_cycle_equivalence/_index|The source/cycle equivalence]]
makes a finite arithmetic potential sufficient for the separated loss
supplier. These explicit families refute two finite-horizon constructions;
they are not divergent Collatz orbits or unbounded-cycle-mean families.
[[theory/g1_tower/L3793_continuous_horizon_blend_obstruction/_index|The continuous-blend obstruction]]
also excludes combining finitely many such optimized values continuously.

**How to verify.** Read both proofs and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/evidence/_index|exact construction controls]].
Those finite controls do not prove the asymptotic optimizer statements.

## Roadmap

The stated fixed-horizon proposition is closed at author standing.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/separated_loss/finite_history/_index|A penalized full-history value and a coherent tree estimate]]
remain open repairs of the uniform supplier.
