---
name: theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_proof
desc: |
  Proof of the exact block transfers, sharp carry bounds, integer cap, original-source reserve, and native carry parser.
tags: []
sources: []
created: 2026-10-28T04:10:00Z
updated: 2026-10-28T04:10:00Z
---

# theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_proof

***

**Verification record.** This is a complete author-recorded argument for
L9733, with no external theorem premise. Executable evidence tests the stated
finite calibrations and the parser implementation, not the universal proof.

## Exact affine transfer

For a word a_1,...,a_t put s_0=0 and s_i=sum_{k<=i} a_k. Its carry is

\[
c=\sum_{i=0}^{t-1}3^{t-1-i}2^{s_i}.
\]

Every preterminal sum satisfies i<=s_i<=h-(t-1-i). This proves t<=h+1,
including a block that absorbs early at 1. The minimum is 3^t-2^t. For
t>=2, retain s_0=0 and substitute the upper bounds for i>=1 to obtain

\[
c\le M(h,t)=3^{t-1}+2^{h-t+2}(3^{t-1}-2^{t-1}).
\]

These extrema are sharp among formal clock words; a fixed source need not
realize an extremizing word. A one-edge block has c=1.

At a cumulative boundary write n/x=P+Q, where P=3^T/2^A and
Q=C/(2^A x). The next block gives, with lambda=3^t/2^a,

\[
P'=\lambda P,\qquad Q'=\lambda Q+\frac{c}{2^a x},\qquad
C'=3^t C+2^A c.
\]

Thus U_0=1 and U'=lambda U+M(h,t)/(2^a x) are rational upper envelopes
for the normalized endpoint. The original x is never replaced by n.
Equivalently, multiplying the identities S(n)/n=(3/2^a)(1+1/(3n))
shows that the total relative carry multiplier is the product of those
positive one-edge factors.

## Sharp allowance and the endpoint cap

Write q=2^h, r=t-1. For t>=2 and y>=q+1 the carry bound gives

\[
\frac{c}{3^t y}\le
\frac{1+2q(2^{-r}-3^{-r})}{3(q+1)}
\le\frac{q+3}{9(q+1)}\le\frac5{27}.
\]

Here 2(2^{-r}-3^{-r}) decreases from 1/3 for r>=1. For t=1 the ratio
is at most 1/9. Equality 5/27 occurs for 3 with word (1,4) and carry 5.

If the block has not absorbed, a>h and m=2^a-y is a positive odd integer.
Pair the shortcut 3x+1 orbit of y with the shortcut 3x-1 orbit of m.
Their sum before shortcut time a is 2^(a-k) times an odd power of 3, so
their parities match at each earlier time. The signed terms cancel. At time
a their sum is 3^t; the first endpoint is odd, the second is positive and
even. The second is therefore at least 2, proving B(y)<=3^t-2.
Absorption gives the same cap directly. This integer lower bound 2 is the
essential integrality input; positivity of a rational companion would not
suffice. It is valid also for the native maps (dn+c), d=3 or 5, c=+/-1,
by pairing opposite signs, with cap d^t-2.

The envelope can therefore be strengthened to

\[
U'=\min\left(\frac{3^t U}{2^a}+\frac{M(h,t)}{2^a x},
                    \frac{3^t-2}{x}\right).
\]

## Reserve against the unchanged source

If B(y)>=x, the cap forces t>=L(x). For any block starting y>=x with
t>=L, the carry formula implies

\[
\frac{c}{3^t y}\le\frac1{3y}+\frac4{3\,2^t}
\le\frac1{3x}+\frac4{3\,2^L}.
\]

Combine this with 5/27 and multiply block factors. If all boundaries
through j are unpaid, this proves n_j/x<=beta(x)^j 3^T/2^A. If all
earlier boundaries are unpaid and t_j<L, the cap gives n_j<x directly.
Otherwise t_j>=L and the same estimate applies even if the current endpoint
descends. Thus beta(x)^j 3^T<2^A certifies descent. Neither test assumes
that internal odd iterates stay above x.

For the positive native control map dn+1, the same sum yields
|c|/(d^t y)<=(d+2)/(3d^2). Indeed the relevant factor
2(2^(-r)-d^(-r))/(d-2) decreases from 1/d, giving
(q+d)/(d^2(q+1))<=(d+2)/(3d^2). Its source reserve is

\[
\beta_d(x)=\min\left(1+\frac{d+2}{3d^2},
1+\frac1{dx}+\frac4{d(d-2)2^{L_d(x)}}\right),
\quad L_d(x)=\min\{l:d^l\ge x+2\}.
\]

For dn-1 use beta_d=1, since the signed carry is negative. The cap and
reserve alone consequently provide no control separator.

## Exact carry support

Given t and c, repeatedly replace D by (D-3^(r-1))/2^a, where
a=v2(D-3^(r-1)), starting at D=c,r=t and decrementing r. Require the
subtracted value positive and even at each step; after t-1 steps require
D=1. The recursive identity c=3^(t-1)+2^a_1 c_tail, with odd c_tail,
proves that this parser succeeds exactly on the preterminal carry words and
determines them uniquely.

For odd y>1 and proposed odd z>1, a tuple (t,a,c,z) is an actual block
exactly when the parser succeeds, its valuation sum s satisfies s<=h<a
and a>s, and

\[
3^t y+c=2^a z.
\]

The odd-endpoint condition is the congruence 3^t y+c == 2^a modulo
2^(a+1). Sufficiency follows backward: modulo 3 the last carry term forces
(2^a_last z-1)/3 to be an integer; recursively all intermediate values are
positive odd integers with exactly the decoded valuations. Earlier 1 would
remain at 1, contradicting z>1. The prefix clock makes the final edge the
first crossing. Absorbing endpoints are paid separately.

These transfers leave full carry support as a separate condition. In a
separate application of the bounds,
[[theory/models_computation/moving_height_blocks/L9735_prefix_interval_counterplay/_index|L9735 analyzes the relaxation that omits complete support]].
That result is not a premise of the present proof.
