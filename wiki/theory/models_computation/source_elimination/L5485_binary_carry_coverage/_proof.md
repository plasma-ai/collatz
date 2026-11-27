---
name: theory/models_computation/source_elimination/L5485_binary_carry_coverage/_proof
desc: "A loop at 1 yields a binary carry certificate for each terminating positive source; literal smaller companions give the converse."
tags: []
sources: []
created: 2026-10-26T23:20:00Z
updated: 2026-10-26T23:20:00Z
---

# theory/models_computation/source_elimination/L5485_binary_carry_coverage/_proof

***

Author-recorded proof of
[[theory/models_computation/source_elimination/L5485_binary_carry_coverage/_index|L5485]].
No external theorem or independent verification is used.

For a word v in O,E, compose O(x)=(3x+1)/2 and E(x)=x/2 as affine
maps and write T_v(x)=d_v x+s_v. If v has length h and a odd letters,
then d_v=3^a/2^h and s_v>=0. A word is literal at x if its letters
are the actual successive parities of x. All claimed mergers below are
literal at positive integers.

## Constructing a certificate from termination

Suppose n>=2 reaches 1 at time t with q odd steps and word w. Put
d=3^q/2^t. Since 1=d n+s_w and s_w>=0, d<=1/n<1.
For positive odd x, T(x)<=2x, while an even step divides x by two.
Multiplying these bounds along this actual path gives

    1 <= 4^q n/2^t,       (3/4)^q <= d n.

Choose the least j>=0 such that e=(3/4)^j<=d n. The displayed bound
gives j<=q. If j=0, then e=1>d. Otherwise minimality gives

    e > (3/4)d n >= (3/2)d > d.

The literal word u=(OE)^j starts and ends at 1. Its affine map has
multiplier e and intercept 1-e. Hence the merger of n and m=1 at 1
has

    delta=d/e <1,       beta=1-delta n <=0.

Its companion odd count is k=j<=q. Also
delta=2^(2j-t)3^(q-j)<1, so r=2j<t. The case j=0 uses the empty
companion word and is allowed, including pure even descent.

## Lifting and the converse

For any literal word of length h, changing its starting integer by a
multiple of 2^h preserves every parity in that word. Consequently a
literal merger with k<=q lifts, for every C>=0, to

    N=n+2^t C,       M=m+2^r 3^(q-k)C,
    T_w(N)=T_w(n)+3^q C=T_u(M).

The word pair still gives M=delta N+beta. The companion is positive
because m is positive and the added term is nonnegative; delta<1 and
beta<=0 give M<N. The same slope inequality and q-k>=0 give r<t.
No ternary subdivision of C is needed.

Conversely, suppose every n>=2 has a certificate of the stated kind.
It gives the actual smaller positive integer m=delta n+beta<n.
Strong induction implies that m reaches 1. The literal merger then
implies that n reaches 1. The base n=1 is immediate.

This proves the equivalence. It does not prove that an arbitrary positive
source has a certificate without first assuming or establishing its
termination.

## Integral boundary of a binary class

At a fixed meeting, choose 0<=c<2^t with literal word w and put

    n=c+2^t C,       T_w(n)=y+3^q C,       y=T_w(c).

A proposed inverse word of length r and k odd letters is legal for
every positive member of this class if and only if it is legal at y
in the nonnegative inverse tree and k<=q. Its endpoint is then

    m=y'+2^r 3^(q-k)C.

Necessity of k<=q follows by subtracting the endpoints for consecutive
values of C. For sufficiency, the added endpoint term is divisible by
2^r, so the companion's complete forward parity word is preserved.
If k<=q, legality at any member also propagates to C=0 by this same
divisibility. Its endpoint cannot be negative: T sends every negative
integer to a negative integer, whereas y>=0. For an actual positive
member the endpoint cannot be zero either, since T fixes zero and the
meeting is positive.

The nonnegative boundary is necessary. The class n=2C, C>=1, with
w=E and empty companion word has y=y'=0, m=C and delta=1/2. A
search restricted to positive inverse endpoints at y would discard it.

For a guarded subfamily C=C0+3^E Z, 0<=C0<3^E, the same argument
uses y0=y+3^q C0 and k<=q+E. Requiring delta<1 then forces

    r<t                         when E=0,
    2^r < 2^t 3^E              in general.

Thus the fixed-meeting search is finite. Nothing here bounds the forward
meeting that an unresolved fixed source may need.

## Controls

The odd inverse (2y-1)/3 requires y=2 mod3. The native 3x-1 and
5x+1 inverses require y=1 mod3 and y=3 mod5 respectively. Their
positive nonabsorbing cycles do not satisfy an all-source smaller-merger
coverage hypothesis: a least integer in such a full component has no
smaller integer in that component. The implication from actual coverage
to termination is compatible with those cycles. The specific loop OE
at 1 and the multiplier 3/4 used above belong to 3x+1. The evidence
keeps the complete control cycles and their positive original masses.
