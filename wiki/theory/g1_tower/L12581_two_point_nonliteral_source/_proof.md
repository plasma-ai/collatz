---
name: theory/g1_tower/L12581_two_point_nonliteral_source/_proof
title: "Two source evaluations do not replace the literal law \u2014 proof"
desc: |
  An explicit nonliteral nonnegative integer series has both source roots, finite real mass and arbitrarily long zero gaps.
tags: []
sources: []
created: 2026-10-30T08:26:28Z
updated: 2026-10-30T08:26:28Z
---

# Two source evaluations do not replace the literal law — proof

***

Put rho=2/3, N=2m-2 and

    A=P0+P1 X+P2 X^2,
    deg(P0,P1,P2)<=(m-1,m-2,m-2),
    A(z,F)=O(z^N),
    ||A||_w=sum_(j,a)|P_j[a]|rho^a.

Write Lambda_m for this native integral contact lattice, and gamma=log2(4/3).
For a binary word, a complete even block of length r after E earlier even
letters and at odd ordinal j contributes c_j=2^E(2^r-1); c_j=0 if no block
occurs there. These are its complete literal coefficients.

These are the native integral contact forms. The fixed positive cone means
(P0(rho),-P1(rho),P2(rho)) is coordinatewise nonnegative and nonzero.
It is sufficient for selection at every negative argument -C with C>0.

There is a nonnegative nonliteral integer series
F with finite real rho-mass, unbounded late zero gaps, F(1)=-1 and
F(rho)=-3 in Q_2. It is nonrational. Both evaluations are of the full
convergent 2-adic series, not of changing finite realizers.

Set B_0=0, M_0=3, T_0=1. At stage j>=0 put

    h=j+2, L=2^(2j+3),
    a=(-3M_j+2T_j) mod L in [0,L),
    b=(3M_j-3T_j) mod L in [0,L),
    c_(B_j)=a, c_(B_j+1)=b,
    B_(j+1)=B_j+h,
    T_(j+1)=T_j+a+b,
    M_(j+1)=3^(h-1)(3M_j+3a+2b)/2^h.                (TP)

All other coefficients vanish. Inductively M_j and T_j are positive
integers divisible by 2^j; both a,b are divisible by 2^j. The definitions
give 3M_j+3a+2b=0 mod L and T_j+a+b=0 mod L. Hence M_(j+1) is integral
and divisible by 2^(j+1). Moreover T_j<L and
0<T_j+a+b<3L, so T_(j+1) is either L or2L, a power of two.

At each cut B_j exactly

    3+F_<B_j(rho)=rho^B_j M_j,
    1+F_<B_j(1)=T_j.

The valuations tend to infinity, proving both evaluation identities.
Coefficient valuations tend to infinity too, so evaluation at1 is valid.
Since B_j=j(j+3)/2 and a,b<L,

    sum c_k rho^k <= sum_j 2^(2j+4)rho^(j(j+3)/2)<infinity.

There are infinitely many nonzero deposits (a finite nonnegative
polynomial cannot take value-3 at positive rho) and arbitrarily long zero
blocks. The usual recurrence propagation therefore excludes a rational
formal series. Despite powers of two at every COMPLETE PAIR boundary,
the first coefficients are (1,6,26,30), and

    1+c0+c1+c2=34,

so the deposit-by-deposit literal law fails exactly there.

For this fixed ordinary source C=3 the integer consumer applies. The
mass is bounded and D=O(sqrt(N)), so (1+M)^2(4/3)^D is subexponential,
whereas every cone or selected form costs at least 2^(gamma(m-1))/9.
Thus the whole two-evaluation-only version of the supplier is false,
even with polynomial prefactors. This is not a literal H1 counterexample;
it pinpoints the fine literal information omitted by that shortcut.

For completeness, the fixed-source consumer used above follows directly:
3^(m-1)A(rho,-3) is an ordinary integer. Source substitution and contact
give divisibility by2^(2m-2). A nonzero value therefore forces
||A||_w >= (4/3)^(m-1)/9. This applies to the entire selected class,
not only to a positive cone or a prescribed image.

The nonrationality argument uses an eventual linear recurrence for the
coefficients of a rational series. Choose a late zero block at least its
order; the recurrence would propagate zero forever, contrary to infinitely
many nonzero deposits. Pair-boundary powers of two do not repair the failed
deposit-by-deposit cumulative identity.


The argument is author-recorded. [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|The shared evidence checks the finite constructions and exact arithmetic at their stated scope]].
