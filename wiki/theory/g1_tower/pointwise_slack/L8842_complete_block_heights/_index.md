---
name: theory/g1_tower/pointwise_slack/L8842_complete_block_heights
desc: |
  A complete shared projection height retains the historical clock and admits an exact residual budget.
tags: []
sources: []
id: L8842
statement: |
  Let a finite positive integer path from m_0=M satisfy 2^K_i m_(i+1)=3^D_i m_i+C_i,
  all banks and tolls prime to six, D_i,K_i>=2. Put B_j=sum_(i<j)K_i,
  E_j=sum_(i<j)D_i, d_j=gcd(M,C_0,...,C_(j-1)), d_0=M.
  At horizon t the leaves are x_0=3^E_t M and
  x_(i+1)=2^B_i 3^(E_t-E_(i+1))C_i for 0<=i<t.
  For each block [s,t), 0<=s<t<=n, write (x_0,...,x_s)=g_s u,
  with u primitive, g_s=3^(E_t-E_s)d_s, A=sum u_i,
  S_s=g_s A=3^(E_t-E_s)2^B_s m_s, and let W be the remaining leaves.
  The joint projective height of 1, all entries of the coefficient
  projector diag(1*u^T/A,I), and the relation frame [-W/S_s*1^T|I],
  where 1 is the (s+1)-dimensional all-ones column,
  is H_(s,t)=max(S_s,max W)/d_t. Equivalently it is
  3^(E_t-E_s)2^B_s(m_s/d_t)max(1,max W/S_s).
  For any partition Pi of [0,n), define
  P_res(Pi)=sum_(s,t in Pi)(log2 H_(s,t)-(E_t-E_s)log2 3) and
  R_n=log2(2^B_n m_n/(3^E_n M)). Then
  0<=P_res(Pi)<=sum_(s,t in Pi)(B_s+log2(m_s/d_t))+R_n.
  If log2 m_j-log2 M<=(log2 3-1)B_j+c, c>=0, and
  B_t>=lambda B_s for every block, lambda>1, then
  P_res(Pi)<=(log2 3)B_n/(lambda-1)+|Pi|(log2 M+c)+R_n.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T04:58:45Z
updated: 2026-10-28T05:10:19Z
---

# theory/g1_tower/pointwise_slack/L8842_complete_block_heights

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8842_complete_block_heights/_proof|_proof]]: Complete author-recorded argument for L8842.

***

## Statement and standing

The [_proof.md](_proof.md) prices the frame, the actual projection
map, and the fixed all-ones joining form as one rational tuple.
Its projective height includes a coordinate 1. Standing is
author-recorded, tier 0. No floor hypothesis is needed for the stated
finite identities and bounds. Under the floors,
[[theory/g1_tower/pointwise_slack/L8834_backfill_gain_budget/_index|L8834
separately makes R_n=o(n) when K_i tends to infinity]].

The separated ternary term is a cost, not permission to omit it.
[[theory/g1_tower/pointwise_slack/L8845_block_arithmetic_conversion/_index|L8845]]
asks for the additional arithmetic conversion. It remains open.

## How to verify

Read the common-denominator and telescoping proof. The shared
[[theory/g1_tower/pointwise_slack/evidence/_index|evidence]] checks the
complete tuples, exact common gcds, geometric cuts, and product form
of the residual inequality on retained paths and polynomial controls.

## Roadmap

The complete price formula and its residual bound are proved.
No inequality for Lambda follows from height accounting alone.
