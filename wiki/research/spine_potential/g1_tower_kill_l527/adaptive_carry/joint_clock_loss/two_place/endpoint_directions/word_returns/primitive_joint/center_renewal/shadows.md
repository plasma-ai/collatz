---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/shadows
desc: "A transported negative center has an exact integer shadow, with denominator, parity and source charges retained."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/shadows

***

[[theory/g1_tower/L3828_primitive_center_renewal/_index|The transport theorem]] gives an exact height ledger. Its
negative-center branch admits a useful integer identity, but does not
automatically reproduce the qualified original orbit.

Let q_p=-u/w in lowest terms, with u,w>0, w odd, and
v2(wm_p-u)>=L=N_j-N_p. Keep w fixed as an unreduced denominator.
For p<=i<=j there are positive integers u_i satisfying

\[
 -q_i=u_i/w,\qquad
 2^{K_i}u_{i+1}=3^{D_i}u_i+wC_i.
\]

Indeed wm_i-u_i is the original difference multiplied by
3^(S_i-S_p)/2^(N_i-N_p), an integer throughout the segment. The
transport recurrence then gives the identity, and positive u and tolls
preserve positivity. The reduced denominators instead equal
w/3^min(S_i-S_p,v3(w)). They need not stay fixed.

Two exact original-word controls show why this identity is insufficient.
On seed seven's edge 4*7=27*1+1, q_p=-5/9 has full two-bit agreement
and becomes -4, so its reduced denominator drops from nine to one.
On the first edge from original 379, 8*107=9*95+1, the six-unit shadow
source u=71,w=1 has v2(95-71)=3 and becomes (9*71+1)/8=80, which
is even. Agreement through exactly the segment length does not supply
the endpoint parity of a qualified path.

Ternary factors in w also make wC_i nonunit; removing them can alter
the normalized D_i and its lower bound. Changing w between segments
changes the affine offset. With r=j-p, the raw shadow excess obeys only

\[
 L-\log_2u-\sum\log_2C_i-r\log_2w
 \ge\rho L-\log_2u-r\log_2w.
\]

The term r=o(L) does not make the last charge negligible. For K=6*2^t,
t>=0, take

\[
 M=(2^K-1)/9,\quad D=2,\quad C=1,\quad m_{\rm next}=1,
 \quad w=2^K+1,\quad u=wM-2^K.
\]

These are positive integers with gcd(M,6)=gcd(w,6)=gcd(u,w)=1.
The edge 9M+1=2^K is realized from original state 4M-1 by two odd
steps, one even step, and the next checkpoint of depth K-1. Its shadow
has v2(M-u/w)=K, but r=1 and log2(w)/K tends to one. The original
source varies in this family; it refutes the unqualified negligible-cost
inference, not a fixed-source infinite theorem.

For fixed starting p,q_p, L3828 bounds the total margin gain. With the
qualified bank envelope it also gives
mu_j<=aN_p+2log2 H(q_p)+O(M,c). Thus sublinear birth clocks and
sublinear center heights cannot suffice. Macroscopic birth data, or a
separately proved net-price identity across adaptive segments, remain
outside that conclusion. A nonpositive shadow lacks the positivity
argument, and splitting a clock at a partial credit requires the actual
intermediate bank; neither is a free repair.

The mathematical failure is the transfer from this finite changed-offset
identity to the original cofinal upper-price problem. A repaired shadow
construction must prove endpoint integrality, normalization and the net
price simultaneously. No such transfer is proved here.
