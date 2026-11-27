---
name: theory/models_computation/non_well_founded_loop_exclusion/L5376_negative_block_mean_clock_obstruction/_proof
desc: "A finite boundary limit becomes constant in probability, contradicting critical mean accumulation, and exact inverse orbits remove the remaining clock."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5376_negative_block_mean_clock_obstruction/_proof

All comparisons and canonical states have the convention of L5368.
In particular H(2n)>=H(n) and H(2n+1)>=H(3n+2) for n>=1.
Write U=U0+U1 and lambda=rho(U)>=2. There is a positive Perron
column v0 of U, since U is irreducible. All clock canonical states
are positive.

## 1. Almost-sure summability without a finite mean

Let L be a binary block length for which the average log infinity
norm is negative. Read independent fair binary digits after a leading
unit, and divide them into consecutive blocks of length L. Their
log product norms are independent identically distributed variables
on a finite set, with negative mean. Every such norm is positive
because the clock letters have positive row sums.

The strong law and submultiplicativity imply exponential decay of
the prefix product norms almost surely. A terminal fragment of fewer
than L digits contributes only a fixed finite bound. Consequently

    sum_j norm_1(Z_j) < infinity almost surely.        (1)

This sum need not be integrable. Indeed E Z_j=(U/2)^j a_O, so its
mean cannot decay under the present spectral hypotheses.

## 2. The mantissa argument only needs convergence in probability

Suppose a scalar output on canonical numerals tends in probability
to a finite function phi of the binary mantissa, and the same limit
holds on odd-forced prefixes. The exact integer odd comparisons
then imply phi>=phi composed with R almost everywhere, where R is
multiplication by 3/2 followed by binary normalization.

To justify this weaker version of L5368's boundary passage, use the
same cell maps for the odd images: their pushforward densities are
at most four, and they approach R uniformly outside one shrinking
cut cell. A probability error at any fixed threshold is multiplied
by at most four under pullback. Approximate the finite measurable
function phi by a continuous function outside a set of arbitrarily
small measure, first truncating its tails if necessary. Uniform
continuity then handles composition with the cell maps. Thus the
image outputs converge in probability to phi composed with R.
Taking an almost-sure subsequence of both sides of the inequalities
gives the asserted limiting inequality.

No integrability is needed to make this inequality an equality.
Apply a bounded strictly increasing function, such as arctangent,
and integrate against the invariant measure dx/((1+x) log 2).
The transformed inequality has equal integrals, hence is an equality.
The irrational rotation in coordinate log2(1+x) is ergodic, so phi
is a finite constant almost everywhere.

## 3. Accumulators

First suppose F=((1,p0),(0,U0)) and T=((1,p1),(0,U1)). If the
source output coefficient r_1 were zero, H would be a nonzero
nonnegative output of Z alone. The negative-block form of L5373
gives exact predecessors of 5 with Z tending to zero. Weak descent
would imply 0>=H(5)>0. Thus r_1>0.

By (1), the source accumulator increases to a finite random variable
phi almost surely. The clock state tends to zero, so H tends to
r_1*phi. Forcing the final digit odd gives the same limit. Section 2
makes phi a finite constant c.

Let p=p0+p1. The expected source increments are exactly

    E(x_(j+1)-x_j)=(p/2)(U/2)^j a_O.                  (2)

If p is nonzero, choose epsilon>0 with a_O>=epsilon*v0. The
right side of (2) is at least

    (epsilon/2)*(lambda/2)^j*p*v0.

This is not summable. But x_j increases to the finite constant c,
so monotone convergence bounds its expectations by c. Contradiction.
Therefore p0=p1=0.

Now H(n)=r_1*a_1+r_O Z(n). Apply L5373 again to predecessors of
5. Their outputs tend to r_1*a_1, whereas their common target has
output r_1*a_1+r_O Z(5). Nonnegativity and positivity of Z(5)
force r_O=0. The output is constant on all canonical states.
The even coefficient row is zero, and equality at 3->5 forces
the nonnegative odd coefficient row to vanish, as in Section 5 below.

## 4. Detectors

Now use the displayed detector matrices and r=(1,u,v), d>0.
By (1), the middle accumulator Y increases to a finite random
variable phi. Every odd input digit resets the source to dY+eZ.
After the last such digit its difference from dY is bounded by a
constant times the remaining sum of clock norms. The last odd
position tends to infinity almost surely. Thus x-dY tends to zero,
and H tends to (d+u)phi, almost surely and in probability. The
odd-forced prefixes have the same limit.

Section 2 again makes phi a finite constant. Formula (2), with
p replaced by c+h, forces c=h=0 by the same Perron lower bound.
Consequently Y(n)=a_middle, and every odd output greater than one
has the form

    H(2p+1)=C0+W Z(p),
    C0=(d+u)*a_middle, W=e+vU1>=0.

The exact inverse family from L5373 has
Z((n_t-1)/2)->0 and reaches 5. Hence C0>=H(5)=C0+W Z(2).
Since Z(2)>0, W=0, so e=0 and vU1=0. Positive row sums of U1
give v=0. The native comparison 13->20 now yields

    C0 >= C0+b(I+U0)Z(5),

so b=0. This proves all asserted coupling conclusions without
requiring contraction of the even clock letter.

## 5. Strictness and the terminal exception

The resulting even coefficient row is zero in both forms. At the
native odd step 3->5 the two outputs are equal. Normalization gives
X(5)<=C X(1), so

    0=H(3)-H(5)
     =(rT-rC)X(1)+r(CX(1)-X(5)).

Both terms are nonnegative, and X(1)=a>0. Thus the nonnegative
odd coefficient row is zero as well. No odd step out of the
terminal value 1 was used.

## A strict boundary between the hypotheses

Take

    U0=((1/10,3/10),(1/5,3/10)),
    U1=((4/5,4/5),(4/5,7/10)).

The sum is positive with row sum two, so lambda=2. The infinity
norms are 1/2 and 8/5, whose product is 4/5<1. Thus already
the one-digit average log norm is negative. The matrices do not
commute and do not have the same constant row sums individually.
They illustrate almost-sure clock decay at a nondecaying mean.
In contrast U0=U1=I has mean radius two but zero logarithmic
block averages; every period product is I and no clock state
vanishes. Mean criticality alone supplies neither (1) nor the
inverse-family conclusion.
