---
name: theory/models_computation/L9727_ordinary_cut_packing_exclusion/_proof
title: "Ordinary cut packing excludes normalized A/B spread at most 512: proof"
desc: "An integer stopping-prefix bound and Rhin\u2019s 13.3 estimate exclude the flat A=P\u00b2Q,B=PQ source class."
tags: []
sources: []
created: 2026-10-29T17:51:17Z
updated: 2026-10-29T17:51:17Z
---

# Ordinary cut packing excludes normalized A/B spread at most 512: proof

***

## Stopping prefixes

Consider a primitive ordinary cycle whose distinct macro cuts are
positive integers z<=Z. Its prefix maps have form

    z -> (u*z+c)/2^S, with u odd and c integral.

A prescribed macro prefix with integral endpoint therefore determines
its starting z modulo 2^S. Let K=floor(log2 Z)+1, and at each cut stop
at the first macro prefix whose exponent sum S is at least K. Two
different cuts cannot have the same stopped prefix: their difference
would be divisible by 2^S>Z.

Suppose the alphabet's exponent lengths are E_j, its largest length is
L, and sum_j 2^(-s E_j)<=1. The stopped prefixes are prefix free;
their weights 2^(-s S) sum to at most one. Every leaf has S<=K+L-1,
so the number k of cuts satisfies

    k <= 2^(s(K+L-1)) <= 2^(s L) Z^s.                 (C)

This is a statement about distinct **integers**. Fractional cuts in a
rational cycle need not inject into these residue cylinders. It makes
no claim that arbitrary residues give a periodic ordinary source.

## Specialization to A=P^2Q, B=PQ

Here P=12122, Q=1212122, with

    x=(93312z+319)/13,
    P_z(z)=243z/256, Q_z(z)=(2187z+1)/2048,
    A_z(z)=(3^17 z+2^16)/2^27,
    B_z(z)=(3^12 z+2^8)/2^19.

The z cuts are positive integers congruent to 10 modulo 13. The
denominator-intersection proof is in L9718 and is re-used at precisely
that ordinary closed-source scope. The P/Q and A/B codes have unique
markers, so passage to the primitive odd cycle preserves the parse.
If n is its primitive odd period and k its A/B cut count, n<=17k.

Take s=1/22. The exact inequalities

    2^19*11^22>20^22,  2^27*3^22>7^22,
    11/20+3/7<1

give 2^(-19/22)+2^(-27/22)<1. Formula (C) yields

    n <= 17*2^(27/22)*Z^(1/22),
    n^22 <= 17^22*2^27*Z.                           (A1)

## All-height size estimate

Write a=243/256 and assume all A/B cuts are in [Z/512,Z]. The
smallest internal P/Q cut of an A or B block is at least a^2 times
its input. Every odd label inside P or Q is at least its input, so the
minimum odd label m satisfies

    m >= (93312/13)*a^2*Z/512 + 319/13.              (A2)

For an ordinary positive cycle,

    Delta=E ln2-n ln3=sum_i ln(1+1/(3x_i))<n/(3m).

Rhin's published Proposition, p.160, equation (7), gives
Delta>=E^(-13.3)>(2n)^(-13.3). Thus

    m < (n/3)(2n)^13.3.

Combine this with (A2). At spread 3 the coefficient of n^14.3 in the
resulting Z bound is c3=13*2^(223/10)/3^16<8/5; the exact certificate is
13^10*5^10*2^193<3^160. At spread 512 this gives

    Z < (4096/15)*n^(143/10).

Consequently (A1) forces

    n^(77/10) < 17^22*2^39/15.

The exact comparison 15^10*79335^77>17^220*2^390 proves

    n < 79335.                                      (A3)

The only external quantitative premise is [[../library/rhin_1987_pade_effective_measures/proposition|Rhin’s published Proposition, p.160, equation (7)]], specialized to E ln2-n ln3. Its analytic proof is imported, not reconstructed here. Neither L2919 nor L2921 is used here.

## Finite remainder from an actual native peak

A greatest P/Q cut is also a greatest A/B cut. It follows Q and is
followed by PP: P alone contracts, while P followed by Q would exceed
the maximum because (243/256)(2187/2048)>1. Hence

    Z=0 mod 2^16,
    2^11 Z=1 mod 3^7,
    Z=10 mod 13.

The least positive CRT solution is 759037952, with modulus 1863254016.
The checker recomputes these congruences and the unique positive residue.
Now (A2) gives m>=249283561949/26. The product identity implies

    0 < E/n-log2 3 < 1/(3m ln2) < 5.016*10^-11.

Rational logarithm intervals, using 90 terms of the positive atanh
series with its explicit geometric tail, check every 1<=n<79335. The
nearest fraction above log2 3 in that range is 75235/47468, whose gap
is greater than 3.3218*10^-10. The inequalities are checked as exact
fractions, not from these displayed decimals. This contradicts (A3).

**Conclusion.** no ordinary A/B cycle of normalized spread <=512
exists. All counts, integrality and the exact source domain are retained;
the result is a direct exclusion, not an auxiliary terminal descent.

[[theory/models_computation/L9718_integer_grouped_selector/_index|L9718 supplies the ordinary normalized coordinate and peak cylinder]].
