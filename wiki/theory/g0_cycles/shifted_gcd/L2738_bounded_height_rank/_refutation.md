---
name: theory/g0_cycles/shifted_gcd/L2738_bounded_height_rank/_refutation
title: "Arbitrarily long growing returns at a common forcing ratio"
desc: "Author-recorded argument for L2738, with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-27T10:24:13Z
updated: 2026-10-27T10:24:13Z
---

# Arbitrarily long growing returns at a common forcing ratio

***

Use r=5/7 and the block (4,1,1,1,1,1). Its input congruence is u=169 mod 512,
and its return is F(u)=(729u+1215)/512. For any N>=1 choose a positive even
c_N not divisible by five, sufficiently large, with

    c_N 512^N = 1215 modulo 217.

This is possible because 512 is invertible modulo 217; adding 217 adjusts
parity and adding multiples of 434 avoids the single forbidden residue modulo
five. Define, for j=0,...,N,

    u_j=(c_N 729^j 512^(N-j)-1215)/217.

The congruence 729=512 mod 217 proves integrality. Taking c_N large enough
makes u_0>0. For j<N, evenness of c_N makes the right side divisible by
1024, so the displayed numerator gives the stronger u_j=169 mod 1024.
Thus the exponent-four step gives v=(3u_j+5)/16, divisible by 32 with exact
valuation five, and the next five exponent-one steps reach u_(j+1).
All block starts and ends are odd. Direct subtraction gives
u_(j+1)>(729/512)u_j>u_j.

In original unit coordinates set x=(14u-5)/5 at every phase. The first step
has 16v=3u+5, and each following one has 2v=3u, giving exactly
3n+5=2^e n_next for n=14u-5. All n are positive odd, larger than five,
and prime to five. Indeed 217u_j=-1215+c_N729^j512^(N-j) is nonzero modulo
five, and no row changes coprimality. These are ordinary shared numerator
paths with exact valuations. For N=1 one can take c_N=74 and obtain
169,32,48,72,108,162,243. No return from the last endpoint to the first is claimed.

If |B|<=A, the net change of V across these N returns is greater than

    c N log(729/512)-2A.

It is positive for large N, contradicting decrease at every return. Thus the
rank proposition is false. An unbounded arithmetic rank or a certificate
using full cyclic closure is not refuted. Exact tests retain N=1,2,3,5,10,30,100
and check every ordinary numerator row; the construction proves the assertion
for arbitrary N. This is an author-recorded refutation.
