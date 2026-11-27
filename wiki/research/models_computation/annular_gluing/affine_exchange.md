---
name: research/models_computation/annular_gluing/affine_exchange
title: "Coupled affine forms for center exchanges"
desc: "Two anchored center forms give a resultant constraint; a cumulative exchange-cost bound remains open."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-26T06:28:43Z
---

# Coupled affine forms for center exchanges

***

The [[research/models_computation/annular_gluing/_index|whole-conjecture sketch]] needs a bound on return
corrections at one original positive integer. The following identities are
proved and tested, but no such cumulative bound is supplied. They retain
joint address dependence, outside the scalar and separated classes already
refuted.

## Repeated branches and the original anchor

Carry the original prefix data (ell,A,C) through every eliminated return:

    n=(3^ell*m+C)/2^A,
    v2(D*n-c)=v2(D*3^ell*m+D*C-c*2^A)-A.             (11)

Here c/D is the periodic center of an actual repeated affine return branch.
For a branch word of length r and total valuation B, its center has
D=2^B-3^r and c equal to its affine carry. If the same word repeats k times
on an integer n different from c/D, exact divisibility gives

    k*B+1 <= v2(D*n-c) <= log2|D*n-c|.               (12)

The extra 1 follows because the final point and c/D are both odd 2-adic
integers. Thus a fixed repeated branch has a finite arithmetic budget. This
is the useful content behind the already-tested shadow bounds, not a global bound. The n_k renewal family and the 112 rational shadows are its
first tests and show exactly why the prefix in (11) cannot be reset after
each branch change. A further exact check retains the prefix for n_k after
the valuation word 12: (ell,A,C)=(2,3,5), and the numerator for the center -1
is 9*n_k+13=2^(6k+2). Its valuation is A plus the renewed depth. Even the
affine offset 13 is constant in this family, so charging renewal merely to
growth of that offset is not justified; the original integer must remain in
the estimate.

## Two-form exchange constraints

One proposed construction prices exchanges using **two coupled affine
center forms**, retaining their common original center and the original
positive integer. This is a proposed tool, not a supplied arithmetic bound.
For a prefix of length t, valuation A_t and carry C_t, put

    D_t=2^A_t-C_t-3^t,
    2^A_t*(c_t+1)=3^t*(c_0+1)+D_t.                 (24)

Eliminating the common center between two prefixes s<t gives

    3^s*2^A_t*(c_t+1)-3^t*2^A_s*(c_s+1)
       =3^s*D_t-3^t*D_s.                           (25)

If the right side is nonzero, its ternary valuation bounds the smaller
of the valuations of the two left summands. This is a concrete constraint
on simultaneous bonuses at different returns; it is absent when each
center is optimized independently. The original positive orbit satisfies

    2^A_t*(n_t-1)=3^t*(m-1)-D_t,                   (26)

so the determinant data and the positive anchor must remain coupled. A
successor would try to allocate the cost of changing centers using (25)
and (26), together with the already available non-return escrow, rather
than assume that a single center can be retained forever. The needed new
input is a bound on the cumulative uncompensated exchange costs along
one actual orbit. The identities alone provide no such bound. This is
not claimed to be strictly weaker than C or to warrant a K classification.

Its first test has been run, not deferred. The two return words 21 and 12
give D_2=-8 and -6 respectively. The screen constructs centers following
each exact word and verifies (24)--(26) and every pair identity (25).
It also makes the same test on the complete four control cycles, using
the natural replacement
D_t=2^A_t-b*C_t-a^t for the map an+b. Their final D values are
4, 2224, -36, and -48. Thus merely requiring a nonzero resultant cannot
exclude cycles: the controls have one too. Any proposed packing of the
exchange costs must use additional structure of the positive 3n+1 orbit
and must fail a unit-payment sum on those cycles.

This successor is outside the refuted hypotheses because its cost can depend
jointly on the two forms, the actual return word, and the original positive
integer, and need not be logarithmically bounded. It has not yet supplied
an estimate. The available positive input is the conditional
uniform non-return payment, not a claim that the global problem has become
a weak remainder.
