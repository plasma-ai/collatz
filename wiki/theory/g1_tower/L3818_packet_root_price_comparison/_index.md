---
name: theory/g1_tower/L3818_packet_root_price_comparison
desc: "A packet tree transfers to its complete root after the earlier clock is paid, and a root partition lifts with its original joining bank charged."
tags: []
sources: []
id: L3818
statement: |
  Use the positive path and packet-tree conventions of L3817. For a complete
  two-group partition X=A+B with A containing the source, let p be the first
  omitted toll (indices 0,...,j-1), beta=N_p, Q_root=out(A/g)out(B/g),
  g=gcd(A,B), and P_root=beta+log2 Q_root. There is a tree with that root and
  at most two active nodes having V<=P_root+log2 m_p+log2 C_0 when p>=1;
  when p=0 it has V=log2 Q_root. For j>=2 a one-active-node tree has
  Q=(X-3^(S_j-D_0)C_0) C_0/g_0^2, g_0=gcd(m_j,C_0).
  On one fixed infinite path satisfying L3817's growing-clock and bank
  envelope hypotheses, every sequence of trees with V=O(N_j) has
  P_root<=V+o(N_j). The one-active construction has V=N_j+log2 m_j+O(1).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L3817, L3814]
created: 2026-10-28T21:51:00Z
updated: 2026-10-28T22:00:00Z
---

# theory/g1_tower/L3818_packet_root_price_comparison

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3818_packet_root_price_comparison/_proof|_proof]]: A packet tree transfers to its complete root after the earlier clock is paid, and a root partition lifts with its original joining bank charged.

***

The [argument](_proof.md) is author-recorded. No independent verification or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/_index|The packet-tree sketch]] states the remaining cofinal upper-cost input. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/evidence/_index|Its portable evidence]] replays every declared finite word from one original integer and checks the exact costs. Finite checks do not establish an asymptotic supplier.

**Dependency roles.** [[theory/g1_tower/L3817_source_path_height_account/_index|L3817 supplies the partial height account and fixed-dimensional consumer]]. [[theory/g1_tower/L3814_positive_partition_source_position/_index|L3814 supplies the stated slow-path root restrictions]], separately from the finite lift.

## Roadmap

The stated result is closed at author standing. The cofinal fully paid arithmetic construction remains open.
