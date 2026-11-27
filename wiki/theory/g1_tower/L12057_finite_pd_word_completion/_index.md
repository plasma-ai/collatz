---
name: theory/g1_tower/L12057_finite_pd_word_completion
desc: "Every finite complete word satisfying the local checkpoint inequalities has a positive convergent realization with those checkpoints globally pd."
tags: []
sources: []
id: L12057
statement: |
  Use shortcut T(x)=(3x+1)/2 for odd x and x/2 for even x, depth v2(x+1), and pd times t at which 3v2(T^t(x)+1)-2t is a suffix maximum. Prescribe j>=1 complete stretches: at anchor i an odd run of depth d_i>=1, followed by a length-G_i word w_i beginning and ending even, and then an anchor of depth d_(i+1)>=1. Put o_i=#odd letters, A_i=sum_(even positions t)2^t3^(later odd letters), K_i=G_i+d_(i+1), D_i=d_i+o_i, Q_i=3d_(i+1)-2G_i. Assume 0<Q_i<=5d_i and 3r_i(t)-2t<Q_i at every position t of w_i, where r_i(t) is its remaining odd-run length (zero at even letters). Put N=sum K_i, S=sum D_i, T=sum_i 2^(sum_(u<i)K_u)3^(sum_(u>i)D_u)A_i and d=d_j. There exist infinitely many positive odd integers M for which x=2^d_0 M-1 realizes the entire prescribed word and exact depths, then reaches 1, with precisely the prescribed maximal odd-run anchors among the pd anchors in that prefix and with non-pd exits. One explicit family is M=[2^N(2^k+1)-3^d T]/3^(S+d), where k ranges over sufficiently large solutions of 2^(N+k)=3^d T-2^N mod 3^(S+d); these solutions form one class modulo 2*3^(S+d-1). The source may change with the finite prefix. [map: shortcut T positive finite words and global pd times]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:46:32Z
---

# theory/g1_tower/L12057_finite_pd_word_completion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12057_finite_pd_word_completion/_proof|_proof]]: Every finite complete word satisfying the local checkpoint inequalities has a positive convergent realization with those checkpoints globally pd.

***

The [complete argument](_proof.md) is author-recorded, tier 0.
No independent verification, claim of strict weakening, or solution of L527
is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/_index|The complete-word loss sketch]] explains how the result
constrains the open original-source estimate.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/evidence/_index|The portable evidence]] reruns the finite
checks; those checks do not replace the algebraic proof.

## Roadmap

The stated result is closed at author standing. Its finite-word scope does
not supply a cofinal price estimate for one infinite positive orbit.
