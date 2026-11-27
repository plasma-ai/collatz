---
name: theory/g1_tower/L1460_interleaved_grouping_counterexamples
desc: |
  Actual integer chains at every constant depth admit an interleaved partition
  strictly better than every two-group restart split in budget and height.
tags: []
sources: []
id: L1460
statement: |
  For every theta>=1 there is a positive odd bank M realizing three exact
  g=1 resets at constant depth theta, whose terms are
  (a^3 M,a^2,ab,b^2), a=3^theta, b=2^(theta+1). The partition
  (a^3 M+ab,a^2+b^2) has both smaller primitive budget and smaller
  normalized maximum height than each of the three partitions in which
  the bank group is a chronological prefix and the other group its suffix.
  Explicitly, put I=a^2+b^2, J=a+b, T=a^2+ab+b^2, and choose M by
  a^3 M+T=b^3 mod 2b^3, M=1 mod 3, M=b^(-1) mod I,
  M=(b-1)a^(-1) mod J, M=1 mod T. These pairwise coprime congruences
  have a positive solution. Set u=(a^2 M+b)/I. The interleaved primitive
  pair is (au,1), its budget exponent is u, and its height is au.
  The restart budget exponents are MT, b*m_1*J, b^2*m_2;
  their heights are max(a^3 M,T), max(a^2*m_1,J), a*m_2.
  All six comparisons are strict. M is allowed to vary with theta;
  this is not an infinite integer H1 realization. [map: shortcut T]
status: proved
tier: 0
depends_on: [L1459]
created: 2026-10-24T23:09:42Z
updated: 2026-10-24T23:09:39Z
---

# theory/g1_tower/L1460_interleaved_grouping_counterexamples

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L1460_interleaved_grouping_counterexamples/_proof|_proof]]: Coprime congruences enforce exact reset divisions and a primitive discount
unavailable to any chronological restart split.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) verifies
the CRT construction and all intermediate integer resets, then compares
both terms of the normalized objective for every epsilon>=0.

**Dependency role.**
[[theory/g1_tower/L1459_primitive_grouped_budget/_index|L1459 defines and
derives the primitive budget]]. The
[[theory/g1_tower/L1459_primitive_grouped_budget/evidence/_index|shared exact
evidence]] constructs the chains at depths 1,2,4,8,16 and directly iterates
their shortcut orbits. The universal construction rests on the proof.

The result refutes restart-only optimality. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_grouping|global
partition problem]] must also allow interleaved groups; no conclusion
against every such partition or against L527 follows.

## Roadmap

The finite counterexample family is closed at author standing. The
fixed-integer asymptotic problem retains its separate integrality requirement.
