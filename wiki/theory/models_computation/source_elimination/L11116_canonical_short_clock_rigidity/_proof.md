---
name: theory/models_computation/source_elimination/L11116_canonical_short_clock_rigidity/_proof
desc: "Integer height and 3-adic separation prove the short-clock restriction for every canonical donor, including partial initial odd runs."
tags: []
sources: []
created: 2026-10-28T23:10:00Z
updated: 2026-10-28T23:28:55Z
---

# theory/models_computation/source_elimination/L11116_canonical_short_clock_rigidity/_proof

Use the shortcut map T. An affine word of length t and odd count o
has value (3^o*x+b)/2^t, with 0<=b<=3^t-2^t. This follows by
induction from b->b for E and b->3b+2^t for O. In particular the
signed constants for a word from 3^A-10 or from 3^B*w-1 satisfy

    |C_s|<=10*3^s,  |C_d|<=3^t.

Let A be even, h>=1, A>=33h, N=3(A-2)/2, and Q<R<2^N be
canonical ranks. Write Q=2^B*w with B>=1 and gcd(w,6)=1.
The head Q-1 has exactly B initial odd letters, ending at
z=3^B*w-1. We retain their partial runs separately.

## Meetings after the initial odd run

Every source value at clock s<=h exceeds 3^(A-1)/2^h: use
T(x)>=x/2 and 3^A-10>3^(A-1). For a positive integer x,
T(x)+1<=(3/2)(x+1). Thus every value within h further donor
steps is less than (3/2)^h*3^B*w, and therefore less than
(3/2)^(h+B)*2^N by the original price Q<2^N.

If B<=2h+2, a meeting would imply

    3^(A-3h-3)<2^(N-2h-2).

But 3^12>2^19, and the difference of exponents after this lower
bound on log2(3) is

    (19/12)(A-3h-3)-(N-2h-2)=(A-33h+3)/12>0.

Here A-3h-3>0. Hence the opposite strict inequality holds,
and B>=2h+3.

At a meeting T^s(y)=T^t(z), with s,t<=h, the full equation is

    2^t*3^(A+o_s)-2^s*3^(B+o_d)*w
       =2^s*C_d-2^t*C_s.

The right side has absolute value at most 11*6^h. The left side
is divisible by 3^min(A+o_s,B+o_d), which is at least 3^(2h+3).
Since 3^(2h+3)>11*6^h for h>=1, both sides must vanish.

The positive leading terms have 2-adic valuations t and s,
so s=t. Cancelling the powers of 2 gives
3^(A+o_s)=3^(B+o_d)*w. Since w is positive and 3-free, this
forces w=1 and A+o_s=B+o_d. Equality of constants follows.

## Meetings during the initial odd run

At its clock l in [0,B], the donor equals

    3^l*2^(B-l)*w-1 < (3/2)^l*2^N.

If l<=2h+2, a source meeting by clock h would imply
3^(A-2h-3)<2^(N-h-2). The same rational bound on log2(3)
reverses this inequality, with exponent difference
(A-26h+3)/12>0. Thus l>=2h+3.

Multiplying the meeting equation by 2^s shows that C_s+2^s
is divisible by 3^min(A+o_s,l). Its absolute value is at most
11*3^h, less than 3^(2h+3), so C_s=-2^s. The remaining
positive leading equality is

    3^(A+o_s)=2^(B-l+s)*3^l*w.

The exponent B-l+s is nonnegative and must be zero. Thus
l=B and s=0. But the source constant at clock zero is -10,
not -1, contradicting C_s=-2^s. This includes the endpoint
of the initial run and proves the first assertion.

The proof uses ordinary positive values for the height comparison,
the original bound Q<R, the full canonical odd cofactor and native
3x+1 affine constants. It does not replace an actual source by a
2-adic word family, and says nothing about donor clocks beyond
B+h. Long originally affordable donor paths remain possible.

This is a restriction on a specified high source and donor-clock
window, not an exclusion of positive cycles. The 3x-1 and 5x+1
control cycles do not meet these source and height hypotheses.
No convergence conclusion for either control is drawn from a
similar divisibility argument. The separate guarded 3x+1 payment
uses its literal OO entrance, which fails on both controls.
