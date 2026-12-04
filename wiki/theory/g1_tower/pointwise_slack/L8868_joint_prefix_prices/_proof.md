---
name: theory/g1_tower/pointwise_slack/L8868_joint_prefix_prices/_proof
desc: |
  Primewise gcd decomposition and actual source forms give the two strict-order prices without discarding ties or returns.
tags: []
sources: []
created: 2026-10-28T19:44:41Z
updated: 2026-10-28T19:44:41Z
---

# theory/g1_tower/pointwise_slack/L8868_joint_prefix_prices/_proof

***

All logarithms are base two. For a nonzero integer x, write
odd(x)=|x|/2^v2(x) and out(x)=|x|/(2^v2(x)3^v3(x)). Gcds are
positive, including when their arguments are signed. Every q_j is
nonzero and prime to six. The positive affine expansion shows T_j>0;
its first and last leaves show that T_j too is prime to six.

The identity q_j M+T_j=2^B_j(m_j-M) and the oddness of q_j give
g_j=gcd(|q_j|,|m_j-M|). Reduction gives the asserted source equation
and gcd(q'_j,n_j)=1. This includes returns: if n_j=0 then q'_j=±1.
No valuation of zero is assigned.

## Complete joining identities

For i<j put tau=2^beta m_j-3^e m_i and r=3^e-2^beta. The block
identities T_j=3^e T_i+2^B_i tau and
q_j=3^e q_i+2^B_i r give

```text
J_(i,j)=q_i tau-r T_i
       =q_i 2^beta(m_j-M)-q_j(m_i-M),
g_i g_j divides J_(i,j),
J''_(i,j)=J_(i,j)/(g_i g_j)=u+v,
det((q'_i,p'_i),(q'_j,p'_j))=2^B_i J''_(i,j).
```

Thus the actual reduced vectors v_j=(q'_j,p'_j), not vectors with
chosen signs or omitted banks, satisfy for i<j<k

```text
2^(B_j-B_i) J''_(j,k) v_i-J''_(i,k) v_j+J''_(i,j) v_k=0.
```

This is the two-dimensional determinant identity. Applying the same
fixed source form (q,p)↦Mq+p and removing the common 2^B_j gives
J''_(j,k)n_i-J''_(i,k)n_j+2^(B_k-B_j)J''_(i,j)n_k=0.
These identities alone supply no price bound for the coefficients.

## Gcd credit and the strict orders

Suppose uvw is nonzero. At an odd prime a common factor of u and v
occurs either in both q' factors or in both n factors. The crossed
possibilities contradict gcd(q'_i,n_i)=gcd(q'_j,n_j)=1. The two
possibilities are disjoint, and taking valuations gives
odd(G)=G_q odd(G_n). Also
q_j-3^e q_i=2^B_i(3^e-2^beta); since G_q divides both q_i,q_j
and is odd, it divides 3^e-2^beta.

First let s_i=v2(n_i)<beta+v2(n_j)=beta+s_j. After dividing by G,
the u coordinate has valuation sigma=beta+s_j-s_i, while the other
two coordinates are odd. Put z=(u,v,w)/G and
L_j=|M+p'_j/q'_j|=2^B_j|n_j|/|q'_j|. Direct cancellation gives

```text
out(z_v)out(z_w)/2^sigma
 = (2^B_i/L_j)
   (|n_j|/2^s_j)
   (|n_i|/3^v3(n_i))
   (3^v3(G)/odd(G)) out(z_w).
```

Because odd(G)=G_q odd(G_n), the first n_j factor divided by
odd(G_n) is an integer at least one. The product
|n_i|3^v3(G)/3^v3(n_i) is at least one, as is out(z_w).
Hence Q/2^sigma>=2^B_i/(L_j G_q). Taking logarithms and adding
delta log H>=0 proves the first price estimate. In the reverse strict
order z_v has the greatest dyadic valuation. Repeating the cancellation
with z_u retained gives Q/2^sigma>=2^B_j/(L_i G_q), proving the second.

If s_i=beta+s_j, the first two primitive coordinates are odd and the
third has the extra valuation; neither calculation applies. Returns or
J''=0 give a zero coordinate and are separate cases.

## The cost of tied or decreasing levels

Every nonzero difference of odd banks is even. As g_j is odd,
v2(n_j)=v2(m_j-M)>=1 at nonreturns. Thus A_i>=A_j implies

```text
beta <= v2(m_i-M)-v2(m_j-M)
     <= v2(m_i-M)-1 <= log|m_i-M|-1.
```

Since |m_i-M|<=max(m_i,M), the envelope with c>=0 gives the stated
bound. This bounds each such span, not the sum of all spans.

## Place optimization for the tested three forms

For any nonzero primitive integer triple z_0+z_1+z_2=0 put
H_all=max|z_l| and Q_all=product out(z_l). Choose two of the three
coordinate forms separately at infinity, 2 and 3. These pairs are
independent on the plane of sum zero. The minimum of the 27 products
of their six absolute values is Q_all/H_all: at infinity omit the
largest coordinate, and at each finite place omit one of minimum
valuation, which is zero by primitivity. Consequently the corresponding
fixed-slack diagnostic is (1-delta)log H_all-log Q_all. This optimizes
only these three forms, and asserts no variable-form theorem.

**Controls and verification record.** The proof uses ordinary integer
banks in the gcd and source identities. The same determinant algebra
works with the native sign or multiplier changed and therefore cannot
itself imply a positive-three exclusion. The evidence reconstructs
nonzero ties, reversed levels, returns and all 27 place choices. In
particular M=1 with edges (D,K,C)=(2,2,11),(2,2,167) gives banks
1,5,53 and primitive triple (4,-1,-3), with positive dyadic score;
both original floors fail. The result is author-recorded and has no
independent verification tier.
