---
name: theory/g0_cycles/L2932_grouped_paired_zero_exclusion/_proof
desc: "Ordinary exclusion for one grouped run of each paired source label, using an explicit minimum bound and complete finite remainder."
tags: []
sources: []
created: 2026-10-27T15:31:01Z
updated: 2026-10-27T15:31:01Z
---

# theory/g0_cycles/L2932_grouped_paired_zero_exclusion/_proof

***

Let R_0=(2,2) and R_2=(1,1,2,2). There is no positive ordinary 3x+1
cycle with cyclic exponent presentation R_2^M R_0^L for integers M,L>=1.
Rotations and repeated presentations are included. This does not exclude
arbitrary interleavings or words containing R_1=(1,2,2).

Since M>=1, the presentation contains exponent one and cannot be the
trivial cycle through one. At macro boundaries write x=18w+1. The two exact rows are

    F_0(w)=9w/16,              F_2(w)=(81w+5)/64.

Let X=16^L, Y=9^L, P=81^M, Q=64^M and D=XQ-YP. Starting just after
the zero run, exact composition gives

    w_min = (5/17)*Y*(P-Q)/D.

The positive source condition requires D>0. Each F_2 increases w>0,
and each F_0 decreases it, so this is the least boundary coordinate.
The physical intermediate odd states have no smaller value: the ones
increase and the terminal two twos decrease to the next boundary.

Ordinary integrality throughout L zero rows gives w_start=16^L*t and
w_min=9^L*t for a positive integer t. Thus

    t=5(P-Q)/(17D),       m=18Yt+1>=18*9^L+1.             (1)

This extra divisibility is absent from the unbounded rational family.
It is not obtained by multiplying that family by a denominator.

## A finite reduction for all lengths

Since 3^24>2^38, (81/64)^5>(16/9)^2. The condition D>0 implies
M<(5/2)L. Hence the source presentation has K=2L+4M<12L.
L2921 applies without a primitive-period or coprimality assumption and gives

    m<(2^18433/3)K^(17/3)<(2^18433/3)(12L)^(17/3).

Combining this with (1), cubing, and using 9^L>2^(3L), gives the necessary
strict inequality

    54^3 * 2^(9L) < 2^55299 * (12L)^17.                 (2)

At L=8192 the reverse strict inequality holds by direct integer
comparison. The quotient 2^(9L)/L^17 increases for every L>=3, since
512*3^17>4^17. Thus (2) excludes every L>=8192. This uses the
minimum bound as a bound on the source minimum, not its maximum.

## Exactly one candidate for each remaining length

For 1<=L<8192, (1) and t>=1 would imply

    (17X+5)/(17Y+5) <= (81/64)^M < X/Y.                 (3)

The interval in (3) has multiplicative width strictly below 81/64,
because

    81Y(17X+5)-64X(17Y+5)
      = X(289Y-320)+405Y > 0.

Consequently only the largest M with XQ>YP can possibly satisfy (3).
The exact checker maintains X,Y,P,Q by integer multiplication, choosing
this M without a floating logarithm. It verifies XQ>YP and
64XQ<81YP for every L. For all 8191 remaining lengths it finds

    0 < 5(P-Q) < 17(XQ-YP),                            (4)

contradicting t>=1. The largest candidate value of t in this complete
remainder is 725/6487 at (L,M)=(1,2); the final M is 20006.
Every smaller M was already excluded by the interval argument. This
completes the reduction and finite remainder for all positive M,L.

## The rational obstruction and the ordinary conclusion

The rational member L=52,M=127 has 143<w_min<144, so its least physical
odd state exceeds 2575. Its t=w_min/9^52 lies strictly between zero
and one. It is one member of the rational family with unbounded minimum
and arbitrarily long zero runs. Those words defeat the fixed phase
graph's height-only coverage, but their entire grouped family is excluded
by ordinary integrality and the present argument. Neither statement
supplies a compatible path for an arbitrarily interleaved ordinary source.

For completeness, put alpha=log(16/9)/log(81/64) and M=floor(alpha*L).
The number alpha is irrational: a rational equality would imply
2^(4b+6a)=3^(2b+4a) for positive integers a,b. Along integers L tending
to infinity with fractional part(alpha*L) tending to zero from above,
r=(9/16)^L*(81/64)^M tends to one from below. The closed formula is
w_min=(5/17)*(r-(9/16)^L)/(1-r), which tends to infinity. This
uses the elementary recurrence of an irrational rotation. It does not
supply t as a positive integer. The ordinary exclusion keeps that stronger
arithmetic requirement; t<1 is checked on the finite remainder above.

The 3x-1 controls have different forcing and negative ordinary logarithmic
defect; multiplier-five controls have different macro gains. Negative
3x+1 cycles fail positivity. None is an input to this exclusion.

The evidence recomputes the three cap comparisons, the uniqueness bound,
every candidate in the finite remainder and the displayed rational guard.
The infinite logarithmic input remains L2921 and its declared dependencies,
all at their recorded standing. The finite check does not independently
verify that infinite input.
