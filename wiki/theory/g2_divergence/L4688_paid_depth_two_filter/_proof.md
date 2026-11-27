---
name: theory/g2_divergence/L4688_paid_depth_two_filter/_proof
title: Proof of the paid depth-two filter
desc: Original payment, complete chart guards, every short-gap transition and whole-future output control.
tags: []
sources: []
created: 2026-10-28T04:50:46Z
updated: 2026-10-28T04:50:46Z
---

# Proof of the paid depth-two filter

***

## Statement

Let n be a positive odd integer whose whole shortcut orbit has every maximal
odd run of length two and every maximal even run of length one or two. If its
orbit diverges, it has a fixed positive original m with J_9(m)<J_9(n) whose
orbit diverges and is H2. Consequently such an n cannot be the J_9 minimum
of DIV intersect H2.

If n begins 1100, choose m=(n-1)/2. Otherwise choose

    H(n)=(15n-5)/16.

In the H case all output odd runs have length at most four, so D(m)<=12.
The first case has a literal common future and needs no continuation lemma.

## Fixed original price

The initial depth of n is two. If the first even run has length two, write
n=16u+3. Then m=8u+1>0, J(m)=J(n)/2, and

    T^4(n)=9u+2=T^3(m),
    input 1100, output 101.

If the first even run has length one, the next odd run also has length two.
Thus n has initial bits 110110, so n=59 modulo64. The integer H(n)>0 is
less than n, and

    H(n)+1=4(15v+14)   when n=64v+59.

It has depth at least two. Hence J(H(n))<J(n). This is payment at the
original, with exponent nine; no new source is chosen at a later boundary.

## The two charts and their complete binary guards

Put I=110 and W_r=I^r0. Write the actual source relation as
y+1=a(x+1)+b. The two charts are

    A: a=15/16, b=-1/4, y=(15x-5)/16, x=11 mod16;
    G: a=45/16, b=-9/4, y=(45x-7)/16, x=3 mod16.

The A guard follows from at least two I copies before the next extra even
step. The G guard is the cylinder 1100. Both charts are dyadic; there is no
unmentioned odd-denominator congruence here. At intermediate cuts the original
two-coordinate recurrence is retained as usual. In particular G has auxiliary
q=b-4a-1=-29/2: its parity is NOT evaluated by the odd-denominator rational
reset routine. The word identities below handle this chart directly.

The complete table is

| Initial | Input and following input block | Output | Final |
| --- | --- | --- | --- |
| A | I, with at least two I copies still ahead | 110 | A |
| A | W_r, r>=2, next W_s with s>=2 | I^(r-2) 1111000 | A |
| A | W_r, r>=2, next W_1 | I^(r-2) 1111001 | G |
| G | W_1, next W_1 | 1001 | G |
| G | W_1, next W_s with s>=2 | 1000 | A |

Every row is an identity under

    a'=a*3^(Oout-Oin),
    b'=(3^Oout b+Eout-a' Ein)/2^length.

Here E is the shifted deposit. The two rows with unbounded r follow from the
I loop and the two finite W_2 rows. Thus they are all-r identities, not a
finite extrapolation. The last two finite rows use E(1100)=12,
E(1001)=18 and E(1000)=14. Their respective odd-count defects are zero and
minus one. The A-to-G row has defect plus one.

Endpoint integrality is supplied by the next chart's displayed binary guard.
For an affine shortcut word, endpoint integrality forces its literal parity
letters successively by reduction modulo two. Starting from the one positive
integer H(n) makes all resulting steps actual positive shortcut steps.

There must be infinitely many extra even steps. Otherwise a positive integer
would eventually have I forever, forcing its value to be -5 modulo2^(3k)
for every k, and hence to equal -5. Thus W boundaries are cofinal. A tail
consisting entirely of W_1 would converge at these boundaries under
x -> (9x+5)/16 to 5/7, which is incompatible with positive integers. This last
observation is not needed to prohibit a G self-loop; that loop already has
bounded output runs. It explains why a positive input cannot be an exceptional
eventually constant W_1 tape.

Every output tile has at most four consecutive odd letters. Across tile
boundaries the G loop can concatenate two odd letters, and the other boundaries
end with zeros. Hence the bound four holds for the whole output future.
At all W boundaries the slope belongs to {15/16,45/16} and the intercept to
{-1/4,-9/4}. If the input diverges, the output is unbounded along these cuts.
A positive integer orbit with an unbounded subsequence diverges, since otherwise
it would repeat a state and become bounded periodic. This proves output DIV.
The all-future run bound proves output H2, with D<=12.


## Scope and controls

The source is paid at its depth-two original. This does not pay H(T^70 n)
at a different, depth-four original and does not assume that H2 forces this
language. The unchanged table fails the native signed and quinary recurrences.
In the signed map the I cycle has positive fixed point 5; the positive ternary
argument excludes only its own negative fixed point -5. All proof and evidence
here are author-recorded.
