---
name: theory/g1_tower/pointwise_slack/L8868_joint_prefix_prices
desc: |
  Joint reduced-prefix identities retain the full gcd credit, strict valuation branches, and the bank cost of tied levels.
tags: []
sources: []
id: L8868
statement: |
  For a positive integer path 2^K_i m_(i+1)=3^D_i m_i+C_i with
  M=m_0, banks and tolls prime to six and D_i,K_i>=2, put
  B_j=sum_(i<j)K_i, E_j=sum_(i<j)D_i, q_j=3^E_j-2^B_j,
  T_j=2^B_j m_j-3^E_j M, g_j=gcd(|q_j|,T_j),
  q'_j=q_j/g_j, p'_j=T_j/g_j, n_j=(m_j-M)/g_j, for j>=1.
  Then g_j=gcd(|q_j|,|m_j-M|), q'_j M+p'_j=2^B_j n_j,
  and gcd(q'_j,n_j)=1. For i<j, beta=B_j-B_i and e=E_j-E_i,
  set u=q'_i 2^beta n_j, v=-q'_j n_i, w=-u-v. If uvw!=0,
  G=gcd(u,v), G_q=gcd(q'_i,q'_j), G_n=gcd(n_i,n_j) satisfy
  odd(G)=G_q odd(G_n) and G_q divides 3^e-2^beta. Divide
  (u,v,w) by G, omit a coordinate of greatest dyadic valuation,
  let Q be the product of the remaining parts prime to six, H their
  maximum absolute value, and sigma the greatest dyadic valuation.
  For every delta>=0 the price P=log2 Q+delta log2 H-sigma is at
  least B_i-log2|M+p'_j/q'_j|-log2 G_q when
  v2(n_i)<beta+v2(n_j), and at least
  B_j-log2|M+p'_i/q'_i|-log2 G_q in the reverse strict order.
  For nonreturn prefixes define A_j=B_j+v2(m_j-M). If A_i>=A_j,
  then beta<=log2|m_i-M|-1. With envelope
  log2 m_i-log2 M<=(log2(3)-1)B_i+c, c>=0, this is at most
  (log2(3)-1)B_i+log2 M+c-1. The tied and zero branches are not
  covered by the strict-order price estimates.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:44:41Z
updated: 2026-10-28T20:02:16Z
---

# theory/g1_tower/pointwise_slack/L8868_joint_prefix_prices

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8868_joint_prefix_prices/_proof|_proof]]: Primewise gcd decomposition and actual source forms give the two strict-order prices without discarding ties or returns.

***

**Standing.** Elementary author proof, tier 0. This is a statement about
specified determinant prices, not an exclusion of all uses of joint
history. No floor is needed for its identities or price estimates.

**How to verify.** Read the [valuation and determinant proof](_proof.md).
The [[theory/g1_tower/pointwise_slack/evidence/_index|exact evidence]]
retains all valuation orders, returns, and a profitable control that
fails the floor. The [[research/spine_potential/pointwise_slack/history|joint-history
analysis]] states the finite scope and the unpaid original-toll bound.

## Roadmap

The displayed bounds are complete. A uniform payment for coupled
nonperiodic joins from the original source and tolls remains open.
