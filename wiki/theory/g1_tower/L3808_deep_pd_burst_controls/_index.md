---
name: theory/g1_tower/L3808_deep_pd_burst_controls
desc: Actual deep pd departures from normalized bank one have unbounded ternary-to-binary clock ratio, and arbitrary finite deep continuations can be phase-compatible.
tags: []
sources: []
id: L3808
statement: |
  For every integer K>=6 there is an even D>=2^(K-1) such that
  3^D=-7+2^K modulo 2^(K+1). Put d=d_prime=K-3,
  z=D-1, v=D-K+2, x_0=2^d 3^v-1 and m_prime=(3^D+7)/2^K.
  The positive ordinary shortcut orbit of x_0 has an initial odd run
  of length d and subsequent complete parity stretch 010. Its normalized
  edge is 2^K m_prime=3^D+7, both endpoint depths equal K-3,
  and m_prime is prime to six. This edge is pd, obeys
  7^1000<=2^(951K), and D/K tends to infinity in this family.
  For any finite d_1,...,d_r>=3 there is also one positive ordinary
  source realizing successive 010 stretches separated by these exact odd
  run depths, with tolls seven and phases joined without resets.
  The original source and its initial phase may change with the finite word;
  no infinite fixed-source path or counterexample to L527 is asserted.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:10:00Z
updated: 2026-10-28T15:14:49Z
---

# theory/g1_tower/L3808_deep_pd_burst_controls

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3808_deep_pd_burst_controls/_proof|_proof]]: Actual deep pd departures from normalized bank one have unbounded ternary-to-binary clock ratio, and arbitrary finite deep continuations can be phase-compatible.

***

The [proof](_proof.md) establishes this statement at author standing. No independent review or formal verification is claimed. It does not settle L527 or L3797.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/_index|joint-cut research account]] explains the remaining whole-history gap. Its [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/evidence/_index|finite evidence]] checks controls without asserting an infinite realization.

## Roadmap

The stated implication or construction is closed at author standing. The whole-history arithmetic supplier remains open.
