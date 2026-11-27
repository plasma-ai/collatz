---
name: theory/g1_tower/L3922_oscillatory_positional_h1
desc: An explicit positional H1 word has both macroscopic and vanishing pd-anchor depth/clock ratios, so a two-regime positional split is incomplete.
tags: []
sources: []
id: L3922
statement: |
  Define c_0=0 and c_(j+1)=c_j+d_j+1 for j>=0. Set d_j=j+3,
  except at positive powers of two, where
  d_j=max(j+3,floor(c_j/10)). Consider the infinite binary word
  1^d_0 0 1^d_1 0 ... . At each time let d(t) be its remaining
  consecutive-one count, zero at a zero letter, and f(t)=3d(t)-2t.
  Every suffix maximum of f exists, and d(t) tends to infinity
  along its pd times. The word's homogeneous factor 3^s_t/2^t
  tends to infinity. For the subsequence of run anchors that are pd,
  the depth/clock ratios have liminf zero and limsup 1/10.
  At sufficiently large powers-of-two indices j, both c_j and c_(j+1)
  are pd. This is a statement about one positional word; no ordinary
  positive integer realizing the word is asserted or excluded.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T09:37:48Z
---

# theory/g1_tower/L3922_oscillatory_positional_h1

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3922_oscillatory_positional_h1/_proof|_proof]]: Proof and scope of L3922.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has not been independently reviewed or formally verified.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/_index|occupied-source argument]] explains how this result constrains the source-descent sketch and what remains open. No whole-H1 conclusion follows.

## How to verify

Read the complete [argument](_proof.md) and run the [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/evidence/_index|shared exact evidence]] from the repository root. The finite checks exercise the stated controls and do not prove an infinite forcing assertion.

## Roadmap

The statement is closed at author standing. A paid incoming word on an arbitrary fixed H1 source remains open.
