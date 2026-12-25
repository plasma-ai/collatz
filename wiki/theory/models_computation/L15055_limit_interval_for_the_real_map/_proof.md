---
name: theory/models_computation/L15055_limit_interval_for_the_real_map/_proof
desc: |
  On dyadic rays a first failure would have an invariant
  law. The implied upper bound on entry conflicts with a
  certified covering.
tags: []
sources: []
created: 2026-12-24T22:55:16Z
updated: 2026-12-24T22:55:16Z
---

# theory/models_computation/L15055_limit_interval_for_the_real_map/_proof

***

For [[theory/models_computation/L15055_limit_interval_for_the_real_map/_index|L15055]]
## Entry and the first failure

Here are the reductions. The complete proof including the
bounds for the finite sums is in `real_entry` in
`paper/parts/p02_two_starts/pair_law.tex`.

Omit rational points. At half the coordinate let
$d(y)$ indicate fractional part in $[1/4,3/4)$ and
$M(y)=3^{d(y)}y/2$. Let $H(y)$ indicate that the orbit
goes below $9/8$, counting time zero. On each ray of
ratio three the order is preserved since the gap of two
exponents changes by at most one. The point in
$[3/8,9/8)$ stays in this interval. A point below
$3/8$ maps below $9/16$, so the interval below $9/8$
is invariant. Thus
$$
                  H(y)\ge H(2y)\ge H(3y).
$$
Indeed $H(2y)$ is either $H(y)$ or $H(3y)$.

Suppose failure has positive measure. On the phase circle
$\log_3 y$ modulo one, rays with failures form a forward
invariant set of positive measure for an irrational
rotation. Almost every ray thus has failure at every
sufficiently high point. Consequently the integral of
$H(y)\,dy/y$ over $[T,3T)$ tends to zero. Applying this on
$[T,2T)$ gives a finite first failure $z$ on almost every
dyadic ray. Choose $\log_2 y$ modulo one uniformly. Then
$$
 p(A)=\Pr(z\ge A)=\frac1{\ln2}\int_{A/2}^A H(y)\frac{dy}y .
$$

Use the section $H(z/2)=1,\ H(3z/2)=0$. It has one
point per ternary phase almost surely. The map
$z\mapsto 2z/3^{d(z)}$ preserves the section and
rotates phase. Its odd points are exactly the dyadic
first failures. Existence of a predecessor there in
the full section forces $d(z/2)=0$, since the decisions
at $z/2$ and $3z/2$ are complementary for odd $z$.
Return to the odd part acts by
$S(z)=2^wz/3$ for the first $w\ge1$ returning to
the odd arc. It rotates the dyadic rays and so preserves
the law of first failure.

## Two bounds

At $A=4\cdot3^m$ take $x$ on $[A,2A)$ with logarithmic
density. Let $j$ be the first nonnegative index with
$d(2^{j-1}x)=0,\ d(2^jx)=1$ and write
$S^m(2^jx)=2^W x/3^m$. Return preserves weak order on
each dyadic ray. Therefore
$$
              p(A)-p(9A)\le\Pr(2^W x/3^m<9A).
$$
For uniform measure on one period of length $2\cdot3^m$,
$W+2$ is the sum of $m+2$ independent geometric waits
of parameter one half, starting at one. Each decision
arc doubles onto a period. At odd returns multiplication
by $2/3$ consumes a uniform ternary digit of the integer
part and leaves the remaining digits uniform. The proof
of `real_wait` gives the conditioning explicitly.

Reflection and the binomial tail bound in `real_entry`
give an upper sum $0.642051436408$ before division by
$\ln2$ for odd $m$ from 21 through 399. Hoeffding's
inequality adds less than $10^{-7}$ after division.
Telescope using $p(A)\to0$ to get $p(A_0)<0.9265$
at $A_0=4\cdot3^{21}$.

On cells of length $1/128$, mark cells below $9/8$,
then any cell whose image under $M$ or tripling lies
in marked cells. Both rules preserve $H=1$ off the
rationals. The program counts an upper bound on the
unmarked logarithmic mass on $[A_0/2,A_0)$ as in
`real_entry`. This gives
$$
 p(A_0)\ge1-\frac{1000\cdot115074653311940588}
                     {8\cdot2^{58}\cdot693}>0.927,
$$
a contradiction. Entry in the original coordinate follows.
On $J$ the coordinate $\log_3(4x/3)$ modulo one rotates
by $-\log_3 2$. Uniform distribution gives the stated
frequencies and all subsequential limits.
