---
name: theory/models_computation/burst_compression/L9948_gaussian_edge_span/_proof
title: "Correcting one corner with Gaussian products"
desc: "An explicit cancellation preserves a triangular independent minor and gives a fully paid quadratic specialization bound."
tags: []
sources: []
created: 2026-10-28T13:00:00Z
updated: 2026-10-28T13:00:00Z
---

# Correcting one corner with Gaussian products

***

Write $G_{a,b}(Y)={a\brack b}_Y$ for a Gaussian binomial polynomial and $T_0$ for the
pure-ramp matrix $(Y^{(i-k)(i-k-1)/2})$. For $0\le h\le n$ define

$$
v^{(h)}_{h+j}=(-1)^jY^{h(n-j)}{n\brack j}_Y,\qquad 0\le j\le n,
$$

with all other coordinates zero. The Gaussian product identity

$$
\sum_{j=0}^n(-1)^jY^{j(j-1)/2}{n\brack j}_Y X^j
=\prod_{a=0}^{n-1}(1-XY^a)
$$

proves $T_0v^{(h)}=0$: after extracting the nonzero monomial in row $i$,
the parameter is $X=Y^{1-i}$, and the factor with $a=i-1$ vanishes.

The edge bit changes only entry $(1,2n)$, by
$\delta=Y^{2n^2-n-1}(1-Y)$. Thus $v^{(0)},\ldots,v^{(n-1)}$ are still
relations. Define $u$, supported on $n,\ldots,2n-1$, by

$$
u_{n+j}=(-1)^jY^{(n-1)(n-1-j)}{n-1\brack j}_Y,\qquad 0\le j<n.
$$

In the same product identity its parameter in row $i$ is $Y^{2-i}$.
The residual vanishes for $2\le i\le n$; its first coordinate is

$$
Y^a(1-Y)J(Y),\qquad
a=(n-1)(3n-2)/2,\qquad
J(Y)=\prod_{b=2}^{n-1}(1-Y^b).
$$

The empty product is one. Set $\ell=(n^2+3n-4)/2$ and replace the last
ramp relation by

$$w=Jv^{(n)}-(-1)^nY^\ell u.$$

Here $a+\ell=2n^2-n-1$, the last coordinate of $v^{(n)}$ is $(-1)^n$,
and the last coordinate of $u$ is zero. The two edge residuals cancel
exactly, proving $T_ww=0$.

The submatrix of the rows $v^{(0)},\ldots,v^{(n-1)},w$ on the last
$n+1$ coordinates is triangular, with diagonal entries
$(-1)^n,\ldots,(-1)^n,(-1)^nJ$. Since $J(8/9)>0$, the evaluated rows
are independent.

Each $v^{(h)}$ has degree at most $n^2$. The degrees of both terms in $w$
are at most

$$D=n(3n-1)/2-1.$$

For example $\deg(Jv^{(n)})=n^2+\sum_{b=2}^{n-1}b=D$ and
$\ell+(n-1)^2=D$. These bounds also hold at $n=2$.
At $q=8/9$ the product formula for Gaussian coefficients gives

$$
0<{a\brack j}_q
=\prod_{b=1}^j\frac{1-q^{a-j+b}}{1-q^b}
\le(1-q)^{-j}\le9^a.
$$

All monomials have nonnegative exponents, and $0<J(q)\le1$. Hence every
coordinate of the family at $q$ has absolute value at most $2\cdot9^n$.
Multiplication by $9^D$ clears the full denominator and gives the stated
integral family; no evaluated gcd is removed.

Using the complete original $E,V$ from L4470 gives a margin at least

$$
(120-71\lambda)n^2+(75-47\lambda)n
7+2\lambda-\log_2 10,\qquad \lambda=\log_2 3.
$$

This is greater than $7n^2$: use $3/2<\lambda<65/41$ and
$\log_2 10<4$. The coefficient of $n^2$ after subtracting $7n^2$,
the linear coefficient, and the resulting constant lower bound are all
positive.

The local word specifies the coefficient equations, while every earlier
prefix bit remains charged in $E$. Cofinal instances of this restricted
family already have long constant subwindows; the construction supplies
no new arbitrary-word or actual-orbit reduction.
