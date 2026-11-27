---
name: theory/models_computation/fixed_source_rigidity/L11292_effective_odd_order_gaps/_proof
title: "L11292: proof"
desc: "A first discrepancy makes an anti-triangular Hankel block; a repeated finite-field state bounds how late that discrepancy can occur at one ordinary source."
tags: []
sources: []
created: 2026-10-29T08:54:35Z
updated: 2026-10-29T08:54:35Z
---

# L11292: proof

***

Write r=p/q. Positivity and the binary recurrence give, for every j,

    y_(j+1)>y_j>0,  y_j+1<=r^j*(y0+1),  y_j<2^(B+j),

where B=bitlen(y0), so y0+1<=2^B. The last inequality uses r<2.

If two length-l digit factors start at a<b, subtract their complete block
identities. Their carry sums agree, so

    q^l*(y_(b+l)-y_(a+l))=p^l*(y_b-y_a).

Since p and q are coprime, q^l divides the positive ordinary integer y_b-y_a.
Consequently

    q^l<=y_b-y_a<y_b<r^b*(y0+1).                 (1)

An eventually periodic digit word would give two fixed distinct starts whose
equal factors have arbitrarily large lengths. Equation (1) excludes this.
Every finite-order recurrence over F_2 has an eventually periodic binary
output, since its d-bit state has at most 2^d values. The actual digit word
therefore cannot follow such a recurrence forever. This deduction uses one
ordinary positive source; a q-adic source need not satisfy it.

## First discrepancy and the next odd order

Fix s and put z_j=e_(s+j+1). Suppose H_d=(z_(i+j))_(i,j<d) is invertible over
F_2. Solve uniquely for r_0,...,r_(d-1) such that

    z_(t+d)=sum_(i<d) r_i*z_(t+i),  0<=t<d.       (2)

Let k>=2d be the first index where this fitted recurrence fails. It is finite
by the preceding finite-state argument. Put D=k-d+1. Then D is precisely the
next positive order after d with odd Hankel determinant.

To prove this, in H_n replace row i>=d, in descending i order, by that row
minus sum_(j<d) r_j times row i-d+j. The operation is invertible and uses the
original earlier rows. The new row i has entry at column j equal to the
recurrence discrepancy at index i+j. Discrepancies before k vanish, and the
one at k is 1. For d<n<D the new row d is zero. For n=D the bottom-left
(D-d)-by-d block is zero and the bottom-right block is anti-triangular, with
all anti-diagonal entries equal to 1. The top-left block is H_d. Hence

    det(H_n)=0 for d<n<D,  det(H_D)=det(H_d)=1 in F_2. (3)

Entries after index k do not affect (3). The full infinite path provides all
the entries; a finite use must retain enough of that same path to form H_D.

## Bounding the first discrepancy

If k<d+2^d, then D<=2^d and the claimed bound follows. Otherwise consider
the d-bit states beginning at indices 0,1,...,2^d of the fitted prefix. Two
states agree, at some 0<=a<b<=2^d. Deterministic evolution under (2) gives

    z_(a+i)=z_(b+i),  0<=i<k-b.

These are actual digit factors beginning at s+1+a and s+1+b. Apply (1) with
l=k-b, and use q>=2 and y_(s+1+b)<2^(B+s+1+b). It follows that

    2^(k-b)<=q^(k-b)<2^(B+s+1+b),
    k<B+s+1+2b<=B+s+1+2^(d+1).

Thus D=k-d+1 is at most 2^(d+1)+B+s+2, as asserted. The slightly sharper
real-logarithmic version, with lambda=log(p/q)/log(q), is obtained from

    k<log_q(y0+1)+lambda*(s+1)+(1+lambda)*2^d

in the long-prefix case. No recurrence coefficients, source denominators or
endpoints are discarded in deriving this inequality.

## First order and cofinality

Let k be the first index for which z_k=1. It exists, since a permanently zero
tail would make a fixed positive integer divisible by every q power. The first
k zero digits starting at s+1 imply q^k divides y_(s+1). Therefore

    2^k<=q^k<=y_(s+1)<2^(B+s+1).

Thus k<=B+s. The first odd Hankel order is k+1: smaller matrices have a zero
first row, while H_(k+1) is anti-triangular with anti-diagonal entries 1.
This proves the first-order bound. Equation (3) constructs a strictly larger
odd order after every odd order, proving unboundedness and the next-order
bound together.

## Finite scope and controls

The same proof yields a finite alternative. With U=2^(d+1)+B+s+2, if the
actual path extends through endpoint index s+2U+1 and d is an available odd
order, then another odd order lies between d+1 and U. Otherwise the path may
have ended before that endpoint. A finite prefix is never extended by changing
its source.

All three native charts give a positive ordinary y0 and satisfy the stated
ratio hypotheses. The source constant B is computed from that y0 and hence
from its unchanged original chart. The theorem also holds for the genuine
infinite positive 3/2 ceiling orbits: it is an order-selection statement, not a
height saving or a termination criterion. The 3x-1 cycles use negative carry
offsets and fail the strictly increasing positive-carry hypothesis. Complete
5x+1 control cycles have multiplier 125/128 and fail p>q. Signed fixed points
y=0,-1 fail positivity and have eventually constant words.
