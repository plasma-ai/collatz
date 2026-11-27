---
name: theory/g1_tower/L12588_residue_graph_norm
title: "A paid residue graph for complete integer fibers"
desc: |
  The full correction cost is comparable to the original weighted norm, with polynomial loss at bounded reduced kernel rank.
tags: []
sources: []
id: L12588
statement: |
  Let Lambda be a rank-r lattice in weighted Euclidean coefficient space R^n, let Psi be an integral linear map, and let L,Z be an integral splitting into image lifts and a basis of the entire kernel of rank s. For A=L(c)+sum b_i Z_i, define its orthogonal representative r=L(c)+sum alpha_i(c)Z_i, W_i=||Z_i||_1,w and B(A)=||r||_1,w+sum W_i|b_i-alpha_i(c)|. With Theta=product W_i/det_w Z and Theta=1 for s=0, ||A||_1,w<=B(A)<=(sqrt(n)+s Theta)||A||_1,w and det(graph Lambda)=Theta det_w Lambda. If the kernel Gram--Schmidt data satisfy mu_ij^2<=1/2 and d_(i+1)>=d_i/2, then Theta<=n^(s/2)2^(s(s-1)/4). The same norm comparison holds for any common selected subset, including infinite minima when absent.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T11:15:00Z
updated: 2026-10-30T11:23:28Z
---

# A paid residue graph for complete integer fibers

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12588_residue_graph_norm/_proof|_proof]]: The full correction cost is comparable to the original weighted norm, with polynomial loss at bounded reduced kernel rank.

***

**Standing.** Author-recorded, tier 0. No independent review or formal-verification warrant is claimed.

**Research role.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/joint_fibers/_index|The full-fiber argument explains the implication to L527 and keeps the selected-price gap explicit]].

**Evidence.** [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|The shared evidence states exact inputs, full commands, scope and limitations]].

[The argument](_proof.md) proves the stated scope.

## Roadmap

The stated result is closed at author standing. The cofinal selected-price theorem remains open.
