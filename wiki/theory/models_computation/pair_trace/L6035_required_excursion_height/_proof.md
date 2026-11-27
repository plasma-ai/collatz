---
name: theory/models_computation/pair_trace/L6035_required_excursion_height/_proof
desc: "Full guard transfer from the tight endpoint seven forces every gaining head out of a prescribed corridor; an added odd stem plants a gain beyond it."
tags: []
sources: []
created: 2026-10-27T12:14:27Z
updated: 2026-10-27T12:14:27Z
---

# theory/models_computation/pair_trace/L6035_required_excursion_height/_proof

***

All statements below have author standing. Write $T(z)=z/2$ on even
integers and $T(z)=(3z+1)/2$ on odd integers. A chronological word $v$
of length $M$, with $P$ odd symbols, has the formal affine map

\[
 F_v(z)=\frac{3^Pz+C_v}{2^M},\qquad C_v\geq0.
\]

Its clock is $k=3^P/2^M$. A gaining head into endpoint $x$ means a
literal positive integer trajectory $F_v(m)=x$ with $k>1$.

## Full guards force literal positive trajectories

Suppose $x$ and $m=(2^Mx-C_v)/3^P$ are integers. If a prescribed
letter first disagreed with the parity of its integer input, the next
state would have a reduced binary denominator 2. Every later formal
letter would increase that exponent by one: its numerator remains
odd because the multiplier is odd and the additive term is divisible
by the current denominator. The final state could not be the integer
$x$. Thus every letter is literal. If $x>0$, then $m>0$, since the
nonpositive integers are forward invariant under $T$.

Consequently, divisibility by the **entire** $3^P$ suffices to transfer
a positive incoming word to another positive endpoint. A local inverse
odd congruence is not substituted for this full guard.

## Negative endpoint anchors

At endpoint $x>0$ start a formal anchor at $-1$. At an incoming
inverse state $z$, let its anchor be $-Y$ and its accumulated clock
be $k$. Then

\[
 k(z+Y)=x+1,\qquad \epsilon=kY=x+1-kz>0.
\]

Inverse even and odd edges respectively give

\[
 (z,Y,k)\longmapsto(2z,2Y,k/2),
 \qquad
 (z,Y,k)\longmapsto((2z-1)/3,(2Y+1)/3,3k/2).
\]

The odd edge is used only when its actual source is integral.
Epsilon stays constant on an even edge and increases by $k/2$ on
an odd edge. In a corridor $Y\leq C$, each odd edge therefore
multiplies epsilon by at least

\[
 r=1+\frac1{2C}.
\]

Indeed, its multiplier is $1+1/(2Y)$, evaluated before the edge.

## A finite conductor at seven

At endpoint 7, a gaining source satisfies $km\leq7$, hence $m<7$.
The complete traces of 1 through 6 close in the cycle $1,2$ and
miss 7:

\[
 1\to2\to1,\quad 3\to5\to8\to4\to2,\quad 6\to3,
\]

with 2, 4 and 5 already appearing. Thus no gaining head enters 7;
the empty head attains clock one. The trajectory of 7 itself reaches
5, so 7 is not periodic.

Let $K$ be the least integer with $r^K\geq8$. A positive incoming
path at 7 confined to $Y\leq C$ cannot contain $K$ odd edges:
they would give $\epsilon\geq r^K\geq8$, whereas
$\epsilon=8-kz<8$. Also

\[
 r^{2C}>1+2C\frac1{2C}=2,\qquad K\leq6C.
\]

Now fix any positive $n\equiv7\pmod{3^K}$. If a confined path at
$n$ reached its $K$th odd edge, its whole guard would transfer to 7.
The resulting source and intermediate states are positive integers
by the first section. The anchor path depends only on the word and
the initial anchor, so it would remain confined at 7 too. This is
impossible. Every confined path at $n$ therefore has $P<K$; its
entire guard transfers to 7, where its clock is at most one. There
is no gaining head at $n$ inside this corridor.

## A gaining head outside the conductor window

Starting at 7, perform $K$ inverse blocks $0^{e-1}1$, read in inverse
order, with the following choice of $e$:

| Current state modulo 9 | 1 | 2 | 4 | 5 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- |
| $e$ | 4 | 3 | 6 | 3 | 4 | 5 |

The new state $(2^ez-1)/3$ is a positive unit greater than $2z$.
Let $U$ be the resulting chronological word from the final state
$y_0$ to 7. It has $K$ odd symbols and length $M$ with

\[
 3K\leq M\leq6K,\qquad k_U=3^K/2^M<1.
\]

Choose the least nonnegative integer $h$ with
$3^{K+h}>2^{M+h}$. It satisfies $2\leq h\leq8K$, the upper bound
following from $3^9>2^{14}$ and $M\leq6K$.
For $n=7+3^Kj$, the source of the same word $U$ is

\[
 y=y_0+2^Mj.
\]

Solve $y+1\equiv0\pmod{3^h}$ for $j$ modulo $3^h$. This is
possible and unique because $2^M$ is a unit modulo $3^h$.
Among the three representatives $j_0,j_0+3^h,j_0+2\cdot3^h$,
where $0\leq j_0<3^h$, select one for which

\[
 m=2^h\frac{y+1}{3^h}-1
\]

is a unit. The cofactor $(y+1)/3^h$ changes by $2^M$ between
representatives, so precisely two choices are units. Each cofactor
is positive and $m>0$. The head

\[
 V=1^hU
\]

is literal: $m+1$ is divisible by $2^h$, the first block reaches
$y$, and the complete guard of $U$ reaches $n$. Its whole identity is

\[
 2^{M+h}n-C_V=3^{K+h}m.
\]

It has clock greater than one and hence $m<n$. The choice $j=0$
cannot satisfy these conclusions, since it would give a gain into 7.
Thus $j>0$, both $m,n$ are units, and

\[
 3^K<n=7+3^Kj<3^{K+h+2}\leq3^{9K+2}.
\]

At the end of the inverse $U$ segment, its anchor $Y_U$ satisfies
$k_UY_U=8-k_Uy_0<8$, regardless of the lift $j$. The remaining
$h$ inverse odd steps give

\[
 Y_{\mathrm{final}}=1+(Y_U-1)(2/3)^h<1+k_UY_U<9.
\]

Here $(2/3)^h<k_U$; if $Y_U\leq1$ the bound is immediate, and
otherwise it follows by multiplication. All anchor magnitudes remain
positive.

## Necessary actual height for every gaining head

Take any gaining head into the constructed $n$. It must exit $Y\leq C$.
At its first exit the last inverse edge is even, because $C\geq1$
and $(2Y+1)/3\leq C$ whenever $Y\leq C$. The preceding confined
part has fewer than $K$ odd edges, and the even exit adds none.
The whole exit-word guard still transfers to a positive state $z_7$
over endpoint 7. For that same word and clock,

\[
 z_n=z_7+\frac{n-7}{k},\qquad
 Y=\frac8k-z_7<\frac8k.
\]

Since $Y>C$ and $z_7>0$,

\[
 z_n>\frac{(n-7)C}{8}.
\]

This applies to every positive incoming head of clock greater than
one, including nonunit sources and arbitrary lengths and odd counts.
As $C$ tends to infinity, $K$ and $n>3^K$ tend to infinity, so the
required maximum divided by $n$ is unbounded. The construction also
has $\log_3 n<54C+2$, so along this sequence the necessary anchor
magnitude is larger than $(\log_3 n-2)/54$.

## Prescribing the original binary prefix

For a fixed constructed head $V$ of length $L$ and odd count $P$,
write its sources as $m_0,n_0$. For every $j\geq0$ set

\[
 n_j=n_0+3^{P+1}j,\qquad m_j=m_0+3\cdot2^Lj.
\]

The whole head, both unit residues and $m_j<n_j$ remain valid.
The latter inequality follows from $3^P>2^L$ and the base inequality.
The original residue $n_j\equiv7\pmod{3^K}$ is unchanged.
Because $3^{P+1}$ is odd, any prescribed residue of $n_j$ modulo
$2^s$ can be imposed. The all-head exclusion and peak bound therefore
survive this prescription, although the earlier upper bound on $n$
need not survive. The displayed head's anchors depend only on $V$,
so its final anchor is still below 9.

The retained example takes $C=32$, $K=135$ and the original prefix
$1^{63}0$. The constructed donor begins with 628 odd symbols, so
source bit 63 changes. Every clock prefix of $1^{63}0$ is at least
one; the original has no value descent during this finite prefix.
This is a literal positive integer example, not an infinite formal
word or an independently chosen pair of local-adic coordinates.

## Limits and controls

The conclusion is an obstruction to compression at one fixed gaining
endpoint. It neither supplies nor excludes a cheaper head at a later
original endpoint, a smaller-source join of clock at most one, or a
contradictory gain on a hypothetical minimum-completion divergent orbit.

The negative-anchor epsilon identity also holds for positive multiplier
five. It is a finite-domain tool, not a convergence estimate. For the
minus map the epsilon increment has the opposite sign: its cycle
$5,7,10$ has clock $9/8$ and takes epsilon from 1 to $3/8$.
Finally the displayed donors are $3\pmod4$ and start with at least
two odd symbols. Under either $5x+1$ or $3x-1$ their second input is
even, so the constructed three-map word fails the literal control guard.
