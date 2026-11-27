---
name: theory/g1_tower/L3169_finite_binary_pattern_drift
desc: All-width obstruction to negative deep-step drift for bounded-below additive binary pattern energies, including bounded endpoint corrections.
tags: []
sources: []
id: L3169
statement: |
  Let T(n)=(3n+1)/2 for odd positive n and n/2 for even n. Fix a finite binary
  window width r, real weights on all r-bit words, and bounded corrections
  depending on fixed numbers of low and leading bits. Let F(n) be the weighted
  count of windows in the canonical finite LSB-first expansion, padded by r-1
  zeros at each end, plus those corrections. If F is bounded below and
  F(Tn)-F(n)<=p-1 for every n with v2(n+1)>=s, for some finite s, then p>=1.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T16:38:50Z
updated: 2026-10-26T16:47:02Z
---

# theory/g1_tower/L3169_finite_binary_pattern_drift

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3169_finite_binary_pattern_drift/_proof|_proof]]: Finite-pattern averages, periodic unit words, and the all-width lower drift bound.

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
