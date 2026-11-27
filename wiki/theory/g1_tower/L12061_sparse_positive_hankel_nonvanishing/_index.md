---
name: theory/g1_tower/L12061_sparse_positive_hankel_nonvanishing
desc: "Every positive nondecreasing superexponential sequence has nested positive-definite sparse Hankel sections; complete positive H1 chains therefore admit nonvanishing source polynomials."
tags: []
sources: []
id: L12061
statement: |
  Let (a_j)_(j>=0) be positive and nondecreasing with log(a_j)/j tending to infinity. There are nested sets I_n of n nonnegative integers, starting with I_1={0}, such that (a_(i+j))_(i,j in I_n) is positive definite. For an infinite complete positive shortcut-T chain 2^K_i m_(i+1)=3^D_i m_i+A_i with positive integers K_i,D_i,A_i,d_i, positive odd integer banks m_i, ordinary source M=m_0, D_i>=d_i and d_i tending to infinity, put S_j=sum_(i<j)D_i, N_j=sum_(i<j)K_i, T_0=0, T_(j+1)=3^D_j T_j+2^N_j A_j and v_j(M)=(3^S_j M+T_j)/2^S_j. Its sparse Hankel determinants are nonzero on nested sets of every size; after clearing all row denominators and coefficient content, their word-derived integer polynomials remain nonzero at the same M. No coefficient-height estimate or positive polynomial degree is asserted in this general case. For nonnegative integer toll-one run lengths r_j tending to infinity, put sigma_j=sum_(l<=j)r_l, tau_(-1)=0, tau_j=3^r_j tau_(j-1)+2^(j+sigma_j-r_0), a_j=(3/2)^sigma_j and b_j=tau_j/2^sigma_j. There are word-only nested sets I_n for which both (a_(i+j)) and (b_(i+j)), i,j in I_n, are positive definite; the fully primitive polynomial obtained from det((a_(i+j)M+b_(i+j))_(i,j in I_n)) has degree n and every coefficient positive. [map: shortcut T complete positive words]
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:48:54Z
---

# theory/g1_tower/L12061_sparse_positive_hankel_nonvanishing

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L12061_sparse_positive_hankel_nonvanishing/_proof|_proof]]: Author proof of every positive nondecreasing superexponential sequence has nested positive-definite sparse Hankel sections; complete positive H1 chains therefore admit nonvanishing source polynomials.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent verification or solution of L527 is asserted.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/_index|The complete-word source-height sketch]] explains the role of this result.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/word_phases/run_series/evidence/_index|The portable evidence]] checks its finite controls; the proof below is algebraic.

## Roadmap

Sparse nonvanishing is closed at author standing. Quantitative primitive height, positive degree in the general selection, and a cofinal useful margin remain open.
