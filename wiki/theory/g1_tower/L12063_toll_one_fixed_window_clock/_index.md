---
name: theory/g1_tower/L12063_toll_one_fixed_window_clock
desc: "A tending toll-one positive integer chain satisfies an exact restart inequality and a local fixed-window clock bound."
tags: []
sources: []
id: L12063
statement: |
  Let r_j>=1 tend to infinity and let ordinary positive integers m_j satisfy 2^(r_(j+1)+1)m_(j+1)=3^r_j m_j+1, with one fixed M=m_0. Put sigma_j=sum_(h<=j)r_h, sigma_(-1)=0, a=log2 3, Y=2^r_0 M and C_J=log2(Y+sum_(l<J)2^(l+sigma_l)3^(-sigma_l)). For each fixed r>=1 and epsilon>0 there is a constant c_r(epsilon), independent of the orbit and J, such that, with t=J+r, sigma_t+t<=a sigma_(J-1)+C_J+epsilon[a sigma_(t-1)-sigma_J-J+C_t]+c_r(epsilon). Hence limsup_(J to infinity) sigma_(J+r)/sigma_(J-1)<=a. This is a fixed-dimensional application of Evertse (1984), Theorem 2; no uniform growth bound for c_r is asserted. [map: shortcut T toll-one chains]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:22:04Z
---

# theory/g1_tower/L12063_toll_one_fixed_window_clock

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12063_toll_one_fixed_window_clock/_proof|_proof]]: Author proof: A tending toll-one positive integer chain satisfies an exact restart inequality and a local fixed-window clock bound.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent verification or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/windows|The research argument]] explains the exact scope and remaining supplier. [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/charged_modules/evidence/_index|The portable evidence]] replays the finite controls; it does not replace the proof.

## Roadmap

The local fixed-window consequence is closed at author standing. A uniform actual-word loss bound as the window length grows remains open; subexponential clocks alone do not force useful windows to grow.
