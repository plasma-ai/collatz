---
name: theory/models_computation/moving_height_blocks/L9758_first_run_source_fold/_proof
desc: |
  Argument for L9758, with exact native guards and its stated limitations.
tags: []
sources: []
created: 2026-10-28T12:55:00Z
updated: 2026-10-28T12:55:00Z
---

# theory/models_computation/moving_height_blocks/L9758_first_run_source_fold/_proof

***

## Native first run and the block clock

For 0<=i<r, the source of edge i+1 is
3^i 2^(r-i)u-1. The first r-1 valuations are 1, and the last is b+1.
The endpoint is y as stated. Before the last edge the accumulated
valuation is r-1<bitlength(x). No earlier iterate is 1: the first
r-1 edges increase their positive odd source. Thus the actual first
block contains this entire run. It may continue after it.

If r=1, the first valuation is at least 2, so
p=y=(3x+1)/2^(b+1)<x. There is an empty incoming path to y.

## Shorter positive companions when b>=2

For r>=3 set p=3*2^(r-2)u-1=(3x-1)/4. It is positive odd and below x.
Its exact word to y is

\[
(\underbrace{1,\ldots,1}_{r-3},2,b-1).
\]

Indeed, b>=2 gives 3^r u=1 mod 4, hence
v2(3^(r-1)u-1)=1. After the r-3 initial ones, the valuation 2 leads
to (3^(r-1)u-1)/2; the last valuation b-1 leads to y.

For r=2, b>=2 implies u=1 mod 4. Then p=(3u-1)/2=(3x-1)/8 is
positive odd and below x, and 3p+1=(9u-1)/2 has valuation b-1.
It reaches y in one edge. A possible p=1 causes no issue for the
3x+1 map, where S(1)=1.

In all strict cases the incoming path is one edge shorter than the
original first run. Append exactly the actual tail from y to B(x).
The result is a native path from p<x to B(x) of length T-1. Neither
the original threshold nor its boundary is reset.

## The exact plateau when b=1

Here r>=2 and y=(3^r u-1)/2 is 1 mod 3. Its first positive odd
inverse edge must have even valuation at least 2. That predecessor is
at least v=(4y-1)/3. Every later inverse step is at least the increasing
real map I(n)=(2n-1)/3. Hence any nonempty inverse path of length
l<=r has source at least

\[
I^{l-1}(v)\ge I^{r-1}(v)
 =\frac{2^{r+1}y+2^r-3^r}{3^r}=x.
\]

The inequality uses I(n)<n for n>0 and the displayed final value x>1.
The empty path also has source y>=x, since r>=2 gives
3^r>2^(r+1). The original length-r word attains x. Thus m_r(y)=x.

The unresolved first-run region is equivalently
r>=2 and u=3^(r+1) mod 4. This statement is local to the run head.
Subsequent odd edges may admit a smaller companion even before B(x).

## An unbounded depth class and controls

For x=2^h-1 and even h>=4, b=v2(3^h-1)=2+v2(h). To verify the
valuation formula, write h=2^s v with v odd and s>=1: the odd quotient
does not change the 2-adic valuation, 3^2-1 has valuation 3, and each
subsequent squaring contributes v2(3^(2^s)+1)=1. Thus the strict fold
applies at the actual first boundary. At h=3000 it has 2999 incoming
edges against 3000 original edges. For odd h>=3, b=1 and the first
block ends at this run head, so m_h(B(2^h-1))=2^h-1.

For the native 3x-1 map, the signed calculation with x-1=2^r u and
y=(3^r u+1)/2^b gives companions (3x+1)/4 or (3x+1)/8, and the
same plateau argument uses I(n)=(2n+1)/3. Its cycle minima 5 and 17
both have b=1 and survive. Thus the generic fold is not a sign separator.

The 5x+1 controls are queried using their own native map and first
blocks. Sources 5 and 17 have no smaller incoming source within that
block's odd count; 13 has incoming source 5 and 27 has incoming source
17. Here 5 is outside the cycle containing 13 and feeds it. Removing
13 by a merger leaves the nonconvergent original 5, so this calculation
does not exclude that cycle or its basin.

The evidence replays every odd x with 3<=x<8192 for each sign, with
3071 strict cases and 1024 plateau cases per sign; it also tests 270
large signed parameter cases. The seven retained originals all have
unpaid first boundaries. This rule certifies a strict first-boundary
merger for 2^3000-1 and 4934522710657. It is silent on the other five,
which is not a claim that their full boundary envelopes equal x.
