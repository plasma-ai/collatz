---
name: theory/g1_tower/pointwise_slack/L8871_signed_edge_refinement
desc: |
  Equal-clock edges admit an exact signed unit-step refinement, while translation to nonnegative digits destroys the original toll floor.
tags: []
sources: []
id: L8871
statement: |
  Let 2^K n=3^K m+C with m,n positive integers prime to six,
  K>=2 and 0<C<2^K prime to six. Backward nearest-integer
  recursion y_K=n, y_r=floor((2 y_(r+1)+1)/3) yields y_0=m,
  positive integer y_r and d_r=2 y_(r+1)-3 y_r in {-1,0,1},
  with C=sum_(r=0)^(K-1) 3^(K-1-r)2^r d_r. No direct
  refinement with the same endpoints has all digits in {0,1,2}.
  Translating u_r=y_r-1 changes the digits to d_r+1 in {0,1,2}
  and the complete toll to C+3^K-2^K>2^K. For a whole equal-clock
  path put M=m_0, B_j=sum_(i<j)K_i, q_j=3^B_j-2^B_j,
  T_j=2^B_j m_j-3^B_j M, g_j=gcd(|q_j|,T_j),
  (q'_j,p'_j,n_j)=(q_j,T_j,m_j-M)/g_j for j>=1.
  This translation sends M to M-1 and (q_j,T_j) to
  (q_j,T_j+q_j); the reduced source value M q'_j+p'_j, the
  reduced n_j and all two-prefix determinants are unchanged.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:44:41Z
updated: 2026-10-28T20:02:16Z
---

# theory/g1_tower/pointwise_slack/L8871_signed_edge_refinement

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8871_signed_edge_refinement/_proof|_proof]]: Nearest-integer digits recover the exact endpoints, and translation preserves the joint source form while adding a large toll.

***

**Standing.** Author-recorded elementary proof, tier 0. Intermediate
refinement banks need not be prime to six. The translated path fails
the stated floor and need not have a positive unit-six source.

**How to verify.** Read the [exact refinement proof](_proof.md) and the
[[theory/g1_tower/pointwise_slack/evidence/_index|integer digit replay]].
The [[research/spine_potential/pointwise_slack/refinements|interface analysis]]
keeps the source, sign and toll changes explicit.

## Roadmap

The algebraic refinement is complete. It supplies no source exclusion
or original-toll payment for the nonnegative-digit representation.
