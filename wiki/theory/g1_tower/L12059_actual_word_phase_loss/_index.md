---
name: theory/g1_tower/L12059_actual_word_phase_loss
desc: "Open U-phase bound on complete actual pd words: logarithmic per-stretch loss with one original integer source."
tags: []
sources: []
id: L12059
statement: |
  Use shortcut T(x)=(3x+1)/2 for odd x and x/2 for even x, depth v2(x+1), and pd times t at which 3v2(T^t(n)+1)-2t is a suffix maximum over the actual future. A pd anchor begins a maximal odd run and is pd. For every epsilon>0 there exist finite nonnegative constants C(epsilon),c(epsilon) such that the following holds for every positive integer n, every j>=1 and every finite chain c_0<...<c_j of consecutive pd anchors on its orbit whose even exits c_i+d_i are non-pd for i<j. Put d_i=v2(T^c_i(n)+1), m_i=(T^c_i(n)+1)/2^d_i, M=m_0, and let w_i be the entire parity word from c_i+d_i to c_(i+1)-1, of length G_i and with o_i odd letters. Define A_i=sum_(even positions t in w_i)2^t3^(number of later odd letters), K_i=G_i+d_(i+1), D_i=d_i+o_i, N=sum_(i<j)K_i, S=sum_(i<j)D_i and a=log2(3). Then N-log2 M-sum_(i<j)log2 A_i <= epsilon*(N+a*S)+C(epsilon)*sum_(i<j)log2(2+K_i+D_i)+c(epsilon). The constants are independent of the orbit, starting anchor and number of stretches. [map: shortcut T actual positive-integer raw pd chains]
status: open
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T09:09:34Z
---

# theory/g1_tower/L12059_actual_word_phase_loss

[[theory/g1_tower/_index|..]]

***

This is the universal finite-chain U-phase estimate. It is open, with no
verification tier. Every toll is raw and every shallow letter is retained;
normalizing ternary content would change the statement. One original
positive integer supplies each entire tested chain.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/source_loss|source-loss argument]]
proves the sufficient implication to L527 using the actual pd
decomposition, the positive surplus 49N/1000-log2 M, the fixed-source
envelope S<=N+O(1) and Jensen's sublinear logarithmic loss. Its converse
and strict strength are unknown. That implication does not use L3797 or
arbitrary-length PC_h(b), which remain obligations of other routes.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/evidence/_index|finite exact controls]]
at epsilon=1/100 verify C=2,c=0 on 99,790 windows and refute C=1,c=0 on
the actual window 2^10*519=3^12+15. They prove neither the universal
estimate nor the failure of any bound with an unspecified additive
constant. Finite realizers and residue densities do not settle the
unchanged-source infinite obligation.

## Roadmap

Prove the displayed bound with constants uniform in support and actual
word, or refute that quantified bound. Fixed-dimensional Evertse
constants do not supply it. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/_index|joint-center and moving-form sketch]]
records the exact original-source estimate still missing and the scoped
failures of local ceiling, free component deletion and prefix projection
repairs.
