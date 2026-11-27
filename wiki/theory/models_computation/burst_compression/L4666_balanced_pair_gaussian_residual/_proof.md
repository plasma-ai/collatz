---
name: theory/models_computation/burst_compression/L4666_balanced_pair_gaussian_residual/_proof
title: "A Gaussian residual with exact integral reconstruction: proof"
desc: "Balanced pairs, a Gaussian inverse, and its indispensable divisibility constraints."
tags: []
sources: []
created: 2026-10-28T21:10:00Z
updated: 2026-10-28T21:10:00Z
---

# A Gaussian residual with exact integral reconstruction: proof

***

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/notation|Use the actual terminal support and free character]].

The Thue--Morse word and the period-ten word 1010010101 both
satisfy

$$
 \epsilon_{2j}+\epsilon_{2j+1}=1.
$$

For a balanced-pair word, put $\gamma_j=\epsilon_{2j}$. Since
$M=18n$ is even, there is an exact local identity

$$
 u_{2h}=2h^2,\qquad
 u_{2h+1}=2h(h+1)+\gamma_{M/2+h}.
 \tag{BF}
$$

Thus the difference from the alternating matrix is zero in the
same-parity row/column blocks and equals
$(Y-1)\gamma_{M/2+\lfloor(i-k)/2\rfloor}
 Y^{\lfloor(i-k)^2/2\rfloor}$
in the other two blocks. This identifies an actual arithmetic
perturbation; it does not assume that an alternating relation survives.

In fact the unchanged frame is insufficient. At $n=6,18$, for each
of the two required words, its residual matrix against the cardinal
alternating frame described in [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/height_and_frames|the frame construction]] has rank $t=n/2$. The retained certificates evaluate
the integral residual at $Y=2$ modulo $1000003$; full column rank
there proves full column rank over $\mathbb Q(Y)$. Consequently
there is no nonzero rational-function combination of the alternating
frame that is also an actual-word relation at those windows. For
Thue--Morse this test even allows the extra earlier column of the
alternating window, so it does not discard a legitimate actual
terminal column to obtain the failure.

## Exact smaller equations with an explicit denominator

For $n=2t$, use the actual terminal support and pivot on the first
$t$ even columns against the $t$ even rows. Write the resulting
blocks as

$$
 \begin{pmatrix}B&C\\J&G\end{pmatrix},\qquad
 B_{hs}=Y^{2(h-s)^2}.
$$

Here $h=1,\ldots,t$ indexes the even rows, and
$s=s_0,\ldots,s_0+t-1$ are the actual half-column indices;
in particular $1\le s\le n$.

After row and column monomial factors, $B$ is a Vandermonde matrix
on the nodes $Y^{-4h}$. Its inverse has a common nonmonomial
denominator dividing

$$
 d_t(Y)=\prod_{j=1}^{t-1}(1-Y^{4j}).
$$

This follows directly from Lagrange interpolation: the denominator for
node $h$, after removing its monomial factor, is
$\prod_{j=1}^{h-1}(1-Y^{4j})
 \prod_{j=1}^{t-h}(1-Y^{4j})$.
The ratio of $d_t$ to this product is the Gaussian binomial
${t-1\brack h-1}_{Y^4}$, an integral polynomial.

Choose the least $K\ge0$ clearing the remaining monomial poles, and put

$$
 D=Y^Kd_t,\qquad U=DB^{-1}\in\mathbb Z[Y]^{t\times t},\qquad
 S=DG-JUC.
 \tag{GS}
$$

The degree of $d_t$ is exactly $2t(t-1)$. For explicit coarse bounds,
write $s=s_0+j$ and $x_h=Y^{-4h}$. The row and column factors are
$Y^{2h^2-4hs_0}$ and $Y^{2(s_0+j)^2}$, leaving the Vandermonde
matrix $(x_h^j)$. The denominator of the Lagrange polynomial for $h$
has monomial exponent
$-4((h-1)h+\sum_{\ell>h}\ell)$.
After Gaussian-binomial cancellation, the remaining Laurent
exponents are bounded below by
$-2n^2-2t^2-2t(t+1)\ge-4n^2$ and above by
$4tn+4t^2+t^2\le13n^2/4$.
Thus $K\le4n^2$ and $\deg U\le8n^2$ are valid coarse bounds;
no cubic determinant degree is charged as an uncancelled denominator.
Every entry of $U$ has coefficient
$\ell^1$-norm at most $2^{2t-2}$: one factor is an elementary
symmetric polynomial in $t-1$ monomial nodes, and the other is the
Gaussian binomial just displayed. Therefore every raw entry of $S$
has coefficient norm at most

$$
 2^{t-1}+t^2\,2^{2t-2}.
$$

These bounds price this first elimination only. They do not price an
integral kernel vector of $S$.

Precisely, an integral polynomial free vector $f$ reconstructs an
integral original relation if and only if

$$
 S f=0,\qquad U C f\equiv0\pmod D,\qquad
 R_{\rm piv}=-UCf/D,\quad R_{\rm free}=f.
 \tag{GI}
$$

All components of the divisibility condition are retained. Clearing it
by taking every coordinate of $f$ divisible by $D$ kills the
required odd constant when $K>0$; it is not a harmless denominator
removal. The coordinate $c+n$ is among these new free coordinates,
so the required character is still exactly $f_{c+n}(0)$.

## First tests and the failed identical-template recursion

The retained exact evidence constructs $U$ from
cofactors, verifies every division, checks $BU=DI$, and retains the
full $D,U,S$ matrices. Its finite results are:

| word | $n$ | $K$ | $\deg D$ | $\deg U$ | shape of $S$ | raw degree / degree after row-content division |
|---|---:|---:|---:|---:|---|---:|
| Thue--Morse | 6 | 20 | 32 | 32 | $3\times5$ | 92 / 62 |
| period ten | 6 | 6 | 18 | 16 | $3\times6$ | 78 / 64 |
| Thue--Morse | 18 | 194 | 338 | 336 | $9\times17$ | 950 / 692 |
| period ten | 18 | 144 | 288 | 288 | $9\times18$ | 900 / 698 |

The entry norms of $U$ are respectively $4,4,4900,4900$.
The raw entry norms of $S$ are $18,20,54376,58136$; after exact
row-content division they are $62,112,54598,29022$. Row-content
division preserves the equation $Sf=0$, but the reconstruction
denominator in (GI) is still the original $D$.

The retained Thue--Morse $n=6,L=60$ paid odd witness was projected
to this system. It satisfies $Sf=0$ and every divisibility in (GI),
and reconstructs the original vector exactly. Its free coordinates are
not all divisible by $D$. Thus the nontrivial integral congruence
formulation has a tested paid instance.

A proposed recursion asserting that the Schur residual is another
monomial Toeplitz matrix after row and column scaling is false on all
four tested windows. Each retained matrix has a $2\times2$ cross
ratio whose reduced numerator or denominator is not a monomial.
Cross ratios are unchanged by row and column scaling. The complete
cross-ratio polynomials are retained, so this is an exact algebraic
failure, not a visual diagnosis of a dense matrix.

The repair is to retain the polynomial residual together with (GI),
instead of dropping its nonmonomial coefficients or its denominator.
No recurrence controlling the height of its odd integral kernel has
been proved here. Further row operations are not ruled out by the
cross-ratio obstruction; their degree, height and divisibility charges
must be included.

**Standing and controls.** Author-recorded, tier 0. The polynomial identity is formal and sign-independent. Only a subsequently constructed paid input, with the same original source and the full reconstruction and prefix prices, can enter the ordinary-integer consumer. The signed and multiplier-five cycles are not excluded by this elimination.
