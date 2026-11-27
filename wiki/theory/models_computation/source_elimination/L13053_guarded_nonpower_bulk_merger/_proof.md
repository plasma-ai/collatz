---
name: theory/models_computation/source_elimination/L13053_guarded_nonpower_bulk_merger/_proof
title: "A guarded nonpower original with a long bulk merger — proof"
desc: "A full ternary parameter class has a cheaper nonpower original meeting at source clock 10; the class admits every finite binary-shadow delay."
tags: []
sources: []
created: "2026-10-30T04:28:42Z"
updated: 2026-10-30T04:31:44Z
---

# A guarded nonpower original with a long bulk merger — proof

***

Verification record: author-recorded, tier 0. The displayed argument and
executable obligations have no independent review or formal verification.

For t>0 set Delta=243*2^3940*t, N=527+Delta,
n=(512*2^N-1129)/729, and v=3^2479*(3^Delta-1)/2^3942.
The congruence N=41 modulo 486 makes n a positive odd integer.
The source word U=OOOOEOOOEE has affine data (2187,2363,1024),
so substitution gives U(n)=3*2^(N-1)-1. Its integer endpoint
forces every preceding binary division to be native. The next N-1
native O letters reach S_N at full source clock N+9.

The short-tail reduction does not apply to donor words with a bulk of order N.
To test this escape, keep the long O^(N-1) segment symbolic and search an
inverse word from the earlier source cut

    Y0=3*2^(N-1)-1=T^10(n).

An inverse word of length l and o O letters has the exact form

    q=(3*2^(N-1+l)-C)/3^o,

with C initially 1, replaced by 2C at inverse E and by 2C+3^o at inverse O
before increasing o. Inverse O is admitted only at a state 2 mod 3. The actual
2^N residue is retained at every division. The original price is decided by

    729*3^o*(n-q)
      =(1024*3^o-2187*2^l)*2^(N-1)+729C-1129*3^o.

This is a whole-price construction, not a numerical endpoint reset.

The inverse word is

    EEOOEEOOOOOEOEOEOOEOOOOO,

where inverse E(x)=2x and inverse O(x)=(2x-1)/3. Its forward word is

    OOOOOEOOEOEOEOOOOOEEOOEE,

with (l,o,C)=(24,16,89091489). For every positive integer

    t=16469 mod 19683,

it gives the native originally smaller donor

    q=(2^(N+23)-29697163)/3^15,
    n-q=(1689088*2^N+7475056)/3^15>0,
    T^24(q)=T^10(n)=3*2^(N-1)-1.

Positivity is immediate for N>=527. The whole forward word has affine data
(3^16,72314273,2^24). Endpoint integrality from a positive integer forces every
letter to be native: a first incorrect parity introduces a binary denominator
that subsequent odd multipliers cannot cancel.

Here is the exact guard, including its necessity for this word. C has 3-adic
valuation one, so q is integral precisely when

    2^(N+23)=29697163 mod 3^15.

The elementary valuation v3(2^(2m)-1)=1+v3(m), together with the parity
of an exponent giving 1 mod 3, proves that the period of 2 mod 3^15 is
2*3^14. Since N=527+243*2^3940*t, the induced
period in t is exactly 3^9=19683. One complete residue is t=16469; its finite
exponent representative is N=4952381 mod 9565938. The two displayed congruences
prove that this is exactly one t class, not a list of tested values. Its
members have n=0 mod 9, so the elementary O and OOE original clauses do not
explain this payer.

The donor is outside the pure-power-cofactor language:

    q+1=32*c, c=(2^(N+18)-479633)/3^15, c=5 mod 8.

Thus its maximal odd burst has length 5 and c cannot be a power of 3. Its
path to S_N has donor clock N+23 and source clock N+9; after its own initial
burst the donor tail is N+18. This is why it escapes the short-tail reduction,
even though it pays the original source very early.

To supply the binary assertion, put A=3^(243*2^3940). For distinct
nonnegative integers t,s, the elementary binary valuation formula gives
v2(A^(t-s)-1)=3942+v2(t-s), after interchanging t and s if needed.
Thus v2(v(t)-v(s))=v2(t-s). The map v is a permutation modulo every
power of 2: it is well defined and injective on that finite residue set.
The unique class v(t)=-3+2^h modulo 2^(h+1) has exact delay h.
Intersect it with t=16469 modulo 3^9 by CRT. Consequently
for every h>=0 there are positive t in this same ternary payer class with
v2(v(t)+3)=h. Thus an arbitrarily delayed first shadow exit is compatible with
an already completed nonpower payment at original clock 10. The existence
proof changes t with h; it neither pays a different preassigned t nor proves
that one positive input shadows forever. Exact representatives through h=3500
were constructed and their full binary and ternary guards recomputed.

The certificate was checked independently of the search by materializing only
the finite representative N=4952381, replaying both whole native words on
ordinary integers, and checking all price, burst and cofactor assertions.
The evidence program recomputes the binary roots and consumes no search output
or cached-success file. For the giant family members, modular powers avoid expanding 2^N(t)
or 3^Delta(t).


The integrality, positive q and strict n-q comparison refer to one fixed
ordinary source whenever the certificate is used. CRT constructs different
sources for different delays and is not a pointwise supplier. Since n=3
modulo 4, the first image for either 3x-1 or 5x+1 is even: the second O
in U is not native for either control. Their four positive cycles are
replayed by the evidence and remain disjoint from 1.
