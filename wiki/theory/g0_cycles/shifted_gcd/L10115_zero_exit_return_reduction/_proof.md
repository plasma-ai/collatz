---
name: theory/g0_cycles/shifted_gcd/L10115_zero_exit_return_reduction/_proof
title: "Complete zero-exit covers and guarded integer descent"
desc: "Full ordinary input partitions, two contracting rational-control loops, and a finite component with explicit external exits."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Complete zero-exit covers and guarded integer descent

***

Write F for the partial ordinary map determined by n=14U-5 and
n'=(3n+5)/2^e, where the exact valuation e is one modulo three.
On a permitted branch e=1+3k,

    F(U)=(3U+5*(8^k-1)/7)/2^(1+3k).

Every positive ordinary U has positive odd physical numerator. A permitted
row preserves positivity and ordinary integrality.

## Complete input covers

The adjacent evidence retains fifteen finite covers. For a leaf
u=r+2^b*z at S(l,a), its initial physical affine expressions are

    14*2^b*z+14r-5,
    14*8^l*2^b*z+14*(8^l*r-a)-5.

The replay applies the stated exponents directly to these expressions.
After each division it checks an even linear coefficient and an odd
constant, proving that the valuation is exact on the entire cylinder.
Every rejected leaf has a forced forbidden exponent. A transition records
both words at the same positive clock and verifies its affine endpoint
and target pair identity. Pairwise disjointness and total dyadic mass
one prove coverage. The S(4,0) cover instead partitions precisely
u=9 modulo sixteen and has total mass 1/16.

There are 35 and 107 leaves for the first two states, 481 leaves for the
twelve internal states, and 21 leaves for the odd S(4,0) domain. No
unresolved cylinder occurs in these covers. The larger exploratory
boundary tests are separate inputs and are not used for completeness.

## The two denominator-13 signatures

At S(1,40), the sole recurrent branch has u=144 modulo 256 and

    u'=(243u+80)/256.

Every other permitted leaf reaches S(2,60) or S(4,3420), held coalescing
consumers. A positive ordinary input on the recurrent branch is at least
144, so u'<u. Infinite recurrence would give a strictly decreasing
sequence of positive integers. Thus two infinite permitted paths must
reach a consumer and eventually coalesce.

At S(2,855), the sole recurrent branch has u=132 modulo 256 and

    u'=(243u+180)/256.

Its other permitted leaves reach S(2,0), S(2,15), S(3,160), S(3,295),
S(4,1440), S(4,1575), or S(4,3420). The state S(2,15) coalesces after
one row by the exact numerator identity; the others have the held
coalescence property. The recurrent branch has u>=132 and again u'<u.
The same integer descent proves eventual coalescence.

The fixed points of these return maps are respectively 80/13 and
180/13. They give actual positive rational pairs in the literal
denominator-13 cycle after scaling to the physical offset five. Each
pair returns to itself after five rows. They are excluded from the
ordinary-input theorem, and explicitly checked as controls. In
particular, the unguarded inequality u'<u at every positive ordinary
input is unnecessary and false for the first map at u=6; that input is
not in its recurrent cylinder.

## Internal rank and external exits

Use the twelve states C and two states B listed in the statement.
Each nonrejecting leaf from C either enters a held coalescing consumer,
another state of C, or B. Direct coalescence and sibling lifting are
recognized by their exact identities, not by an apparent repeated
signature.

For an internal transition u'=s*u+c from S(l,a) to S(j,b), the replay
checks

    2^j*s-2^l < 0,
    (2^j*s-2^l)*u_min+2^j*c < 0.

Here u_min is the least integer in the input cylinder for which u and
8^l*u-a are both positive. The negative coefficient makes the second
inequality imply strict descent on every larger ordinary input in that
cylinder. Thus R(l,a,u)=2^l*u is a positive integer and strictly decreases
on every internal transition. No infinite path can remain inside C.
If both paths continue forever, they therefore reach a coalescing
consumer or B after finitely many transitions. Reaching B is not a
terminal exclusion: all later excursions and re-entries remain to be
controlled.

## The zero-offset source

Starting at S(4,0), each common exponent-one row reduces v2(u) by one.
For positive ordinary u this finite coast ends at an odd w. The exact
tail theorem excludes first low exponents 1+3k for k>=2 when both paths
are infinite. Hence k=1 and w=9 modulo sixteen.

The complete 21-leaf cover of that domain has just one nonrejecting
leaf: w=873 modulo 8192. The low word is (4,1,1,7), the high word is
(1,1,1,1), and their target is S(7,771840), with low coordinate

    v=(81w+3015)/8192.

The complete cover of that target has just one nonrejecting leaf,
v=9 modulo sixteen. One further row, with exponents 4 and 1, reaches
S(8,6400640) with low value (3v+5)/16. Write w=873+8192z; then
v=9+81z, so v=9 modulo sixteen forces z=0 modulo sixteen. This gives

    w=873 modulo 131072,
    u_new=(243w+50005)/131072.

This uses every input cylinder, the unbounded first-valuation tail and
the finite ordinary coast. It does not prove a return theorem at the
new boundary state. The corresponding level-6 and level-8 source covers
are still incomplete.
