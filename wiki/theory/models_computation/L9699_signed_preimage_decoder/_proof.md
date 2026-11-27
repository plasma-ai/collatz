---
name: theory/models_computation/L9699_signed_preimage_decoder/_proof
title: "Proof of L9699"
desc: "Slope and one signed evaluation determine the entire affine map; a positive decoder has the forced signed native itinerary."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T13:45:00Z
---

# Proof of L9699

Use $F_P(x)=(3^m x+N)/2^E$ with words read left to right.
The maps of $A=(1,2)$ and $B=(1,2,4)$ in the coordinate
$w=(x+5)/48$ are respectively $9w/8$ and $(27w+11)/128$.
For a composed word P this implies $48\mid N+5D$, so K is an integer.
Equivalently, this follows inductively from
$K_A=0$, $K_B=11$, and the composition formulas.

A fixes $-5$. Therefore

$$
H_J(F_{PA^j}^{-1}(-5))
=H_J(F_P^{-1}(-5))
=-5-\frac{JK}{3^m}=-z_0.
$$

The conjugate has slope $3^{m+2j}/2^{E+3j}$ and sends $-z_0$ to
$-5$. Unique factorization forces any positive-word representation
to have length $m+2j$ and exponent sum $E+3j$.

Suppose such a word exists. The starting and ending values $-z_0,-5$
are odd 2-adic units with odd denominators supported on three.
Every intermediate value is also 2-adically odd: solving backward
from an odd endpoint gives $(2^a u-1)/3$, which is odd, and forward
composition agrees. Thus each prescribed positive exponent is its exact
native valuation. All intermediate signs are negative, since a
nonnegative value under positive 3x+1 branches cannot later reach -5.
Negation gives precisely the positive native 3x-1 path from $z_0$ to 5.
In particular $z_0>0$ is necessary.

Conversely, negate a positive signed native path with the stated counts.
Its exponents are positive: for an odd rational input of odd denominator,
$3z-1$ has even numerator; the required positive path excludes zero.
The resulting positive exponent word has the specified slope and
sends $-z_0$ to -5. Agreement of an affine map's slope and its value at
one point determines its constant, proving equality with the conjugate.
Uniqueness also follows: at every step the signed path has one native
valuation. It agrees with the usual unique positive-numerator peeling.

## Exact successful and failed tails

For $P=B,J=46$ the signed path is

$$
\frac{641}{27}\longrightarrow\frac{79}{9}
\longrightarrow\frac{19}{3}\longrightarrow9
\longrightarrow13\longrightarrow19\longrightarrow7\longrightarrow5,
$$

with exponents $(3,2,1,1,1,3,2)$, type $(7,13)$.
This is exactly $j=2$. Further laps of $5\to7\to5$ add $(2,3)$,
so every $j\geq2$ decodes.

For $P=BB,J=46$, the starting point is $82075/729$ and its exact
signed path enters the fixed point 1. Therefore no number of trailing
A blocks decodes. For $P=BBAB,J=46$, the starting point is
$86266657/177147$ and the path reaches 5 with type $(11,24)$.
This is the adjacent-block row of
[[theory/models_computation/L9698_integral_delayed_block_descent/_index|L9698's fully charged positive construction]].
Its use of a signed path establishes an affine identity; it does not
replace the original positive source by a signed or terminal cycle.

When a signed path reaches 5, later arrivals add exactly $(2,3)$.
If its first arrival has type $(L,F)$, all-tail success requires
$L-m$ even and $F-E=3(L-m)/2$, with the tail threshold
$j\geq\max(0,(L-m)/2)$. An arrival in the right signed cycle without
these count equalities is insufficient. A path entering another
cycle without visiting 5 certifies failure for all tails. A path
not resolved by either event remains undecided.
