---
name: research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/native_boundary
desc: "A local base-72 rule exactly represents the native guard; an integer certificate blocks only its additive digit-rank repair."
tags: []
sources: []
created: 2026-10-30T12:47:57Z
updated: 2026-10-30T12:47:57Z
---

# research/record_depth_duality/escaping_images/record_clocks/source_certificates/compiler_certificates/integer_sources/source_qualified_bounds/native_boundary

***

For a finite base-72 digit configuration a=(a_i), set

    (M_9 a)_i=9(a_i mod 8)+floor(a_(i-1)/8).

Writing a_i=8q_i+r_i proves that this represents multiplication
by 9, with output digits between 0 and 71. Thus

    (C a)_i=(M_9(M_9 a))_(i+1)

is a radius-one rule representing multiplication by 9/8. The
native update adds e/8 by injecting 9e at base-72 position -1
with the ordinary carry. For an integer G its fractional digit
before injection is 9(G mod 8). The fractional part vanishes
exactly for G mod 8=0,e=0 or G mod 8=7,e=1. This is precisely
the native guard, not an additional restriction.

The exact checker covers every G=0,...,7200 with both digits,
40 pure updates from 1 and the entire finite native paths of
56,1927,9664,4374016,434769975929407. The pure multiplication
from 1 has its lowest nonzero position at -t after t updates.
Boundary injection is the term that can prevent this on a valid
native path and must not be omitted.

Every integer row already has eventually zero spatial tails. Its
width can grow, so finite propagation and those tails do not imply
temporal periodicity or a finite state space. The ordinary full-digit
sources 1 and 137 also have increasing integer rows; a proof using
only spatial finiteness would wrongly exclude them. The binary
boundary condition remains the essential unpaid input.

[[theory/models_computation/L13125_additive_native_digit_rank_obstruction/_index|The additive-rank obstruction]] tests a
concrete repair V(G)=b+sum_d w_d N_d(G). Its globally bounded-below
hypothesis forces nonnegative weights. The retained exact 65-edge
combination has count difference 2005 in every digit coordinate,
and source lifts preserve it above every threshold with any fixed
native past and future padding. Every eventually nonincreasing
score of this particular form is constant.

A transparent strict-descent obstruction is

    12646520 -> 14227335,
    [33,63,38,8]_72 -> [38,8,33,63]_72,

with digits listed most significant first. For every t=2 mod 4,
put B=72^t, a=(8B-9)/17, b=(9B-8)/17. Since B=-1 mod 17,
these are positive integers below B, and
9(Ba+b)=8(Bb+a). Thus the native edge rotates two blocks and
preserves every additive digit score. The 65-edge certificate is
stronger: even weak eventual monotonicity forces a globally
bounded-below score to be constant.

This rules out the tested additive repair. Position-dependent,
nonlinear, finite-memory carry-conditioned and source-specific ranks
remain outside its hypotheses. The local representation alone has
not supplied native termination; its first test and scoped failure
are retained so that a different boundary argument must identify
the additional arithmetic structure it uses.
