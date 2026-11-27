---
name: theory/g0_cycles/L2538_bounded_exponent_potential_closure/_proof
desc: "Positive cyclic forcing gives literal target equations, bounded complete coordinates, whole-conductor equivalence and least forced height closure."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:52:42Z
---

# theory/g0_cycles/L2538_bounded_exponent_potential_closure/_proof

All indices are cyclic. Let the source phases satisfy
$2^{a_i}x_{i+1}=3x_i+1$, with $a_i\ge1$, $A=\sum_i a_i$ and
$D=2^A-3^K>0$. For the forward arc from i to j, of length
$\ell\in\{0,\ldots,K-1\}$, write its exponent sum as $E(i,j)$ and set

$$
W_{ij}=3^{K-1-\ell}2^{E(i,j)},\qquad
\rho_i=\sum_jW_{ij},\qquad x_i=\rho_i/D.
$$

Put $R=\max_i\rho_i$, $M=R/D$, $G=\gcd(D,\rho_0)$ and $q=D/G$.
The source reduced denominator is q at every phase, since both
2 and 3 are units modulo D.

## Literal construction and completeness

For an integer vector $r\ge0$ define

$$
b_i=a_i+r_{i+1}-r_i,\qquad
d_i=\frac1D\sum_jW_{ij}(2^{r_j}-1),\qquad
y_i=\frac{x_i+d_i}{2^{r_i}}
    =\frac{\sum_jW_{ij}2^{r_j}}{D2^{r_i}}.                 \tag{1}
$$

Cyclic composition of the forcing $2^{r_i}-1$ gives

$$
2^{a_i}d_{i+1}=3d_i+2^{r_i}-1.
$$

Substitute this and the actual source row into (1):

$$
2^{b_i}y_{i+1}=3y_i+1.                                  \tag{2}
$$

The closing row is included. Positivity follows from $W_{ij}>0$.
When every $b_i\ge1$, the target has totals (K,A), determinant D,
and the unique fixed point of its composed affine word. Every rotated
word numerator is odd, as is D. Thus its phases have odd numerator
and odd denominator, and (2) has exact valuation $b_i$. These are
literal accelerated edges, not just formal affine equations.

Conversely, for any positive word b of the same totals set
$r_i=\sum_{j<i}(b_j-a_j)$, then subtract the minimum. This is the
unique normalized solution of $b_i-a_i=r_{i+1}-r_i$. On an arc of
length l each of the two exponent sums is between l and $l+A-K$;
their difference has absolute value at most $A-K$. Consequently

$$
\min_i r_i=0,\qquad 0\le r_i\le B:=A-K.                  \tag{3}
$$

Adding a common constant to r changes neither b nor y. This proves
complete finite parametrization for all same-total target words,
without an even-even or block-grammar restriction.

## Whole conductor and finite carries

Let $S(r)=\sum_jW_{0j}2^{r_j}$. Equation (1) and the target's word
formula imply $S(r)=2^{r_0}\rho_b$. Since G is odd,

$$
q_b\mid q\quad\Longleftrightarrow\quad
G\mid\rho_b\quad\Longleftrightarrow\quad S(r)=0\pmod G.   \tag{4}
$$

The equivalence keeps every prime power. For an ordinary source
$G=D$, it is exactly target integrality. Under (4), $qd_i$ is an
integer; for an ordinary source each $d_i$ is an integer. Since
$r_i\ge0$, the positive sum defining $d_i$ also gives $d_i\ge0$.
The strict height requirement has the equivalent forms

$$
\sum_jW_{ij}2^{r_j}<R2^{r_i},\qquad
0\le d_i<2^{r_i}M-x_i.                                  \tag{5}
$$

These are bounds on actual finite source carries. They do not imply (4).

Each target phase can be expressed using only actual source phases:

$$
y_i=2^{-r_i}x_i+
\frac1{D2^{r_i}}\sum_jW_{ij}(2^{r_j}-1)
              (2^{a_j}x_{j+1}-3x_j).                    \tag{6}
$$

The parenthesis is the actual unit-forcing source row. The possible
denominator D in (6) explains why unrestricted signed source reach
does not make arithmetic automatic.

## Forced edits and finite completeness

Fix a lower vector l in $[0,B]^K$. Start at $r=l$ and repeat:

1. A violated adjacency forces
   $r_{i+1}\ge r_i+1-a_i$.
2. A violated height row in (5) forces $r_i$ to increase by at least one.

Both edits are compulsory in any feasible extension. For the first,
raising $r_i$ only strengthens the required lower bound on $r_{i+1}$.
For the second, if $r_i$ stays fixed, raising the other coordinates
cannot decrease the left side of (5), while its right side stays fixed.
Hence every feasible extension dominates every iterate. If an edit
exceeds B there is no feasible extension in the box. Otherwise there
are finitely many increases, at most KB unit increases from zero,
and termination gives a feasible vector dominated by every other one.
This proves the claimed componentwise leastness.

For any feasible destination $r^*$, start at the least feasible vector
above zero. Increase one unfinished coordinate by one, then apply
forced closure. The result stays below $r^*$ by the compulsory-edit
argument. Its coordinate sum increases. Iteration reaches $r^*$.
Together with (3), this is complete for every strict-maximum
same-total target. It is not a polynomial complexity bound or a
claim that a conductor congruence survives the edits.

A practical exact correction is to match one or more increments
against the residue of S. Raising coordinate j by h changes S by

$$
\Delta(j,h)=W_{0j}2^{r_j}(2^h-1),\qquad 1\le h\le B-r_j. \tag{7}
$$

After matching modulo all of G, check every adjacency and height
inequality again. An accepted tuple gives a complete literal target.
Further unaccounted forced edits would invalidate the residue test.
No general existence theorem for a bounded number of increments follows.

## Ordinary rank consumer and controls

A nontrivial positive ordinary source has every odd phase at least 3.
Multiplying its rows gives

$$
3^K<2^A=\prod_i(3+1/x_i)\le(10/3)^K<4^K.
$$

Thus $1<A/K<2$. A same-total positive target cannot have a constant
integer exponent word. Its primitive period is at most K; if (4)
and (5) hold it is ordinary, nontrivial and of strictly lower rank
than the original primitive source. This is the precise use of a
single positive ordinary unit-forcing source.

The algebraic construction also has native versions for other odd
multipliers and forcings. It does not assert that they always descend.
Complete declared cells of the positive $3x-1$ controls, the least
$5x+1$ cycle, the $5x+1$ cycle through 17, and the offset-59 source
have no accepted strict-height output. The nonleast $5x+1$ cycle
through 13 does descend to the cycle through 17 after a potential
of span two. These are actual tests in their native maps.
The exact inputs and finite domains are in the
[[research/g0_cycles/higher_support_literal_descent/source_filters/evidence/_index|shared evidence]].
