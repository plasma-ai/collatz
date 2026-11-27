---
name: theory/models_computation/burst_compression/L9944_surplus_degree_product_height/_proof
title: "Weighted minima in the complete coefficient lattice"
desc: "The filtered dimensions of function-field subspaces force a product-height bound; integral Gauss division bounds the point defect."
tags: []
sources: []
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:00:00Z
---

# Weighted minima in the complete coefficient lattice

***

Use the [statement's notation](_index.md). A reduced polynomial basis
$b_1,\ldots,b_r$ of $K$ has independent leading vectors and degrees
$d_1\le\cdots\le d_r$. Hence

$$
\deg\left(\sum_i f_i b_i\right)=\max_i(\deg f_i+d_i),
\qquad
k=\dim_{\mathbb Q}K_D=\sum_i s_i,\qquad s_i=D-d_i+1.
$$

Every row of $C_D$ has at most $2n+1$ entries equal to one; its other entries
are zero. Let $M_D=\ker_{\mathbb Z}C_D$, with the Euclidean norm of the
coefficient vector. This is the full saturated integer lattice in $K_D$,
not a lattice obtained by individually clearing a rational basis.

## The coefficient lattice's product of minima

Retain $a$ independent original rows of $C_D$ in a matrix $C$. They have the
same rational and integer kernel. If $g$ is the positive gcd of the maximal
minors of $C$, the kernel-covolume identity gives

$$
\Delta(M_D)=\frac{\sqrt{\det(CC^{\mathsf T})}}{g}
\le (2n+1)^{a/2}.
$$

The division by $g$ is exact; no estimate assumes it to be a unit or removes
an evaluated source gcd. For example the identity follows by taking the
primitive exterior coordinates of the rational row space: its primitive
orthogonal complement has the complementary coordinates, up to signs,
and the same Euclidean exterior norm.

Let $\lambda_1\le\cdots\le\lambda_k$ be the Euclidean successive minima of
$M_D$. Every nonzero integer coefficient vector has norm at least one.
The unit ball in its $k$-dimensional real span contains, in orthonormal
coordinates, the cube of side $2/\sqrt{k}$. Minkowski's second theorem
therefore yields

$$
1\le\lambda_j,\qquad
\prod_{j=1}^k\lambda_j
\le k^{k/2}\Delta(M_D)
\le {\cal B}:=k^{k/2}(2n+1)^{a/2}. \tag{1}
$$

## Weighting by function-field rank

Put $S_i=s_1+\cdots+s_i$ and $S_0=0$. For every subspace
$W\subset K\otimes\mathbb Q(Y)$ of function-field dimension at most $i$,

$$
\dim_{\mathbb Q}(W\cap K_D)\le S_i. \tag{2}
$$

Indeed, express a vector in the reduced basis. Its coefficient polynomials
have degrees at most $D-d_j$. Some projection of $W$ to at most $i$ of
these coordinates is injective over $\mathbb Q(Y)$, and thus over $\mathbb Q$.
The dimension of its bounded-degree image is at most the sum of those
coordinate capacities. Because the $s_j$ are decreasing, that sum is at
most $S_i$.

Let $\eta_i$ be the least coefficient Euclidean radius for which the
integer vectors of $M_D$ in that ball have function-field span of dimension
at least $i$. These radii are attained: the bounded sets of integer
coefficient vectors are finite, and an integer-scaled polynomial basis
eventually supplies all $r$ directions.

For $S_{i-1}<j\le S_i$ one has $\lambda_j\ge\eta_i$. Otherwise $j$
independent coefficient vectors of radius less than $\eta_i$ would lie
in a function-field subspace of dimension at most $i-1$, contradicting (2).
Thus (1) gives the stronger weighted inequality

$$
\prod_{i=1}^r\eta_i^{s_i}
\le\prod_{j=1}^k\lambda_j\le{\cal B}. \tag{3}
$$

Greedy extension of an independent set over $\mathbb Q(Y)$ selects
$R_1,\ldots,R_r$ with norms at most $\eta_1,\ldots,\eta_r$: at each
threshold the vectors in the ball span the required rank, so the preceding
independent set extends. Their coefficient infinity heights satisfy
$1\le H_i\le\eta_i$. Since $s_i\ge s$,

$$
\left(\prod_i H_i\right)^s
\le\prod_i\eta_i^{s_i}\le{\cal B}. \tag{4}
$$

This bounds the product of heights of a full function-field family,
not merely one short relation.

## The defect at the required rational point

Each coefficient in a product of $r$ polynomials of degrees at most $D$
is a sum of at most $(D+1)^{r-1}$ products of coefficients. Expanding a
determinant by its $r!$ permutations bounds every maximal minor by

$$
B_{\rm Pl}=r!(D+1)^{r-1}\prod_i H_i. \tag{5}
$$

The family has rank $r$, so at least one of these minors is nonzero.
Let $L=9Y-8$ and let $h$ be the minimum $L$-multiplicity among the nonzero
minors. Gauss's lemma makes division by the primitive polynomial $L^h$
integral. The leading coefficient of every nonzero minor is consequently
a nonzero multiple of $9^h$. Equations (4)--(5) give

$$9^h\le B_{\rm Pl}.$$

Division does not increase the coefficient infinity norm. If $P=LS$ and
$s_j$ has maximum absolute value among the coefficients of $S$, the
coefficient one degree higher of $P$ is $9s_j-8s_{j+1}$. It has absolute
value at least $9|s_j|-8|s_{j+1}|\ge\|S\|_\infty$. Iteration proves the
assertion for $L^h$.

Under the stated quadratic degree bound and quadratic surplus,
$N,a,k=O(n^3)$, $s\ge\eta n^2+O(n)$, and
$\log{\cal B}=O(n^3\log n)$. Hence (4) gives
$\log\prod H_i=O(n\log n)$. Equation (5) gives the same order for
$\log B_{\rm Pl}$ and therefore for $h$.

## Exact scope of the implication

The argument does not assert that the selected rows remain independent
at $8/9$. An arbitrary family can lose rank there even when every row
has polynomial gcd one. The
[[theory/models_computation/burst_compression/L9945_primitive_point_defect_family/_index|explicit defect-one families show why constant-row repair need not have a degree-independent price]].
Generic cofactors also consume sums of row degrees, which can be cubic in
$n$. Turning the divided exterior coordinates into affordable rows with
quadratic individual degrees is an open step.

The lattice argument is independent of the Collatz multiplier. Its
application must separately pay the original ternary denominator and
retain the source integer; it does not exclude signed or quinary cycles.
