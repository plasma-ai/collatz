---
name: theory/g0_cycles/L1094_two_arc_coprime_shell/_proof
title: "One or two cyclic level arcs cannot close positively: proof"
desc: "Proof of the stated claim, with its exact scope and inputs."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# One or two cyclic level arcs cannot close positively: proof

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

[[theory/g0_cycles/L1093_one_arc_coprime_shell/_index|L1093 supplies the one-arc case and the endpoint unit identity]].
The symbols C_i,r_i,S and tau_r have that claim's definitions, with
tau_K=3^(K-1)/2. We need only consider exactly two arcs.

For a nonwrapping two-arc set `[a,b) union [c,d)`, with
`0<=a<b<c<d<=K`, the shell unit identity in L1093 gives

    I=3^(K-1)+2(tau_a-tau_b+tau_c-tau_d)=Q Delta.  (T1)

When a=0 and d=K this set has only one cyclic arc, excluded by L1093.
A genuine wrapping two-arc set is
`[0,a) union [b,c) union [d,K)`, `0<a<b<c<d<K`; its equation is

    I=3^(K-1)-tau_a+tau_b-tau_c+tau_d=Q Delta.     (T2)

Expansion of (T1) gives seven displayed monomials, but the two constant
3-powers combine into `(3Q+1)3^(K-1)`, leaving six terms. Q and 3Q+1
are variable coefficients with uncontrolled prime support. No general
fixed-S theorem is invoked.

## 1 Normalize the endpoints before taking valuations

Absorb endpoints r=0 or r=K into the constant. Equations (T1)–(T2) have
the common form

    Q Delta = c_0 3^(K-1)
                 +lambda sum_(j=1)^s epsilon_j 3^(K-1-i_j)2^C_i_j,
    1<=i_1<...<i_s<=K-1,   s<=4,
    lambda in {1,2}, epsilon_j in {-1,1}, c_0 in {0,1,2,3}.     (T3)

The indices i_j are **word positions of the level endpoints**, sorted in
word order, not the numerical endpoint levels. Sorting in word order is essential for both valuations. For (T1), an endpoint at 0 makes c_0=3;
one at K makes c_0=0. Interior (T1) and (T2) have c_0=1.

If s=0 the unit constant excludes closure. Otherwise the unique smallest
3-adic valuation on the right belongs to i_s. Hence Q is nonzero and

    v_3(Q)=K-1-i_s.                               (T4)

Writing H=|Q|, this yields `3^(K-1-i_s)<=H`.

For j>=1 put

    B_j=(3Q+c_0)3^i_j
       +lambda sum_(h<=j) epsilon_h 3^(i_j-i_h)2^C_i_h,

and let i_0=0, B_0=3Q+c_0. For j>=1, B_j is nonzero modulo 3 because
its last summand is the unique term not divisible by 3. B_0 also cannot be
zero on a closure: the first endpoint would then be the unique smallest
2-adic term in (T3) rewritten as an equation for Q2^A. Since
`C_i<=A-2`, that endpoint has lower 2-adic valuation than Q2^A.

For every 0<=j<s the same equation gives

    2^(C_i_(j+1)+v_2(lambda)) | B_j.              (T5)

These are nonzero integer divisibilities. This nonvanishing fact is the
extra structure missing from the general seven-term discussion.

## 2 Bound Q with exact constants

Let `M=max(2^A,3^K)`. Every tau_i<=M/3. Separating positive and negative
terms in (T1), and separately in (T2), gives `|I|<=5M/3`.
Rhin gives `|Delta|>=M/(2A^13.3)`. Therefore

    H <= (10/3) A^13.3 <= 4 A^14.                 (T6)

This bound keeps Q as an integer coefficient; it does not call Q an S-unit.

## 3 Near cell: 3^K<2^A<2*3^K

Here `2^C_i<2*3^i` and, since A/K>log_2 3,
`2^C_i>3^i/2`. Thus

    |B_j| <= (3H+3+4j)3^i_j,
    3^(i_(j+1)-i_j)
        < 2^(1-v_2(lambda))(3H+3+4j).

Multiplying (T5)'s resulting bounds and using (T4) gives the simple uniform
four-endpoint consequence

    3^(K-1) < 16 H(3H+15)^4
              <= 64*13^4 A^70.                   (T7)

For the last inequality use (T6) and `3H+15<=13 A^14` for A>=2.
Since A<2K, (T7) is impossible for K>=512. The base check is the exact
integer inequality

    3^511 > 64*13^4*2^700.

The ratio `3^(K-1)/(2K)^70` increases thereafter: its successive quotient
is `3/(1+1/K)^70>1`, since
`(1+1/K)^70 <= 1/(1-70/K) <=512/442<3` for K>=512.
There is exactly one possible near-cell A for each K,
`A=bit_length(3^K)`.

## 4 Far positive cells: 2^A>2*3^K

Now `Delta>M/2`, so (T6)'s elementary size predecessor gives H<=3 and
`|3Q+c_0|<=12`. Since `log_2 3>3/2`,

    C_i>3i/2-1,       2^C_i<=4^i.

The first endpoint has i_1<=3. For subsequent endpoints, (T5) and
`|B_j|<32*4^i_j` give

    i_(j+1) < 4+(4/3)i_j.

Hence the successive upper bounds are 3, 7, 13, 21. Equation (T4) and
`v_3(Q)<=1` force **K<=23**. Equality `2^A=2*3^K` is impossible.

## 5 Exact finite remainder

`evidence/util/two_arc_census.py` in the shared research evidence checks every coprime near cell with K<=511 (312 cells)
and every coprime far positive cell with K<=23, A<2K (57 cells).
For level endpoints use the integers `T_r=2tau_r`, including
`T_K=3^(K-1)`. Ordered pairs are retained only when a<b<c<d. The two
congruence targets for `T_a-T_b+T_c-T_d` are

    -3^(K-1)       for (T1),
     2*3^(K-1)    for (T2).

The sweep inserts all first pairs with b<c and queries all second pairs
(c,d), so it examines every four-endpoint choice in O(K^2) operations per
cell, including the boundary choices. There are 13,489,294 second-pair
checks, each with up to two target lookups. **There are no modular equation
hits at all**, even before checking letter admissibility. The checker regenerates every cell from the stated ranges; its per-cell output is disposable.

A separate direct carry enumeration through K=16 checks 37,712 endpoint
patterns at 32 positive cells and also finds no hit. Separately,
`evidence/util/shell_reconstruction.py` in that evidence checks the identities against direct carries on
18,132 admissible two-arc words through A=25, including 5445 wrapping ones.

This completes the two-arc proof, at author standing with the stated source
qualification. Through the phase bridge proved with L1093 it applies to the
binary standard-deviation family as well. It supplies no reduction of a
general integral word to that family.
