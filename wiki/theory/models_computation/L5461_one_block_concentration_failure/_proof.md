---
name: theory/models_computation/L5461_one_block_concentration_failure/_proof
desc: "Fixed-sum injectivity and a separated geometric subsequence give the concentration bounds; exponent increments give an infinite positive subfamily."
tags: []
sources: []
created: 2026-10-26T14:42:23Z
updated: 2026-10-26T14:42:23Z
---

# theory/models_computation/L5461_one_block_concentration_failure/_proof

***

For $0\le j<K$ the run of exponent-one steps gives

$$
x_j=C(3/2)^j-1,\qquad
x_0=\frac{3^K-2^K}{D},\qquad
C=x_0+1=\frac{2^A-2^K}{D}>0.
$$

The closing edge verifies the displayed fixed point directly. Its
block quotient is $a=(2^{A-K}-1)/D$. All rotation numerators and
this block numerator are odd over the full odd conductor $D$.

## Atoms at fixed coefficient sum

If two distinct subsets of equal cardinality had the same sum of the
$x_j$, their difference would give

$$
\sum_{j=0}^{K-1}d_j3^j2^{K-1-j}=0,
\qquad d_j\in\{-1,0,1\}.
$$

Choose the largest index with $d_j\ne0$. Its term has uniquely
least 2-adic valuation, a contradiction. Thus an atom of the subset
sum has at most one representation at each cardinality, hence at most
$K+1$ representations in total. Uniform subset sums therefore have
maximal point mass at most $(K+1)/2^K$. Signed sums are twice the
subset sums minus their total, so have the same maximal point mass.

For the lazy law, fix instead $s=\sum_j\eta_j$, with
$\eta_j\in\{-1,0,1\}$. Two assignments at the same $s$ and the
same value would give the preceding polynomial identity with
$d_j\in\{-2,-1,0,1,2\}$. Choose the smallest nonzero index and
divide by its power of three. Reduction modulo three leaves its
nonzero coefficient times a power of two; none of $\pm1,\pm2$
vanishes modulo three. This is impossible. There is at most one
assignment for each of the $2K+1$ possible sums $s$, each having
probability at most $\max(1-\mu,\mu/2)^K$. This proves the
general point bound.

Adjoining $a$ convolves the distribution with an independent one-step
law. Convolution with any probability law cannot increase maximal
point mass: each new atom is a weighted average of old atom masses.
No independence between the deterministic coordinates is assumed.
The randomness is solely in the auxiliary coefficients.

## Concentration at the required physical scale

Assume $x_0>1$. Select the $m=\lceil K/2\rceil$ even-indexed
coordinates and write $y_j=x_{2j}=C r^j-1$, $r=9/4$. For every
$j\ge0$,

$$
y_j-\sum_{i<j}y_i
=C\left(\frac{r-2}{r-1}r^j+\frac1{r-1}\right)+j-1
\ge C-1=x_0>1.
$$

Any two subset sums of these selected coordinates differ in absolute
value by more than one: use their largest differing index and subtract
all smaller coordinates. Hence their signed sums are separated by more
than two. After fixing every other sign, an interval of length two
contains at most one of the $2^m$ equally likely selected sign patterns.
Averaging gives the bound $2^{-m}$. Conditioning additionally on the
block-quotient sign proves the identical bound for the extended list.

This also covers closed intervals of length two, since the separation
is strict. Scaling all coordinates by $D$ scales the interval radius
by $D$; it does not turn this physical-scale statement into a point
concentration lower bound.

## Infinitely many positive primitive words

Put $\alpha=\log_2 3$ and $A_K=\lceil K\alpha\rceil$.
Unique factorization gives $K\alpha\notin\mathbb Z$, so
$1<2^{A_K}/3^K<2$. The increments $A_K-A_{K-1}$ belong to
$\{1,2\}$, and infinitely many equal one: otherwise
$A_K/K\to2$, contradicting $A_K/K\to\alpha<2$.

At every such increment,

$$
\frac{2^{A_K}}{3^K}
=\frac23\frac{2^{A_{K-1}}}{3^{K-1}}<\frac43<\frac32.
$$

For $K\ge2$ this gives

$$
x_0=\frac{3^K-2^K}{2^{A_K}-3^K}
>2\bigl(1-(2/3)^K\bigr)>1.
$$

The coordinates increase with $j$, and $e=A_K-K+1\ge2$.
There is exactly one letter greater than one, so the word is primitive.
Their lengths are unbounded. Each exponential upper bound is eventually
smaller than $N^{-B}$ for every fixed $B>0$, with $N=K$ or $K+1$.
For the lazy law, $\max(1-\mu,\mu/2)<1$ at every fixed
$0<\mu\le1$.

These are positive rational cycles. The argument refutes an alleged
uniform concentration implication from that word-level domain; it does
not make the family into integer cycles or refute a statement that
uses extra integer-cycle hypotheses. A dichotomy may place every one
of these words in its residual-construction branch.
