---
name: theory/g1_tower/residue_lifts/L3231_proper_packet_subsum_valuations
title: "Exact valuations of proper packet subsums"
desc: "Every proper subsum of an odd compatible packet row loses terminal dyadic precision at its first missing carry; its initial segments retain the intermediate bank."
tags: []
sources: []
id: L3231
statement: |
  Let a_i,b_i be positive integers, tau_i positive odd integers, and m_i positive
  odd integers for 0<=i<=n, with 2^b_i m_(i+1)=3^a_i m_i+tau_i for i<n.
  Set A_j=sum_(i<j)a_i, B_j=sum_(i<j)b_i, M=m_0,
  X_*=3^A_n M, and X_i=3^(A_n-A_(i+1))2^B_i tau_i.
  For each nonempty proper subsum Y of X_*,X_0,...,X_(n-1), its 2-adic
  valuation is B_j, where j is the least included carry index if X_* is absent,
  and the least omitted carry index if X_* is present. In particular every
  proper subsum has valuation below B_n. The initial segment through i<j is
  3^(A_n-A_j)2^B_j m_j.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T11:02:09Z
updated: 2026-10-26T11:02:09Z
---

# Exact valuations of proper packet subsums

[[theory/g1_tower/residue_lifts/_index|..]]

[[theory/g1_tower/residue_lifts/L3231_proper_packet_subsum_valuations/_proof|_proof]]: Complete author-recorded argument for L3231, with its scope limitations.

***

**Standing.** Author-recorded, tier 0. The [complete proof](_proof.md)
has no independent review or Lean warrant. The universal conclusions rest on
the proof, not on extrapolation from finite examples.

Every proper subsum of an odd compatible packet row loses terminal dyadic precision at its first missing carry; its initial segments retain the intermediate bank.

**How to verify.** Read the proof and run the
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/evidence/_index|shared exact checks]], whose page states their
finite scope, inputs, and command. These checks confer no independent tier.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/residue_lifts/_index|whole-target sketch]] keeps the cofinal obstruction for
one positive integer open; this proposition does not prove L527.
