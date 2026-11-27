---
name: theory/g1_tower/L8899_thin_cone_mixed_contacts
title: "Paid value and derivative contacts in a thin cone"
desc: "A second homogeneous contact condition is affordable for G=o(S), but does not price the leading coefficient or the nonzero residual class required by a conjugate argument."
tags: []
sources: []
id: L8899
statement: |
  Use the complete source F,f,q of L8897, with the stronger assumption
  G_j=o(S_j). For every sufficiently large integer L and K=floor(13L/10),
  there exists a nonzero integral polynomial P with X,Y degrees at most L,
  Z-degree at most two and coefficient height at most L^140, such that
  P(X,Y,F) has total order at least 2K and P_Z(X,Y,F) at least K.
  After removing the maximal common (Y-2)^t factor, specializing Y=2,
  and removing the maximal common (3X-2)^s factor, the resulting
  Q has nonzero image V(Z)=3^(L-s)Q(2/3,Z), value contact at least
  T=2K-s and derivative contact at least K-s at f(2/3). Its literal
  cost W=sum_(k,a)|Q_(k,a)|2^a3^(L-s-a) satisfies
  T-log_2 W>=(8/5-log_2 3)L-O(log L).
  No leading-unit, root-clustering, nonsquare-discriminant, or bank-escape
  conclusion is asserted.
status: proved
tier: 0
depends_on: ["L8897"]
created: 2026-10-28T10:15:00Z
updated: 2026-10-28T10:22:16Z
---

# Paid value and derivative contacts in a thin cone

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8899_thin_cone_mixed_contacts/_proof|_proof]]: A second homogeneous contact condition is affordable for G=o(S), but does not price the leading coefficient or the nonzero residual class required by a conjugate argument.

***

A second homogeneous contact condition is affordable for G=o(S), but does not price the leading coefficient or the nonzero residual class required by a conjugate argument.

**Standing.** Author-recorded proof, tier 0. No independent review or Lean
proof is claimed. The [proof](_proof.md) states the complete argument.

## How to verify

Read the proof and the [[research/spine_potential/g1_tower_kill_l527/branching_specialization/specialized_arithmetic|complete-word specialization argument]]
for its exact role and the remaining original-bank escape gap. The
[[research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/_index|portable evidence]] checks finite witnesses and
controls; it does not establish infinite quantifiers by extrapolation.

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/branching_specialization/evidence/main.py
```

## Roadmap

The stated proposition has no remaining gap at its author-recorded standing.
Cofinal escape from the original integer bank remains a separate open input.
