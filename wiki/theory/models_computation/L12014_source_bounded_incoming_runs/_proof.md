---
name: theory/models_computation/L12014_source_bounded_incoming_runs/_proof
title: "A complete decoder with bounded incoming odd runs \u2014 argument"
desc: "Original source size gives finite exact inverse search bounds for every specified number of odd runs; fixed-endpoint coverage can fail at every run count."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# A complete decoder with bounded incoming odd runs — argument

***

Let T be the shortcut 3x+1 map halted at 1. A unit is a positive integer not divisible by 3; all inverse formulas retain that guard and positivity.

**Standing: author-recorded, tier 0.** An odd run is a maximal
nonempty consecutive string of 1 letters. For fixed original N>2 set

    P_0=N-1,   P_r=3^bitlen(P_{r-1})-1.

Every intermediate value in a halted path from 1<a<N with at most r odd
runs is at most P_r. To prove this, if x<=P_{r-1}, H=bitlen(P_{r-1}), and
j<=v2(x+1), then

    T^j(x)+1 = 3^j (x+1)/2^j <= 3^H.

Here x+1<=2^H and j<=H. Even steps only reduce a value. Induct over the
odd runs. This gives a source-derived bound, independent of a chosen
incoming word length.

For a unit endpoint y>=N, every nonempty incoming word with at most r
odd runs has a final segment 1^p 0^s, p>=1, s>=0. Its preceding value is

    v = 2^p ((2^s y+1)/3^p)-1,                             (9.1)
    1<=p<=v3(2^s y+1),  2^s y<=P_r,  1<v<=P_{r-1}.

Require v to be a unit, then recurse at v with allowance r-1. If v<N it
is already a smaller head. If r=0 and y>=N there is no head: a pure even
word has source at least y. A leading even run can always be removed,
lowering a unit head. Every returned word is replayed with the actual
parities and the halt guard. Thus the finite decoder is complete for the
specified run allowance. Splitting adjacent 1 runs in the recursion can
overcount a word but cannot introduce a false path or exceed the allowance.

The specialized two-run decoder enumerates 1^p 0^q 1^r 0^s, q>=1, and
one-run words. It uses A(2^q v) to take the smallest halted unit first-run
head. Its slightly looser ceilings follow from the same source bound.
An independent forward enumeration checked 370 endpoint/threshold pairs,
including minimum heads, for that decoder. Another 408 independent pairs
checked existence for the recursive allowances 1,3,4. These are tests of
the implementation; completeness is the argument above.

This is not a termination algorithm for unbounded allowance, a proof that
one finite allowance suffices, or a bound on the first forward meeting.
Incoming decoding and finite-source testing do not by themselves pay K.

## Fixed endpoints with no smaller unit owner

The following are exact counterexamples to fixed-endpoint coverage.
The native power family has N=2*3^D+1, D=1 mod 4, and after four steps

    y=(3^(D+3)+23)/8=(27N+19)/16.

At (N,y)=(7,13), no smaller unit has y on its halted orbit: the smaller
units are 1,2,4,5, whose complete paths omit 13. Complete literal replay
also shows this at (487,823). Thus increasing the incoming run allowance
at this fixed endpoint cannot suffice in general. This is stronger than
a failed finite depth search, and does not exclude a later merger.

The complete two-run test also fails at this first endpoint for the
specified D=1,5,9,13,17,21,33,41,45,65,129,257, and at the first residual
endpoints of the retained joint J=15,31,63 sources. The three-run test
still fails at the fixed power endpoints D=1,5,13,17,45. For these larger
sources this is only a statement about the tested complete word classes;
the unrestricted nonexistence assertion is made only at N=7 and N=487.
