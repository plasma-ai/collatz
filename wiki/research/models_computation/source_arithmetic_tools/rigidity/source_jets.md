---
name: research/models_computation/source_arithmetic_tools/rigidity/source_jets
title: "Affine source roots and derivative repairs"
desc: "Exact positive-source failures of conductor-preserving differentiation and specialized same-word lifts, with the fully symbolic price."
tags: []
sources: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# Affine source roots and derivative repairs

***

Use w_i=(p-q)u_i+c0+1 and s_i=1-e_i, so
q w_(i+1)=p w_i-(p-q)s_i. Suppose an integral row gamma makes the sums
of s_(i+j) and w_(i+j)s_(i+j) constant, respectively t and C, for
0<=j<L. Since s_i^2=s_i, with R=p-q,

    N_j=(p+q)sum_i gamma_i w_(i+j)^2-2p C+R t,
    q^2 N_(j+1)=p^2 N_j.

The second equality uses the moments at j; define N_L by the same fixed
C,t. At integral endpoints q^(2L)|N0. For a positive path w_i>=1,
the full absolute bound is

    |N0|<=(p+q)w0^2 sum_i |gamma_i|lambda^(2i).

A nonzero coefficient row does not imply N0!=0. Defective periodic
sources share exact zeroes of the linear and quadratic equations. The
positive 3/2 tests instead have nonzero selected values and pay their
entire q^(2L) threshold. Neither case supplies a contradictory integer.

## Differentiating the original source loses precision

At p/q=3/2, w0=2, L=3, T=12, use

    gamma=(27,24,-25,4,45,-74,15,-14,8,0,0,0,0).

The actual-source moment equations hold and the quadratic leading
coefficient vanishes. The resulting source polynomial is

    P(X)=-(45/8)X+45/4.

Clearing D=8 and dividing the full content g=45 gives F=-X+2. Its
guaranteed source precision is K=2L+v2(D)-v2(g)=9 and F(2)=0, but
F'=-1 has valuation zero. Thus a source derivative does not inherit the
conductor of a value. This is a genuine ordinary positive 3/2 control.

The same row does not have source-independent moment constraints. Writing
w_i(X)=lambda^i X+b_i, its two mixed slopes are -45/8 and 1395/256.
The actual lift u0=1+2^16 keeps all sixteen carry digits, but the two
mixed-moment differences become -368640 and 357120. Keeping the word
has failed to keep the specialized equations; this is the exact missing
hypothesis of that lift inference.

## Fully symbolic repair

Impose constant sums of s, lambda^i s and b_i s across shifts, together
with leading-square cancellation and P(2)=0. There are five exact
integer-nullspace basis rows in the tested system. Every one gives a
nonconstant affine polynomial with primitive form -X+2. The first is

    P(X)=-(29153475/4)X+29153475/2,
    D=4, g=29153475, K=8.

Now the word length is N=15 and the lift u0=1+2^15 truly preserves the
symbolic constraints. Its primitive value is -2^15. Divided-difference
precision is only 8-15=-7. [[theory/models_computation/fixed_source_rigidity/L11282_affine_source_root_price/_index|The general affine cylinder price]]
explains this: a primitive affine polynomial vanishing at an integer s
is plus or minus (X-s), and any symbolic allowed displacement h must
satisfy K<=v2(h). Omitting either D or g gives the wrong comparison.

The symbolic repair is consistent but still needs a useful value at the
unchanged source. A constant-polynomial variant must prove the constant
nonzero; an identically zero row is not excluded by derivative cancellation.
This failure does not refute all source-polynomial constructions. The
digit-series differential of [[theory/models_computation/fixed_source_rigidity/L11283_cofinal_useful_module_pairs/_index|the full-module theorem]] is a
different operation and retains its own exact value and full price.
