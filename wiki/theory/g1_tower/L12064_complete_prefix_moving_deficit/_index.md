---
name: theory/g1_tower/L12064_complete_prefix_moving_deficit
desc: "The specified complete-prefix moving point stays below the three-height proximity threshold even when its future clocks are small."
tags: []
sources: []
id: L12064
statement: |
  Let positive integers m_j with fixed odd m_0=M satisfy 2^(r_(j+1)+1)m_(j+1)=3^r_j m_j+1, with r_j>=1 tending to infinity. Write sigma_i=sum_(h<=i)r_h, S_i=sigma_(i-1), N_i=sigma_i-r_0+i and 3^S_i M+T_i=2^N_i m_i. Let X_i=[3^S_i M:T_i:2^N_i], h_i=log2 H(X_i), and let f_1,f_2 be the primitive forms for the next one and two complete transitions. Suppose r_i+r_(i+1)+r_(i+2)=o(N_i) on an infinite set. With a=log2 3 and out removing primes 2 and 3, define Phi_1=4h_i+h(f_1)-log2 out(M T_i m_(i+1)) and Phi_2=4h_i+h(f_1)+h(f_2)-log2 out(M T_i m_(i+1)m_(i+2)). Then h_i=aN_i+o(N_i), Phi_1=(2a+1)N_i+o(N_i) and Phi_2=(a+2)N_i+o(N_i). Both Phi_j/h_i have limits strictly below 3. No universal obstruction to other moving representations is asserted. [map: shortcut T toll-one complete-prefix forms]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:22:04Z
---

# theory/g1_tower/L12064_complete_prefix_moving_deficit

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12064_complete_prefix_moving_deficit/_proof|_proof]]: Author proof: The specified complete-prefix moving point stays below the three-height proximity threshold even when its future clocks are small.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent verification or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/moving_deficit|The research argument]] explains the exact scope and remaining supplier. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/evidence/_index|The portable evidence]] replays the finite controls; it does not replace the proof.

## Roadmap

The arithmetic deficit for this representation is closed at author standing. A different paid representation or a quantitative actual-word certificate remains possible.
