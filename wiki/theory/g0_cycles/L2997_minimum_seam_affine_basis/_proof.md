---
name: theory/g0_cycles/L2997_minimum_seam_affine_basis/_proof
desc: "A minimum seam supplies a native-index-one difference basis; strict independent affine forms are equivalent to paid class emptiness."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T07:00:00Z
---

# theory/g0_cycles/L2997_minimum_seam_affine_basis/_proof

***

This repair uses the full homogeneous span of actual phase differences.
It does not assert membership in a fixed residue-graph circulation space
or preservation of the prescribed odd part in L2993.

Let X be the minimum of a positive unit shortcut cycle. It is odd, since
an even minimum maps to a smaller positive number. Its preceding shortcut
row is even, since an odd predecessor would equal (2X-1)/mu<X. Hence

    x_-1=2X,       x_0=X,       x_1=(mu X+1)/2.

Set U=x_0-x_-1, V=x_1-x_0. Then

    -U=X,                 (mu-2)U+2V=1.                   (T1)

The second right side is c for actual forcing c. At any actual 01
transition the same identities hold with X replaced by that odd label.
They hold as affine-row identities, not just on evaluation at S/D. The
10 version is also valid: -U-2V=x_i and mu U+2(mu-2)V=c.

Let C=r+QZ be a complete ordinary class of a window containing the seam,
and I=[l,H] the paid interval for the same root. Q is native. The endpoint
vectors of U,V at r,r+Q have determinant of absolute value |c|Q/2.
At an 01 transition whose odd label is aX+b it is |c a Q|/2. As a has
only native numerator and denominator and the endpoint vectors are integer,

    [Z^2 : native-saturated span(U,V)]
        = |c|/native_part(c).                              (T2)

For unit forcing this is exactly one. Thus the fixed filter z-1, with
two consecutive actual shifts, supplies a controlled image. This does
not contradict the unbounded-index C_p family, which chooses a different
filter. It supplies no index theorem for every possible filter.

If C misses I, put r_-=r+Q floor((l-r)/Q), r_+=r_-+Q. Then
r_-<l<=H<r_+. For mu=3,c=1 the three-label forms

    F=(r_-+1)x_-1+(r_--1)x_0-2r_-x_1 = X-r_-,
    G=-(r_++1)x_-1+(1-r_+)x_0+2r_+x_1 = r_+-X             (T3)

have integer coefficients of sum zero. Their complete native divisors
are exactly Q, since the slopes are +1,-1 and the constants vanish on C
modulo Q. Their paid heights are strictly below Q. They are positive on
I and F+G=Q supplies independent nonvanishing. There is no native lift,
factorial or uncharged coefficient: the largest coefficient is at most
2 max(|r_-|,|r_+|)+1. The support is [-1,0,1], but the complete window
supplying Q is still charged. These are integer combinations of degree-one
phase differences, not a claim that every such combination is a single
bare monomial-evaluation minor.

Conversely, if C meets I at n, every strict class-integral form vanishes
at n. Two independent affine forms cannot both do so. Therefore this
full unit-seam image has an independent strict pair exactly when C misses
I. This closes the wider basis/index interface, leaving the located
endpoint supplier open. It does not invalidate source-based exclusion
of a common zero, such as the earlier primitive seam example.



## Verification scope

This is a complete author-recorded argument at the stated hypotheses. [[research/g0_cycles/cyclic_lag_minors/closing_norms/evidence/_index|The exact evidence declares its finite inputs and arithmetic]]. No independent review or target solution is asserted.
