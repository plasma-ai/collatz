---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/kernel_obstruction
title: "A large kernel direction and a useful affine-image repair"
desc: "An exact finite coefficient obstruction with cheap signed and reduced-image escapes, and the remaining native height input."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: "2026-10-27T00:00:00Z"
---

# A large kernel direction and a useful affine-image repair

***

The balanced series and native row are those of
[[theory/models_computation/growing_burst_arithmetic/L8180_balanced_terminal_native_prime/_index|L8180]].
For deg P<=n, Q=trunc_{<=n}(PE), and coefficients p_i satisfying
[z^{n+h}]PE=0 for 1<=h<=t, put T=n+t+1. If |p_i|<=B_n, direct
denominator clearing gives the sufficient lower bound

\[
G\ge 7T-5n\log_2 3-\log_2 B_n-\log_2(16000(n+1)). \tag{1}
\]

Indeed ||Q||_infinity<=(n+1)B_n and, for |x|=lambda<1,
|P(lambda)|<=B_n/(1-lambda), |Q(lambda)|<=(n+1)B_n/(1-lambda).
Multiplying A,B by 243^n makes them integers. Since h in {0,1},
the combined constant is at most (6210+918+115(n+1))/(1-lambda),
less than 16000(n+1). Division by the full content cancels its two-part
in the gain and can improve it by its odd part. At t=floor(n/2), the
linear room in (1) is 10.5-5 log_2 3, about 2.57519 bits per n.
This is a sufficient price, not an upper bound on actual primitive gain.

## A necessary denominator in every full spanning family

Choose a binary period b_0,...,b_{t-1}, periodic except for a flip at
epsilon_{3t}; let delta=1-2b_0 and n=2t. In reversed coefficient order
the t by (2t+1) constraint matrix is

\[
M=(A\mid A\mid Ae_0+\delta e_{t-1}),\qquad
A_{h,j}=b_{h+j\bmod t}\quad(1\le h\le t,\ 0\le j<t).
\]

For invertible A, every integer kernel vector (x,y,z) satisfies

\[
x+y=-e_0z-\delta A^{-1}e_{t-1}z.
\]

Let D be the least positive common denominator of that inverse column.
Then D divides z. The subspace z=0 has dimension t, but the full kernel
has dimension t+1. Every rational spanning family of integer vectors
therefore contains a coefficient of magnitude at least D. This conclusion
does not depend on the performance of a lattice-reduction algorithm.

The retained literal input
[defect_period.json](evidence/assets/defect_period.json) has t=10007,
n=20014. Inverting f(z)=sum b_j z^j modulo z^t-1 computes the inverse
column up to circulant permutations. The lcm D of the rational inverse
coefficient denominators has exactly 52344 bits and is prime to three.
The full inverse identity is recomputed by the evidence. Exact integers give

\[
16000(n+1)243^n 2^{52343}>2^{7(n+t+1)}. \tag{2}
\]

Thus no full spanning family on this input can make the coarse bound
(1) positive for every member. The uniform every-word, every-order
coefficient condition is false. This single finite witness does not
refute an eventual bound with an unspecified threshold or source constant,
nor an estimate directly on the affine outputs.

Here q_n=[z^n]Q=-delta p_0, and p_0=z in reversed coordinates. Hence
every terminal-unit vector from L8180 also has a coefficient of magnitude
at least D. Since D is prime to three the condition is attainable, but
its attainment is not automatically cheap.

## Two exact repairs on the same input

The cheap periodic relation is

\[
P(z)=z(1-z^t),\qquad Q(z)=zf(z).
\]

Its constraints avoid the defect; its PE-Q has order at least T.
At lambda=128/243, P(lambda)>0 and Q(lambda)>=0, so both native affine
coefficients are negative. It is nonzero for every positive original.
After full primitive reduction its certified gain exceeds 130842 bits.
This is a finite repeated-word charge, not an orbit-divergence assertion.

To produce the missing independent direction, let I be the rational
inverse of f modulo z^t-1, put v=DI in Z[z], and set

\[
P=-\delta v-(D+\delta v_0)(z^t-1),\qquad P(0)=D.
\]

The quotient defining its degree-at-most-2t truncation is exactly

\[
Q(\lambda)=\frac{P(\lambda)f(\lambda)+\delta D\lambda^{3t}}
 {1-\lambda^t}.
\]

The numerator is divisible by 1-z^t because fI=1 modulo z^t-1;
its degree is at most 3t. These identities certify the kernel without
constructing a dense 10007 by 20015 matrix. This primitive affine row
has height of 210962 bits and gain about -808.83 bits. Its odd content
is one. That poor row is not the best image of this direction.

Align it and the cheap row to a common two-adic certificate C. One
integer Gauss step on their two affine coefficient vectors preserves
the absolute determinant and every evaluation's divisibility by 2^C.
After full primitive reduction, their independent gains are about
130842.95 and 26959.90 bits; both strict lower bounds 130842 and 26959
are checked by integer inequalities. The image determinant has 262503
bits. The polynomial coefficient obstruction is therefore repaired on its
own deciding example by pricing the actual image.

The fixture is realized by one finite positive native original: with
E truncated beyond the needed guard, compute the source residue from
V=-2^{2-k_0}(34/115+E(lambda)/27) modulo 2^{7(T+1)}. The checker
replays all 60044 complete burst guards. V has 210161 bits, k_0=2,
n_0 has 210163 bits, and the final checked v has 237926 bits. The
original changes when the tape length changes. No infinite integer
trajectory is asserted.

## The actual integer image lattice must still be paid

For any chosen aligned rank-two bank let D_image be the gcd of its
two by two coefficient minors and g_source the gcd of its evaluations
at V. Under the unimodular coordinates (a,c)->(a,aV+c), projection
onto the second coordinate has image g_source Z. The first-coordinate
kernel has step D_image/g_source, by the determinant-index formula.
Therefore the bank's source-zero intersection is generated by

\[
(D_{\rm image}/g_{\rm source})(1,-V). \tag{3}
\]

This is a statement about the integer lattice generated by the paid
bank, not permission to saturate its rational span for free.

A determinant-only bound is insufficient. The lattice
{(a,c): aV+c=0 modulo 2^C} has determinant 2^C and contains the fixed
short source-zero vector (1,-V). Every row with nonzero source value
has |a|+|c|>=2^C/V. At V=7,C=64, exact reduction of (1,-7),(0,2^64)
leaves one zero row and an independent row with gain about 2.64386,
below log_2 7. The positive quadratic gain is about 5.28771. Its small
determinant does not give two useful gains tending to infinity.

The arbitrary-conductor tests retain the same prices. For the binary
test at n=32,t=16, reduction gives minimum independent gain about 94.36
and quadratic gain about 190.92. The geometric-conductor case gives
minimum gain about 48.78. Actual source 27 at t=8 still has a zero row
and negative minimum gain; its later tested aspects have rank one. The
Mersenne source 17*2^{40}-1 has negative minimum gains at all three
aspects. Positive minus/five cycle banks remain rank one. These finite
tests separate genuine image repair from a free original-height saving.

## Exact remaining input

The general construction has cofinal rank two, but no estimate for its
second useful primitive row. The balanced native-prime construction has
cofinal prescribed residue, but no price for that coset. A credible
two-case repair would give a cheap native-prime row or a cheap signed
recurrence row, with occurrence and all original heights paid. Neither
that alternative nor a general two-image bound is proved or refuted here.
The [complete source sketch](_index.md) states the implications still needed.
