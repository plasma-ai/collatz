---
name: theory/g0_cycles/L1092_cycle_jump_complexity_bound/_proof
title: "A necessary bound on cycle jump complexity: proof"
desc: "Proof of the stated claim, with its exact scope and inputs."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# A necessary bound on cycle jump complexity: proof

***

The quantitative input is
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published
Proposition, p. 160, giving the all-height exponent 13.3]]. Its recorded
read status is **claims checked; proof not verified**. The source proof and
computation are not reverified here; this qualification is inherited by the
conclusions using it. Specifically, for A>=K and A>=2,

    |A ln 2-K ln 3| >= A^(-13.3).

For positive conductor, writing M=2^A and Lambda=A ln2-K ln3 gives
`Delta/M=1-exp(-Lambda)>=1/(2A^13.3)`. The same bound with
`M=max(2^A,3^K)` holds for either sign. This follows from
`1-exp(-x)>=x/2` for 0<=x<=1 and monotonicity for x>=1.

[[theory/g0_cycles/L1090_full_tail_head_nonvanishing/_index|L1090 supplies the nonzero actual heads]].

Here assume an actual positive integer cycle, so Q and all b_i are
integers and Delta>0. Work with any one of the all-cell transforms.

Let 1<=i_1<...<i_s<=K-1 be the nonzero b_i outside i=0, and put

    W=sum_i |b_i|,       H=|Q|,       R=3H+W,       theta=A/K.

All are positive. Define i_0=0 and let B_j now denote the head at
the cut i_j (rather than at every odd index). The full tail equation
gives, for j<s,

    2^C_(i_(j+1)) divides B_j.

It is legitimate to use this divisibility because B_j is a nonzero
integer, by L1090 and original integrality. Meanwhile theta>log_2 3
and 2^C_i<=2^(theta i) imply

    |B_j| <= (3H+W) 2^(theta i_j) = R 2^(theta i_j).

For each term this uses
`3^(i_j-i_h)2^C_(i_h)<=2^(theta i_j)`; it does not require a near cell.
Since `2^C_(i_(j+1))>2^(theta i_(j+1)-1)`, each gap satisfies

    3^(i_(j+1)-i_j) < 2R.

At the final support index,

    B_s 3^(K-1-i_s)=Q2^A.

Thus `3^(K-1-i_s)` divides Q and is at most H. This needs no unique
least 3-adic term: a lower bound on v_3(Q) is enough. Multiplying yields

    3^(K-1) < H[2(3H+W)]^s       if s>=1;
    3^(K-1) <= H                 if s=0.

This is a **necessary** inequality. The input H is the actual integer
quotient of the full transformed word. It is not a freely chosen
auxiliary integer.

For a bound depending on the word coefficients, put M_0=2^A. The weight
of each b_i in I is at most M_0/3, because

    3^(K-1-i)2^C_i
      <= 3^(K-1)(2^A/3^K)^(i/K) <= 2^A/3.

The published input stated above gives
`Delta >= M_0/(2A^13.3)`. Therefore

    H <= (2/3)W A^13.3 < W A^14.

Combining the two bounds, including the s=0 case, gives the convenient
integer inequality

    3^(K-1) < [8 W A^14]^(s+1).                 (P1)

This covers every positive cell, not only a near neighbor of 3^K.
The use of positivity is exactly theta>log_2 3 and Delta>0. The use of
integer closure is the nonzero-integer head divisibility and H>=1.

## Coefficient size is bounded by jump complexity

Write d_i=q_i-C_i, and let

    J_h = #{i: d_i != d_(i-h mod K)},
    d_h = gcd(h,K),       D=max_i d_i-min_i d_i.

J_h is a count of changes under this specific permutation; it is neither
the odd/even block count m nor, except in the coprime two-level case,
twice the level-arc count. If gcd(h,K)=1 the permutation is one cycle.

For K<A<2K, the actual spacings q_(i+1)-q_i are at least one and the
baseline spacings C_(i+1)-C_i are one or two. Hence

    d_(i+1)-d_i >= -1,

with the cyclic convention d_K=d_0. Every integer level between the
minimum and maximum must occur. A single permutation cycle with J_h>0
has J_h constant runs, so

    D <= J_h-1       if gcd(h,K)=1 and J_h>0.

If J_h=0 in that case, D=0. More generally a permutation with d_h
cycles has at most J_h+d_h constant runs, whence `D<=J_h+d_h-1`.

After the chosen clearing S, every S a_i lies in [1,2^D]. There are at
most J_h+g nonzero b_i, each of magnitude at most 2^(D+1). Outside
i=0 there are at most J_h+g-1 nonzero b_i. Thus

    W <= (J_h+g)2^(D+1),       s+1<=J_h+g.

Choosing h coprime to K, for J_h>0, (P1) implies

    3^(K-1) < [8(J_h+g)2^J_h A^14]^(J_h+g).    (P2)

If J_h=0, then W=g and the corresponding bound is
`3^(K-1)<[8g A^14]^g`. In a coprime cell g=1, (P2) forces the
level-jump count to grow at least on the order of sqrt(K) along any
unbounded sequence of hypothetical integral cycles. More precisely its
logarithm is the explicit bound

    (K-1)ln 3 < (J_h+1)[ln(8(J_h+1))+J_h ln 2+14ln A].

For any fixed g and J_h this is an effective finite bound on K. It is
not an exclusion of the remaining finite words and it is not a bound
on g or J_h for an arbitrary integer cycle.
