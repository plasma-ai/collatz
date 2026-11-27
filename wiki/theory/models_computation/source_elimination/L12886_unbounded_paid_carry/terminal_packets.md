---
name: theory/models_computation/source_elimination/L12886_unbounded_paid_carry/terminal_packets
title: "Terminal-head packet failures and their full-bank repair"
desc: "An odd-source family defeats three specified forward packets, including an adaptive unbounded odd run, while a smaller original predecessor pays every member."
tags: []
sources: []
created: 2026-10-29T19:45:00Z
updated: 2026-10-29T20:03:05Z
---

# Terminal-head packet failures and their full-bank repair

***

These auxiliary author calculations test a continuation policy
restricted to its distinguished paid head. They do not obstruct the
complete bank of smaller originals: every source displayed below has the
smaller predecessor 6z+1. The distinction is essential when using
[[theory/models_computation/source_elimination/L12886_unbounded_paid_carry/_index|the unbounded-carry result]].

## Native family and successive repairs
For r>=0, put

    J=6r+1, L=J+3=6r+4,
    z=(2^L-7)/9, X0=9z+2=2^L-5.

These are ordinary positive integers. The paid word `OEO E^J` reaches
1. The source word `(OOE)^(2r+1) O`, also of length L, reaches

    A=3^(4r+3)-7.

It has no source decrease before this cut: each O increases a positive
input and `OOE(x)=(9x+5)/8>x`. After j complete OOE blocks its value is
`9^j*2^(L-3j)-5`. Before each of the stated blocks the remaining binary
exponent is at least 4, so the value is 3 modulo 8 and OOE is native.
After the last block it is `2*3^(4r+2)-5`, an odd integer; the final O
therefore gives the displayed A. This family lies exactly in the first construction's h=2
complement: `w=(2^(6r+2)-1)/3`, and for r>=1, `z=17 modulo 32`.

The complementary repairs can be calculated symbolically rather than by
extending a search horizon:

1. `v2(A)=2`, so the forced EE gives

       B=(3^(4r+3)-7)/4.

   B<X0 for r=0,1,2,3, but B>X0 for every r>=4. Indeed
   `4(B-X0)=27*81^r-64*64^r+13`; the threshold is checked exactly at
   r=3,4 and the leading ratio grows by 81/64.

2. `v2(B+1)=1`, so its next exact odd step gives

       O(B)=(3^(4r+4)-17)/8.

   If r is odd, this is exactly twice an odd integer. Its next E gives

       C=(3^(4r+4)-17)/16.

   For every odd r>=5, C remains above X0. The comparison is
   `16(C-X0)=81*81^r-256*64^r+63`, positive at r=5 and thereafter.

3. Now the next odd-run length is genuinely adaptive and unbounded:

       k=v2(C+1)=v2(r+1).

   Its O^k block reaches

       D=[3^(4r+4+k)-3^k-2^(k+4)]/2^(k+4).

   This uses the actual parameter; the next k is not chosen to force a
   desired word. The required following E count is v2(D).

This third repair sometimes succeeds: r=5 gives a following EE and endpoint
6619442261, below original source17179869179. But it has an exact infinite
complement, not just the unsuccessful r=7 and r=15 fixtures.

Take `r=2^k-1`, k>=3, and define

    A_k=(3^(2^(k+2))-1)/2^(k+4).

Then D=3^k*A_k-1. The identities

    A_0=5,
    A_(k+1)=A_k+2^(k+3)*A_k^2

prove `A_k=5 modulo 8` for every k>=0. Consequently the complete next
halving count is exactly

    s_k=1 if k is odd, 2 if k is even.

The full third adaptive packet ends at

    X_k=(3^k*A_k-1)/2^s_k

and X_k still exceeds the initial source

    X0=2^(6*2^k-2)-5

for every k>=3. Here is a uniform elementary bound. Put a=2^k and use
`3^(4a)-1>3^(4a)/2`. Then

    X_k > 3^(k+4a)/2^(k+5+s_k)-1.

The first term on the right exceeds `2^(6a-2)` when

    (3/2)^k*(81/64)^(2^k) > 2^(s_k+3).

For k=3, s_k=1 and the lower bound
`(27/8)*(5/4)^8>16` proves it. For k>=4 the left side increases and
already exceeds 32 at k=4, while the right side is at most 32. Thus
`X_k>2^(6a-2)-1>X0`. The exact evidence replays k=3,4,5; the preceding argument establishes the infinite family.

This is not an infinite bad orbit or a failure of full-original-bank
acquisition. It proves only that the specified three-stage forward repair,
including an unbounded native odd run chosen from the actual input and
restricted to the supplied paid head z, does not obtain source descent.
The full bank closes the entire family immediately: with X0=2^L-5,

    q=(2*X0-1)/3=(2^(L+1)-11)/3=6z+1,

q is positive, odd, q<X0, and O(q)=X0. Thus its paid native O meets
the source at clock 0. The family is useful only as a test of paid-clock,
carry, and valuation policies restricted to the supplied z, not as an
unpaid family after full-bank intake.
