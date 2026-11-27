---
name: theory/g0_cycles/L2447_equal_total_mixture_exclusion/_proof
desc: "Full conductor divisibility forces a proper positive subsum to be a multiple of its entire geometric sum."
tags: []
sources: []
created: 2026-10-27T16:20:01Z
updated: 2026-10-27T16:20:01Z
---

# theory/g0_cycles/L2447_equal_total_mixture_exclusion/_proof

***

Use the notation of the statement. Let d_i be zero or one according
as block i is U or V, in chronological order, and put

    W=sum_(i=0)^(t-1) d_i b^i c^(t-1-i).

Direct composition of the complete source rows gives

    N(source)=n S_t+e W,
    D(source)=b^t-c^t=(b-c)S_t.                              (1)

Every weight is positive. A mixed source has both a selected and an
unselected weight, hence

    0<W<S_t.                                                (2)

An ordinary fixed point requires D(source) to divide N(source).
In particular S_t divides eW. Under gcd(e,S_t)=1 this forces
S_t to divide W, contradicting (2). The contradiction concerns
one actual closed source and its full numerator. Separate legal
paths, positivity of a rational fixed point, and independent local
residues do not give its divisibility premise.

Since S_t is odd and is b^(t-1) modulo three, it is coprime to six.
Thus every nonzero e of the form plus or minus 2^p 3^q, p,q>=0,
satisfies the hypothesis for every t.

## A single adjacent change in a power

In a two-letter word the numerators of (a_0,a_1) and (a_1,a_0)
are 3+2^(a_0) and 3+2^(a_1). If the exponents differ by one,
their difference is a signed power of two. Embedding the exchange
in a longer word multiplies that difference by a power of two
from its prefix and a power of three from its suffix. Thus the
two complete block words U,V have a nonzero numerator difference
of the required form.

After changing one pair in U^t, one block is V and t-1 are U,
so the mixture is proper. If the change crosses a cyclic copy
boundary, rotate the original U^t before assigning its block
boundaries, making the changed pair internal to one copy. Such a
pair cannot occur when k=1. This rotation preserves ordinary
cycle closure and proves the cyclic-boundary clause.

For example, for any r,s>=1 and i+j+1=r, set

    U=P^r Q^s,       V=P^i J P^j Q^s,
    P=(1,2), J=(2,1), Q=(1,2,2).

Then e=2^(3i+1)3^(2j+3s). Every mixed cyclic word over these
two complete run blocks is excluded, with arbitrary copy count
and arbitrary placement of the V blocks. In particular one
defect in a repeated fixed-run background is excluded at every
number of runs. This does not cover a background with unequal
run lengths from one run to the next.

## Limits and controls

The same argument works for negative integer fixed points; it
does not distinguish signs. Replacing the forcing +1 by -1
negates n and e and leaves (2) intact. The known positive 3x-1
cycles through five and seventeen have no mixed coding satisfying
these hypotheses and remain exact cycles in the evidence.

For a changed odd multiplier q, replace c by q^k. Coprimality
with six no longer suffices: the corresponding automatic unit
condition uses only primes dividing 2q. The positive 5x+1 cycles
through thirteen and seventeen are retained literally. This
structural exclusion alone has no sign-specific whole-cycle
consequence.

Several perturbation types can contribute different signed
differences. Then S_t divides a weighted sum of charges, and a
proper subsum need not lie strictly between zero and S_t after
division by a common invertible difference. Neither the
coprimality condition nor (2) may be silently retained in that
extension.
