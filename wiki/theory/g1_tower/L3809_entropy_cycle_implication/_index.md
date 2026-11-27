---
name: theory/g1_tower/L3809_entropy_cycle_implication
desc: A uniform entropy staircase estimate would imply uniform separated cycle loss, so it does not bypass that open arithmetic supplier.
tags: []
sources: []
id: L3809
statement: |
  Suppose for every epsilon>0 there are finite constants A_epsilon,
  B_epsilon, independent of every positive integer normalized k-edge path,
  such that, with N=sum K_i and S=sum D_i,
   N <= (1+epsilon)(log2 M+sum log2 C_i)+epsilon log2 m_k
        +A_epsilon k log2(e(N+S)/k)+B_epsilon.
  Here 2^K_i m_(i+1)=3^D_i m_i+C_i, with positive exponents,
  banks and tolls prime to six. Then a finite constant B exists such that
  every positive normalized r-edge return cycle satisfies
   .99N-sum log2 C_i <= Br.
  This is the h=1 uniform cycle-loss conclusion of L3789. The assumed
  entropy estimate is open; this implication neither proves it nor refutes it.
  [map: shortcut T normalized path]
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:10:00Z
updated: 2026-10-28T15:14:49Z
---

# theory/g1_tower/L3809_entropy_cycle_implication

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3809_entropy_cycle_implication/_proof|_proof]]: A uniform entropy staircase estimate would imply uniform separated cycle loss, so it does not bypass that open arithmetic supplier.

***

The [proof](_proof.md) establishes this statement at author standing. No independent review or formal verification is claimed. It does not settle L527 or L3797.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/_index|joint-cut research account]] explains the remaining whole-history gap. Its [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/joint_cuts/evidence/_index|finite evidence]] checks controls without asserting an infinite realization.

## Roadmap

The stated implication or construction is closed at author standing. The whole-history arithmetic supplier remains open.
