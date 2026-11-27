---
name: theory/g0_cycles/L2904_bounded_height_rational_cycles/_proof
desc: "Two-run affine fixed points, intrinsic small-seed primitivity and an irrational-rotation construction in nonintegral congruence classes."
tags: []
sources: []
created: 2026-10-26T08:54:00Z
updated: 2026-10-26T09:02:55Z
---

# theory/g0_cycles/L2904_bounded_height_rational_cycles/_proof

Use the literal blocks A and B proved in
[[theory/g0_cycles/L2903_expanding_small_seed_returns/_index|L2903]]. Put

\[
\alpha=531441/131072>1,\quad \beta=59049/65536<1,\quad
a_0=607537/400369,\quad b_0=70025/6487.
\]

Thus \(A(Y)+a_0=\alpha(Y+a_0)\) and
\(B(Y)-b_0=\beta(Y-b_0)\).

## The literal closed source

Let k,l be positive, k+l odd, and \(\mu=\alpha^k\beta^l<1\).
The unique fixed point of \(B^l A^k\) is

\[
Y_*=(a_0+b_0)\frac{1-\beta^l}{1-\mu}-a_0>b_0. \tag{1}
\]

The inequality follows from \(\mu>\beta^l\). Starting at this light
value, use k blocks A and then l blocks B, swapping the two physical words
after every block. The number of swaps is odd, so the two trajectories end
at the opposite starting values. Concatenating their words gives one cycle
of length and exponent sum

\[
K=2(12k+10l),\qquad A_{\rm total}=2(17k+16l).
\]

The first half starts at 8Y_*+1 and ends at Y_*; the second returns from
Y_* to 8Y_*+1. The two half exponent totals differ by six, since every block
swaps signed height 3 with -3. Hence the actual half-height variable starts
at 3 and has the recurrence of L2903. All oriented U are integral, and all
absolute heights are at most three. They are nonconstant, since A passes
through heights 2,1,0.

All phases are positive rational numbers. For any cyclic positive exponent
word, its numerator formula has odd numerator and odd conductor
\(2^{A_{\rm total}}-3^K\). The numerator is odd because its initial
term is odd and every later term contains a positive power of two. Reduced
phases are therefore odd 2-adic rationals, and the affine equations imply
that the displayed exponents are their exact valuations. This verifies the
parity convention without asserting ordinary integer values.

## Primitivity

Suppose the full exponent word repeats its primitive word d>1 times. The
rational cycle repeats that shorter period too, by uniqueness of the affine
fixed point. An even d would make the displayed half period a whole number
of primitive periods, contradicting its interchange of the unequal values
8Y_*+1 and Y_*. Thus d is odd.

Since both full length and full exponent sum are even, their quotients by
odd d are even. A displayed half window consists of (d-1)/2 whole primitive
periods and one primitive half period. Subtracting half the displayed exponent
sum cancels the whole periods. The h and U coordinates are therefore the
intrinsic primitive half coordinates repeated d times.

The oriented small seeds are exactly the block boundaries by L2903.
Consecutive seeds are separated by either the twelve-step A block or the
ten-step B block, so their types are intrinsic to the phase sequence.
Around the full cycle their label sequence is
\(A^k B^l A^k B^l\), with exactly four cyclic changes of type. Repeating
a primitive period d times would make four divisible by d. No odd d>1
does so. Thus the displayed word is primitive.

## Unbounded minima

Put \(\theta=\log\alpha/(-\log\beta)>0\). It is irrational: a
rational relation \(\theta=r/s\), r,s positive integers, would give
\(\alpha^s\beta^r=1\), or
\(3^{12s+10r}=2^{17s+16r}\), impossible by prime factorization.

Irrational rotation supplies odd k and even l tending to infinity with
\(0<l-k\theta\to0\). This is the ordinary density of fractional
parts, applied to \(j\theta+\theta/2\). For completeness, density
follows by pigeonholing N+1 fractional parts into N equal intervals, giving
a nonzero rotation increment of absolute size below 1/N. Multiples of that
increment give an arbitrarily fine net of the circle; translating such nets
also shows that every tail of the positive orbit is dense. Choosing the
side of the desired point gives the strict positive error.

Now \(\mu=\beta^{l-k\theta}\to1^-\), whereas \(\beta^l\to0\).
Equation (1) tends to infinity. At each block boundary the light value is
at least Y_*: A increases it, and B decreases it toward b_0 from above.
Every within-block coordinate has nonnegative constant term and slope at
least \(19683/32768\), as the two finite affine prefix lists verify.
Consequently every phase of the full cycle is at least
\((19683/32768)Y_*\).

## A provably nonintegral subfamily

Retain d=400369 and C=31976931744 from L2903. For the two-run fixed point,
substitution in (1), or multiplication of the affine maps, yields

\[
D(6487Y_*-70025)
=3^{10l}C\frac{531441^k-131072^k}{d},\qquad
D=2^{17k+16l}-3^{12k+10l}. \tag{2}
\]

The quotient on the right is an integer. An ordinary integer Y_* therefore
requires

\[
D\mid C\frac{531441^k-131072^k}{d}, \tag{3}
\]

because D is coprime to three. This is necessary; it is not asserted
sufficient for ordinary closure.

Take \(M=2^{241}-3^{152}>C>0\), corresponding to k=1,l=14.
The affine map \(B^{14}A\) modulo M has slope one, since its dyadic
denominator is a unit and its numerator slope differs by M. Its translation
is nonzero: if its affine numerator were zero modulo M, (2) would force
\(M\mid C\). Thus it has no fixed point modulo M.

Both A and B induce affine permutations modulo M, since M is coprime to six.
Let L be an even common multiple of their finite permutation orders.
Whenever \(k\equiv1\pmod L\) and \(l\equiv14\pmod L\), their
composition is the same fixed-point-free translation modulo M. Its rational
fixed point cannot be an integer. No factorization of M or computation of
the possibly huge orders is needed for this existence argument.

The preceding irrational-rotation argument works inside these progressions:
write k=1+Lu, l=14+Lv, and approximate the fixed fractional target
\((14-\theta)/L\) by u\theta from the appropriate side. There are
unbounded u and v with \(0<l-k\theta\to0\). Because L is even, k is
odd and l is even. The family so obtained is primitive, nonintegral and has
unbounded minimum, as required.

## Scope

The argument is unconditional and only claims nonintegrality on the chosen
progressions. Finite examples k,l=(1,14),(2,27),(3,42) have primitive periods
304,588,912 and light denominators of 237,460,718 bits. They are calibration
of (1)-(3), not a uniform integer-cycle exclusion. Integral differences,
bounded heights and large real minima have all survived; the missing property
is the full ordinary numerator divisibility. This is an author proof only.
