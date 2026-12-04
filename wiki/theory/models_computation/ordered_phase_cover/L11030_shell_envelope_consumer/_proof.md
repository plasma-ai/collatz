---
name: theory/models_computation/ordered_phase_cover/L11030_shell_envelope_consumer/_proof
desc: Telescoping eligible-site counts and positive shell summation give the explicit conditional bound.
tags: []
sources: []
created: 2026-10-29T14:25:53Z
updated: 2026-10-29T14:25:53Z
---

# theory/models_computation/ordered_phase_cover/L11030_shell_envelope_consumer/_proof

***

Write beta=A/r and t=A-r. All objects are the literal native ones of
[[theory/models_computation/ordered_phase_cover/L11027_positive_crt_majorant/_index|L11027]],
including original B, h_lo, W, Q2=2^M, Q3=3^n and Q=Q2 Q3.
Let N=ceil((M+1)/beta), K be the number of distinct common classes,
P_c=|F_c||G_c| and P=sum_c P_c. Identical signed-time signatures are
represented once. Repeated rank labels may be independently freed only
as the established containment enlargement.

## Native cardinalities

For a common class c=(q,s_0), let p_i=floor((q+iA)/r) and
b_i=p_(i+1)-p_i, for signed i. Eligibility
0<(q+iA mod r)<t implies b_(i-1)=2. Thus the eligible sites on
any consecutive segment of length L are at most its telescoping sum
of b-1, which is strictly less than (beta-1)L+1. Excluding rank zero
can only reduce the count.

A nonzero forward increment at i has p_i+s_0-1<M. Its sites lie
in a prefix of length L<(M+1)/beta, since q,s_0>=0. Consequently

    E2 < (beta-1)(M+1)/beta + 1 < 3M/7+2.

For the backward n sites the same telescoping argument gives

    E3 < (beta-1)n+1 < 3n/4+1.

Distinct valuations make every subset residue distinct. For the
binary cube the least valuation of a nonzero signed subset cannot
cancel; for the ternary cube its coefficient is 1 or -1 modulo three.
Hence |F_c|=2^E2 and |G_c|=2^E3. Since 2^(3/4)<3^(1/2),

    |F_c| < 4 Q2^(3/7),
    |G_c| < 2 Q3^(1/2).

The first-powers convention gives Q2<=2B and Q3<=3B. Therefore

    P_c < 24 B^(13/14),     P < 24 K B^(13/14).

The displayed constant follows from the integer comparison
8^14 * 2^6 * 3^7 < 24^14. These are cardinalities, not a claim of
equidistribution or independent realization by an ordinary cycle.

## Positive shell summation

More generally suppose the H8 inequality holds with constant C>0
in place of 8. Summing it over common classes yields

    N_j <= C K + C P(T_j+1)/Q.

Set alpha_0=2 and alpha_j=2W^2/(W^2+T_(j-1)^2) for j>=1.
The shell certificate is

    U=alpha_0 N_0+sum_(j>=1) alpha_j(N_j-N_(j-1)).

Summation by parts expresses this in the cumulative N_j with
nonnegative coefficients, because alpha_j decreases. Substituting
the cumulative upper bounds is thus legitimate. The constant term
costs 2 C K. For the linear term,

    2(T_0+1)+sum_(j>=1) alpha_j(T_j-T_(j-1)) <= 6W+2.

Indeed T_j-T_(j-1)<=T_(j-1), so the jth summand is at most
2W/2^(j-1). Their sum is at most 4W; clipping the last threshold at
Q does not increase it. Hence, since W is a positive integer,

    E <= U <= 2 C K + (C P/Q)(6W+2)
        <= 2 C K + 8 C P W/Q
        < C K(2+192 B^(-1/14)) <= 194 C K.

Here W<B and Q>B^2 refer to the original phase interval and full
native powers. No change of anchor was made.

## The explicit constant

The rank signatures have at most 3(N+n+1) breakpoints, namely the
residues -iA,1-iA,t-iA for -n<=i<=N. There are at most two permitted
initial levels per representative. Therefore K<=6(N+n+1).
Since N<=M+1 and n<=M, K<=12(M+1). With C=8,

    E <= U < 18624(M+1).

For k=floor((M-1)/16), use

    M+1 <= 32(k+1) <= 32*2^k <= 32*2^((M-1)/16).

As B>=2^(M-1) and 18624*32<2^20, this proves

    |J(r,A)| <= E <= U < 2^20 B^(1/16).

## Standing and exact missing premise

This proves an implication from H8, not H8 itself. Its finite first
tests cover every common class and shell in 16 specified cells and
do not extend to the unbounded tail. The support-spacing inequality
still pays an uncontrolled span factor and does not supply H8.

The argument requires no irrationality estimate. Applying its
conclusion to the existing full-band consumer uses that consumer's
qualified L328 premise. All-height and noncoprime sources, actual
nonidentity successor order, and strictly smaller ordinary unit
cycles remain outside this conditional result. Ordinary integrality
is consumed in the inherited inclusion of each actual phase in
the same-class native integer join. The kernel algebra alone does
not exclude the native minus-sign or multiplier-five controls.
