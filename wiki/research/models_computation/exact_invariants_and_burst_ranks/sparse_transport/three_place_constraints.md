---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/three_place_constraints
title: "Coupled endpoint heights and complete carry detection"
desc: "Two endpoint heights are dependent; exact finite counts and carry completeness retain the one-source arithmetic gap."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# Coupled endpoint heights and complete carry detection

***

Keep the native constants A=3^40, B=2^63, M=A-B, d=3^19.
For an actual integer path B Y_next=A Y+Md epsilon, d divides Y_i
after the first step because Y_(i+1)=-d epsilon_i modulo A.
Only at those indices normalize V_i=Y_i/d. Then

    B V_(i+1)=A V_i+M epsilon_i,
    V_i=-epsilon_i mod B, V_(i+1)=-epsilon_i mod A.

The native congruence V_i=c0 d^(-1) modulo M is retained. Dropping
it overcounts possible originals.

## Correct two-endpoint and real-place identities

For a length-L code,

    B^L V_L-A^L V_0
       = M sum_(i<L) epsilon_i A^(L-1-i)B^i,
    rho^L V_0 <= V_L <= rho^L(V_0+1)-1.                 (1)

The additive error is not bounded by one: for three consecutive ones,
rho^3-1>1. Let k_i=(V_i+epsilon_i)/B and
delta_i=epsilon_(i+1)-epsilon_i. These are integers and
B k_(i+1)-A k_i=delta_i. With theta=B/A and
eta=lim_(n->infinity) theta^n k_n, summing the recurrence gives

    k_n-eta rho^n
       =-(1/A)sum_(j>=0)delta_(n+j)theta^j.             (2)

Nonzero delta terms alternate. If the first change is at offset g,
the absolute value in (2) is at most theta^g/A. Formula (2) is a
necessary confinement identity, not an exclusion theorem. The
(A,B)=(3,2) binary control has every positive integer admissible.

Let F_L be the least initial residue modulo B^L belonging to a word.
Distinct binary words give distinct F_L: at their first differing
digit i the residue difference has exact 2-adic valuation 63i.
When F_L<B^L, (1) already implies V_L<A^L, and

    F_L<=X implies V_L<=rho^L(X+1)-1.                   (3)

Thus matching this past-height restriction to the future restriction
does not save any additional word. Independent multiplication of the
two counts is invalid.

## A stronger count remains open

A proposed sufficient bound on the larger integral V system is

    #{words:0<F_L<=X} <= C X 2^(-(c-1)L),
    1<c<63, 1<=X<=2^(cL/2).                            (4)

For a fixed X, once both L>log_2(CX)/(c-1) and
L>=2log_2(X)/c, the integer count would be zero. This is a logarithmic
stopping estimate and is stronger than qualitative native pair extinction.
No such estimate is established.

Exact meet-in-the-middle enumeration gives the following values.
The interval [0,floor(sqrt(B^L))] contains only the zero word in
each listed case. A separate brute enumeration verifies the counts
and minima through L=12.

| L | 1 | 2 | 4 | 8 | 12 | 16 | 20 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Least positive F_L bitlength | 63 | 125 | 247 | 495 | 742 | 992 | 1239 | 1483 |

These finite zeros do not determine an asymptotic exponent. The
joint past/future counts are identical by (3).

## Why a uniform Fourier bound is insufficient by itself

For the uniform measure on the 2^L distinct residues, let

    muhat(h)=product_(i<L)(1+exp(2 pi i h g_i/B^L))/2,
    g_i=-M A^(-i-1)B^i mod B^L.

Expanding the nonnegative Fejer kernel and retaining its diagonal
terms proves

    sum_(|h|<=H)(1-|h|/(H+1))|muhat(h)|^2
       >=(H+1)2^(-L).

The weight sum over nonzero h is H. Consequently

    max_(1<=|h|<=H)|muhat(h)|^2
       >=((H+1)2^(-L)-1)/H.                            (5)

For H of order B^L/X in the range of (4), this lower bound has
order 2^(-L). A discrepancy argument that replaces every nonzero
coefficient by one uniform absolute supremum cannot certify the
one-atom error scale 2^(-L) by such decay alone. This is a limitation
of that implementation, not of arithmetic Fourier cancellation or
specially chosen test functions. No external Fourier theorem is
used as a premise.

## Past residues and a complete carry test

For a width-w integral relation at offset t, and k<=t,

    B^k Z_t = Md sum_(j<k)A^(k-1-j)B^j
                    sum_m c_m epsilon_(t-k+m+j) mod A^k.

A nonzero past residue detects Z_t and may supply a ternary divisor.
Shifting an old contact relation can leave every such residue zero:
if its old forward contacts continue through t, then
B^t Z_t=A^t Z_0. Fresh full kernels on the four unchanged originals
give six vectors detected by past residues when their native residue
and every carry available in those retained finite paths fail.
This says nothing about indefinite carry failure.

For the native carry sum T_u of L8075,

    B^(w+u)Z_(t+w+u)=A^(w+u)Z_t+Md B^w T_u.

On an infinite actual path, if Z_t!=0, any u with
63(w+u)>v2(Z_t) forces v2(T_u)=v2(Z_t)-63w<63u.
If Z_t=0, B^u divides T_u for every u. Thus indefinite carry
failure is exactly actual evaluated zero. Given C>=|Z_t|, the
sufficient finite lookahead 63(w+u)>floor(log_2 C) still pays the
original source height. It does not supply nonvanishing.

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/affine_quotient_selection|The full affine quotient identifies that remaining source-specific zero set]].
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/window_quotients/_index|The exact finite evidence reconstructs the counts, original paths and residue tests]].
