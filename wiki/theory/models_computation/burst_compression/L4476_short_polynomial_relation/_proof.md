---
name: theory/models_computation/burst_compression/L4476_short_polynomial_relation/_proof
title: "Polynomial kernel degrees and a small integral relation"
desc: "A maximal-minor degree bound controls filtered kernel dimension; counting controls one integral relation."
tags: []
sources: []
created: 2026-10-28T01:32:00Z
updated: 2026-10-28T01:40:00Z
---

# Polynomial kernel degrees and a small integral relation

***

Let $d=2n$ and use the [statement](_index.md). Extend the local word to a
binary sequence for notation only. Put

$$e_{ik}=-ik+\frac{k(k+1)}2+C_{M+i-k}-C_{M+i},\quad
\ell_i=\min_{0\le k\le2n}e_{ik}.$$

The differences $u_{h+1}-u_h=h+\epsilon_{M+h}$ show that $u_0=0$ is a
minimum. Since column $k=i$ is permitted,

$$\ell_i=e_{ii},\quad e_{ik}-\ell_i=u_{i-k},\quad
\frac{|h|(|h|-1)}2\le u_h\le\frac{|h|(|h|+1)}2.\tag{1}$$

Thus the normalized matrix is exactly Toeplitz. Only its central three
possible diagonals can have degree zero. This structure does not assert
that all integral elimination pivots are units.

The matrix has rank $n$ over $\mathbb Q(Y)$. To see this using L4471 at
its stated anchor, translate the local $3n$ bits to $[6n,9n)$. The values
$e_{ik}$ depend only on these bits, so specialization at $8/9$ gives exactly
the same matrix up to nonzero row scalars. L4471 supplies rank $n$ there,
including $n=1$. Therefore some maximal minor polynomial is nonzero.
This translation establishes only an algebraic rank statement. It does
not replace the original prefix in an evaluated height calculation.

## Maximal-minor degrees

The binary condition gives $C_{M+i-k}-C_{M+i}\le0$ and
$\ell_i\ge-i(i+1)/2$. Each determinant term therefore has degree at most

$$\sum_{i=1}^n\left(\frac{k_i(k_i+1)}2-ik_i+\frac{i(i+1)}2\right),$$

where the $k_i$ are distinct columns. If $i<j$ and $k_i<k_j$, exchanging
them increases this expression by $(j-i)(k_j-k_i)$. A maximizing assignment
therefore uses decreasing columns. The gaps between these columns, including
the two endpoint gaps, are nonnegative and sum to $n+1$. The expression
is convex in the gaps, being a sum of convex quadratics of affine functions.
Its maximum on the simplex is attained at a vertex; such vertices are
integral. All missing columns can thus be put in one gap. The selected
columns are the $t$ largest and $n-t$ smallest:

$$k_i=2n+1-i\ (i\le t),\qquad k_i=n-i\ (i>t).$$

Substitution gives the bound

$$\deg(\text{every maximal minor})\le D_n
=\frac{n(n+1)(n+2)}6+(n+1)\max_{0\le t\le n,\ t\in\mathbb Z}
 t\left(\frac{3n}2-t\right)
\le\frac{(n+1)(35n^2+16n)}{48}.\tag{2}$$

Determinant cancellation can only reduce this upper bound.

## Filtered kernel dimension

Write $K=\ker_{\mathbb Q[Y]}A$. The ring $\mathbb Q[Y]$ is a principal
ideal domain, so $K$ is free of rank $n+1$. It is a direct summand:
the quotient is isomorphic to the image of $A$, a free submodule of
$\mathbb Q[Y]^n$.

Choose a polynomial basis. If its leading coefficient vectors are dependent,
use a dependence to cancel the leading term of a basis vector of largest
degree among the involved vectors, with polynomial multiples of the others.
The operation is invertible over $\mathbb Q[Y]$ and decreases the sum of
degrees. Iteration terminates with a basis $b_1,\ldots,b_{n+1}$ having
independent leading vectors. Set $\mu_j=\deg b_j$. Independence gives

$$\deg\Bigl(\sum_j f_jb_j\Bigr)=\max_j(\deg f_j+\mu_j)
$$

for nonzero combinations. Therefore, writing $\kappa_L=\dim_{\mathbb Q}K_L$,

$$\kappa_L=\sum_j\max(0,L-\mu_j+1).\tag{3}$$

The exterior product of the basis has degree $\sum_j\mu_j$. Its coordinates
are primitive over $\mathbb Q[Y]$, since $K$ is a direct summand and a basis
extends to one of the ambient free module. Over $\mathbb Q(Y)$ those
coordinates are proportional, up to signs, to the complementary maximal
minors of $A$. Dividing the latter by their common polynomial gcd gives
the same primitive exterior vector up to a nonzero rational constant.
Consequently

$$\sum_j\mu_j\le D_n,\qquad
\kappa_L\ge(n+1)(L+1)-D_n.\tag{4}$$

This bounds the sum of basis degrees, not the largest degree or the
integer coefficient height of an entire basis.

## One small integral relation

Expand $A(Y)R(Y)=0$ with $\deg R_k\le L=n^2$. The coefficient matrix has
entries zero or one, $N=(2n+1)(n^2+1)$ columns, and at most $2n+1$ ones
in each row. Its rational rank $s$ satisfies
$s\le n(n^2+1)+D_n$. By (2),

$$7N-8s\ge\frac{n(n-4)(n-5)+42}{6}>0,\qquad
\frac{s}{N-s}<7.\tag{5}$$

The product $n(n-4)(n-5)$ is nonnegative for every positive integer $n$.
Retain any $s$ independent original rows; they have exactly the same
integer kernel. Let $B=(2n+1)^7$. The $(B+1)^N$ vectors in $[0,B]^N$
have at most $((2n+1)B+1)^s$ images under those rows. The former count
is larger, since $(B+1)^{N-s}>(2n+1)^s$. Two inputs have the same image;
their difference is a nonzero integral relation of coefficient norm at
most $B$ and component degrees at most $n^2$.

If all components vanish at $8/9$, divide their common primitive factor
$9Y-8$ in $\mathbb Z[Y]$. The polynomial kernel identity persists.
For $R_k=(9Y-8)S_k$, a coefficient of $S_k$ of maximal absolute value
and the recurrence one degree higher give
$9\|S_k\|\le\|R_k\|+8\|S_k\|$. Thus division does not increase the
coefficient norm. Repeat until specialization is nonzero. Degree strictly
decreases, so this terminates and proves the asserted existence.

For any rational $q$, the kernel of evaluation on $K_L$ is exactly
$(Y-q)K_{L-1}$, by componentwise division and cancellation of $Y-q$ in
the domain $\mathbb Q[Y]$. Hence

$$\dim\operatorname{ev}_q(K_L)=\kappa_L-\kappa_{L-1}
=\#\{j:\mu_j\le L\}.\tag{6}$$

In particular it is at least $n+1-\lfloor D_n/(L+1)\rfloor$, which
need not be $n+1$ at $L=n^2$.

## Full specialization price and scope

With $L=n^2$, clearing the complete denominator gives

$$r=9^LR(8/9)\in\mathbb Z^{2n+1},\qquad
0<\|r\|_\infty\le9^{L+1}(2n+1)^7.$$

At $M=8n$, L4470's original denominator and precision bounds imply

$$\begin{aligned}
V-\log_2(5\|r\|_\infty3^E)\ge{}&
(120-70\lambda)n^2+(75-46\lambda)n\\
&+7-\log_2 45-7\log_2(2n+1),\qquad\lambda=\log_2 3.
\end{aligned}$$

This is greater than $8n^2$ for $n\ge5$: use $3^{41}<2^{65}$,
$2n+1\le2^n$ for $n\ge3$, and $7-\log_2 45>1$.
L4470's integral evaluation-factor removal repairs a zero evaluated pair
without increasing this norm. The resulting nonzero pair may still lie
on the proposed integer source line.

The polynomial degree argument itself applies to the sign and multiplier
controls. The ternary paid estimate is where multiplier three enters.
No ordinary-integer exclusion follows from one relation alone. The
[[theory/models_computation/burst_compression/L4478_paid_polynomial_pair_supplier/_index|cofinal pair-height supplier]] remains open.
