---
name: theory/g1_tower/L12585_positive_source_kernel
title: "A positive integral quotient parametrizes source capture"
desc: |
  The quotient (F+C)/(2-3z) has positive integer coefficients and reconstructs the entire selected-zero kernel.
tags: []
sources: []
id: L12585
statement: |
  Let C>=1 be an ordinary integer, let F have nonnegative integer coefficients and F(2/3)=-C in Q_2. Then G=(F+C)/(2-3z) has positive integer coefficients and ||G_<N||_w=(N C+sum_(j<N)(N-j)c_j(2/3)^j)/2. For each integer m>=3, the entire native selected-zero module is parametrized integrally by A=(X+C)(D0+D1 X)+(3z-2)B with degrees at most m-2 and B=G(D0+D1F) mod z^(2m-2), as specified in the proof. Polynomial real mass gives polynomial weighted input mass in this representation; no upper bound for nonzero affine selected fibers is asserted by these identities.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T08:26:28Z
updated: 2026-10-30T08:48:11Z
---

# A positive integral quotient parametrizes source capture

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12585_positive_source_kernel/_proof|_proof]]: The quotient (F+C)/(2-3z) has positive integer coefficients and reconstructs the entire selected-zero kernel.

***

The [proof](_proof.md) gives the stated result and its limitations.

**Standing.** Author-recorded, tier0. No independent review or formal-verification warrant is claimed.

**Area frame.** [[theory/g1_tower/_index|The tower chapter frames the pd-depth problem]].

**Research role.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/_index|The complete-fiber argument uses this result to keep the selected-price gap precise]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|The shared exact replay retains the necessary finite inputs and witnesses]].

## Roadmap

The stated result is closed at author standing. The cofinal actual-H1 selected-price bound remains open.
