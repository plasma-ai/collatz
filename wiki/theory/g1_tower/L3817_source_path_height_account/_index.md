---
name: theory/g1_tower/L3817_source_path_height_account
desc: "Every positive packet tree pays its active point heights by its active outside cost and the original endpoint ratio."
tags: []
sources: []
id: L3817
statement: |
  For a finite positive integer path 2^K_i m_(i+1)=3^D_i m_i+C_i, with all
  banks and tolls prime to six and D_i,K_i positive integers, set M=m_0,
  N_j=sum_(i<j)K_i, S_j=sum_(i<j)D_i. Take any binary addition tree on the
  full-prefix summands t_0=3^S_j M and t_(i+1)=2^N_i 3^(S_j-S_(i+1))C_i.
  At a node A+B put g=gcd(A,B), H=(A+B)/g, Q=out(A/g)out(B/g), and
  kappa=v2(A+B)-min(v2(A),v2(B)). Call kappa>0 active. Then all active nodes
  lie on the source path, their kappas sum to N_j, and, with V=sum_active log2 Q
  and H_star=sum_active log2 H, H_star<=V+N_j+log2(m_j/M).
  For every epsilon>0 there is a fixed two-coordinate Evertse constant
  C_2(epsilon)>=0 with N_j<=V+epsilon H_star+j C_2(epsilon).
  Consequently on one fixed infinite such path with K_i tending to infinity
  and log2(m_j/M)<=(log2(3)-1)N_j+c, liminf_j min_tree V/N_j>=1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T21:51:00Z
updated: 2026-10-28T22:00:00Z
---

# theory/g1_tower/L3817_source_path_height_account

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3817_source_path_height_account/_proof|_proof]]: Every positive packet tree pays its active point heights by its active outside cost and the original endpoint ratio.

***

The [argument](_proof.md) is author-recorded. No independent verification or solution of L527 is claimed.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/_index|The packet-tree sketch]] states the remaining cofinal upper-cost input. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/evidence/_index|Its portable evidence]] replays every declared finite word from one original integer and checks the exact costs. Finite checks do not establish an asymptotic supplier.

## Roadmap

The stated result is closed at author standing. The cofinal fully paid arithmetic construction remains open.
