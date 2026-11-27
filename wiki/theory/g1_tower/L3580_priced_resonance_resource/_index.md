---
name: theory/g1_tower/L3580_priced_resonance_resource
desc: Finite priced positive-offset records and exact rational-pole asymptotics, using only a fixed-dimensional Evertse inequality.
tags: []
sources: []
id: L3580
statement: |
  Assume Evertse 1984 Theorem 2. For kappa>0 and positive odd M,
  Pi_kappa(M)=sup_{a>=0,c>=1 odd}(v2(3^a M+c)-log2(c)-kappa*a) is finite, and
  only finitely many pairs (a,K) with the least positive offset c giving exact
  valuation K have K-log2(c)-kappa*a>1. The coefficient one on log2(c) is
  necessary among smaller uniform coefficients. For fixed h>=0 and positive odd
  C prime to 3, the integer members M_N=(2^N-C)/3^h satisfy
  Pi_kappa(M_N)=N-log2(C)-kappa*h eventually. For fixed positive odd B and h>=0,
  the integer members (2^N+B)/3^h instead satisfy Pi_kappa=o(N). No effective
  threshold is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:38:52Z
updated: 2026-10-26T16:47:02Z
---

# theory/g1_tower/L3580_priced_resonance_resource

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3580_priced_resonance_resource/_proof|_proof]]: Fixed-dimensional source specialization, finiteness, and the two pole asymptotics.

***

**Standing.** Author-recorded, tier 0. The [argument](_proof.md) has not
been independently reviewed or formally verified. Its source premises and
scope are stated explicitly. This is not a proof of L527.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/finite_boundaries/evidence/_index|shared finite evidence at its declared scope]].
Finite computations do not establish the all-parameter claims.

## Roadmap

The stated proposition is proved at author standing. The
[[research/spine_potential/g1_tower_kill_l527/finite_boundaries/_index|whole-target supplier sketch]] still needs an arithmetic
estimate on one original positive integer H1 orbit. No cofinal H1 supplier
or strictly weaker keystone follows from this proposition.
