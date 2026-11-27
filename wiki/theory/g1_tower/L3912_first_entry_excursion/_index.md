---
name: theory/g1_tower/L3912_first_entry_excursion
desc: First entry from a smaller source forces a residue-dependent excursion, without bounding the full source price.
tags: []
sources: []
id: L3912
statement: |
  For shortcut T(x)=(3x+1)/2 on odd positive integers and x/2 on even
  ones, let x_i=T^i(n). For k>=1, let a positive integer u outside
  the finite segment {x_0,...,x_k} first meet it at x_k, and suppose
  u<x_(k-1).
  Write x=x_(k-1) and let M be the largest value on the orbit of u
  strictly before entry. If x is even, then x=4 mod6 and that orbit
  passes through (x-1)/3 immediately before entry. If x is odd, then
  M>=6x+2 when x=1 mod3, M>=8x+2 when x=0 mod3, and M>=32x+10
  when x=2 mod3. In a complete odd run of depth d>=2, entries after
  its second through d-th odd steps therefore require the 32x+10
  bound, and no first entry is possible immediately after the following
  even step. The result imposes no odd-count or clock bound on the donor.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:15:06Z
updated: 2026-10-28T01:15:06Z
---

# theory/g1_tower/L3912_first_entry_excursion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3912_first_entry_excursion/_proof|_proof]]: Proof from the two ordinary integer predecessors and the excluded multiples of three.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is elementary
and has not been independently reviewed or formally verified.

This is an entry-height constraint, not a lower bound on the full
original-source price. The
[[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/finite_controls|literal finite contractions]] have large entry excursions
and prices below one. Thus the bound does not exclude replacing heads
at later H1 windows.

First entry into the entire original orbit is a special case. The finite
segment statement also applies to the retained displayed arcs without
assuming anything about either orbit after their merger.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/mixed_completion/evidence/_index|shared evidence]] checks all smaller-source pairs through
n=1000 and the displayed large-word controls. The written proof carries
the unrestricted quantifiers.

## Roadmap

The stated entry bound is closed at author standing. An implication from
entry geometry to fixed-H1 source admission remains unproved.
