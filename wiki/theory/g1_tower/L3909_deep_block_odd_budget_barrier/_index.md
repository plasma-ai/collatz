---
name: theory/g1_tower/L3909_deep_block_odd_budget_barrier
desc: Deep run and shallow burst blocks require every smaller common-future source to exceed the original odd count by more than v3(n).
tags: []
sources: []
id: L3909
statement: |
  For shortcut T, let an ordinary positive integer n realize a finite
  word w formed by concatenating blocks 1^D0 with D>=3 and 1^D010
  with D>=4. Write t=|w|, s for its odd count, and q=v3(n).
  For every positive integer u and L>=0, if T^L(u)=T^t(n) and
  the length-L parity word of u has S<=s+q odd letters, then u>=n.
  There is no restriction on L, inverse padding, or bank cost.
status: proved
tier: 0
depends_on: [L3904]
created: 2026-10-27T23:03:38Z
updated: 2026-10-27T23:10:57Z
---

# theory/g1_tower/L3909_deep_block_odd_budget_barrier

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3909_deep_block_odd_budget_barrier/_proof|_proof]]: Proof with exact source, conductor and scope qualifications.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) has
not been independently reviewed or formally verified.

The result restricts the odd budget of a smaller source; it does not exclude arbitrary odd excess or assert an infinite ordinary realization of these block words.

The [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/_index|changing-head construction]] explains the role in
the source-descent sketch. Its [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/multiwindow_transport/growing_banks/changing_heads/evidence/_index|executable evidence]]
checks finite identities and certificates. The written argument, not a
finite scan, supports any unbounded quantifier.

## Roadmap

The stated proposition is closed at author standing. Admission of a paid
head for every hypothetical fixed H1 source remains open.
