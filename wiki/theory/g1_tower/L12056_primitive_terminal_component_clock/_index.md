---
name: theory/g1_tower/L12056_primitive_terminal_component_clock
desc: "The exact dyadic clock and outside price retained by a terminal vanishing component of a primitive chain."
tags: []
sources: []
id: L12056
statement: |
  Let B>=1, 0=n_0<...<n_B=N, 0=s_0<...<s_B=S and positive integers A_0,...,A_B be given. Define Q_b=2^(n_b-n_(b-1))A_b-3^(s_b-s_(b-1))A_(b-1), y_0=3^S A_0, y_b=2^n_(b-1)3^(S-s_b)Q_b, and y_(B+1)=-2^N A_B. Delete zero terms and put g=gcd(abs(y_i)), h=out(g), H=max abs(y_i/g), Gamma=log2 H-sum log2 out(y_i/g), and V=2^v2(A_0)out(A_0)prod_(Q_b!=0)out(Q_b)/h^(r+1), where r counts nonzero Q_b and out removes factors two and three. Then Gamma>=N-log2 V. For each vanishing subcollection I containing the terminal, put g_I=gcd(abs(y_i):i in I), h_I=out(g_I), H_I=max_(i in I)abs(y_i/g_I), Gamma_I=log2 H_I-sum_(i in I)log2 out(y_i/g_I), c_0=out(A_0), c_b=out(Q_b) for live links, and V_I=2^(v2(A_0)*1_(0 in I))prod_(i in I,i!=B+1)(c_i/h_I). Then V_I<=V, H_I<=H, and Gamma_I>=N-log2 V_I if 0 is in I; otherwise Gamma_I>=N+v2(A_B)-v2(g_I)-log2 V_I. The no-source clock can be zero even when I contains the first link, as witnessed for every N>=3 by n=(0,1,N), s=(0,1,2), A=(2,3+2^(N-1),3). In L11803's rational-center setting V<=W_star. [map: shortcut T primitive center-chain algebra]
status: proved
tier: 0
depends_on: [L11803]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:46:32Z
---

# theory/g1_tower/L12056_primitive_terminal_component_clock

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12056_primitive_terminal_component_clock/_proof|_proof]]: The exact dyadic clock and outside price retained by a terminal vanishing component of a primitive chain.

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

**Dependency role.** [[theory/g1_tower/L11803_primitive_chain_full_content/_index|L11803]]
supplies the paid rational-center price W_star to which V is compared.
