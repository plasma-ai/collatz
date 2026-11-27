---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/endpoint_elimination
desc: "The two-endpoint identity keeps an exact source congruence, while its intervening toll can disappear into a fully charged primitive gcd."
tags: []
sources: []
created: 2026-10-28T21:52:00Z
updated: 2026-10-28T21:52:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/endpoint_elimination

***

Use the one-path conventions of [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/packet_trees/_index|the complete sketch]]. At
j<k put L=N_k-N_j, T=S_k-S_j and

    B_j=2^N_j m_j-3^S_j M,
    B=2^L m_k-3^T m_j,
    Q_i=2^N_i b_i-3^S_i r_i, Delta_i=r_i m_i-b_i M,
    Lambda=2^L b_k r_j-3^T b_j r_k.

The unshifted rays (r_i,b_i) are positive coprime pairs, r_i odd and
3 not dividing b_i. [[theory/g1_tower/L3819_two_endpoint_source_integrality/_index|L3819 proves]]

    B_j Lambda-Q_j r_k B=Q_k Delta_j-2^L Q_j Delta_k.   (TE)

The lost ordinary-source condition is an exact sublattice of index
gcd(abs(Q_j),abs(Q_k)). Integral defects alone can reconstruct a positive
rational source; the printed 507 control demonstrates this. More endpoints
replace that gcd by their joint gcd, rather than multiplying restrictions.
The actual source is always in the permitted class. Excluding its small-price
part remains an arithmetic question.

## The intervening toll need not survive primitive normalization

For a complete positive block,

    B=sum_(j<=i<k) 3^(S_k-S_(i+1))2^(N_i-N_j)C_i
      >=2^(L-K_(k-1)) C_(k-1).

Its first term is uniquely odd and its last uniquely prime to three, so
B is prime to six. This proves L-log2 B<=K_(k-1)-log2 C_(k-1) for that
block. It does not say that the full outside B survives division by the
gcd of a different four-term relation.

Indeed take an actual prefix with normalized M=1 and choose

    r_j=r_k=1, b_j=m_j+tB, b_k=m_k+tB,
    Delta_j=Delta_k=-tB,
    Lambda=B[1+t(2^L-3^T)].

Choose a positive t with both b_i prime to three and Lambda nonzero.
Every term of TE is then divisible by B. On the unchanged original
integer x_0=2^25-1, at endpoints j=2,k=8 of the retained depth-four path,
t=3 works and gives

    B=75334926600285691401708714837717724657,
    q_j=q_k=3B=226004779800857074205126144513153173971,
    q_0=0.

Here q_i denotes the endpoint center, not Q_i. The full gcd of the four
TE terms is exactly B, and every proper nonempty subsum is nonzero.
The evidence recomputes these claims from the word. Thus the assertion
that the intervening toll must survive at its full size is false, even
on an actual word with a nondegenerate relation.

Both endpoint center heights are 3B. This does not give a cheap tuple
or refute a statement restricted to proper convergents with all prices
paid. A theorem transferring the removed toll into a sufficiently large
coefficient or center charge would need an additional proof. No universal
impossibility result for bounded-dimensional representations follows.

## Remaining simultaneous input

[[theory/g1_tower/L3816_joint_center_primitive_rays/_index|L3816's complete price]]
contains the source-root divisor, denominator divisor, approximation
quotient and endpoint alignment together with both rational heights.
The missing step is a quantitative estimate at their common intersection
with the ordinary-source sublattice. TE, g dividing Lambda, and positivity
of the reconstructed banks do not provide that estimate. This input is
open, not refuted by the rational or expensive-center controls.
