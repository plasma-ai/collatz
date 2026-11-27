---
name: theory/g1_tower/L12589_accumulated_pd_clearance
title: "The ordinary depth clock bounds pd endpoint growth"
desc: |
  A positive coefficient in the clock identity makes accumulated pd clearance dominate every logarithmic endpoint allowance.
tags: []
sources: []
id: L12589
statement: |
  Consider a full-H1 shortcut parity word with infinitely many consecutive pd anchors and with d_j+E_j-beta j<=K+k log2(j+2), where beta=log2(3/2), K,k are fixed and k>=0. If U_i is the odd count at the end of pd run i, E_i its even count, and Q_i is the clearance 3r_(i+1)-2G_i to the next pd anchor, then limsup U_(i+1)/U_i<=1+5beta/(2-3beta). After deleting a finite prefix, S_i=sum_{j<i}Q_j satisfies S_i/log2(U_i+2)->infinity. In particular this applies to a divergent ordinary positive orbit with polynomial real literal mass and its unchanged positive source.
status: proved
tier: 0
depends_on: ["L12576", "L12586"]
created: 2026-10-30T11:15:00Z
updated: 2026-10-30T11:23:28Z
---

# The ordinary depth clock bounds pd endpoint growth

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12589_accumulated_pd_clearance/_proof|_proof]]: A positive coefficient in the clock identity makes accumulated pd clearance dominate every logarithmic endpoint allowance.

***

**Standing.** Author-recorded, tier 0. No independent review or formal-verification warrant is claimed.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/_index|The full-fiber argument explains the implication to L527 and keeps the selected-price gap explicit]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|The shared evidence states exact inputs, full commands, scope and limitations]].

[The argument](_proof.md) proves the stated scope.

## Roadmap

The stated result is closed at author standing. The cofinal selected-price theorem remains open.
