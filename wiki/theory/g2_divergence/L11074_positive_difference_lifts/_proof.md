---
name: theory/g2_divergence/L11074_positive_difference_lifts/_proof
title: "Source-positive differences and a fully paid integer lift \u2014 proof"
desc: "Complete author argument with its hypotheses, contents and scope."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Source-positive differences and a fully paid integer lift — proof

***

This establishes [[theory/g2_divergence/L11074_positive_difference_lifts/_index|L11074 the stated result]] (author standing).


## Positive source and complete price

Take integers $h\geq1$, $K\geq0$, $1\leq p\leq h$ and a
nonzero integer polynomial $C$ with nonnegative coefficients and
$\deg((1-X^p)C)\leq h$. For $B=(1-X^p)C$, contact is
$\Delta C=0$, where $\Delta_{n,j}=e_{n-j}-e_{n-j-p}$,
$h+1\leq n\leq h+K$ and $0\leq j\leq h-p$.
The positive source is strictly increasing since $a>b$ and $M>0$.
Thus

$$
S_{h+1}(B)=\sum_j c_j(y_{h+1-j}-y_{h+1-j-p})>0.
$$

Writing $x=b/a$, $r=a/b$, $H=\sum c_j$, we have
$B(x)=(1-x^p)C(x)>0$, $C(x)\leq H$, $B(1)=0$ and
$Q(B)\leq H$. L11065 gives

$$
P(B)\leq\frac{\xi r^{h+1}(1-x^p)H}{b^K}
+\frac{cH}{a^K},\qquad c=\frac{M}{a-b}.
$$

The product with $1-X^p$ preserves the complete coefficient gcd:
its constant coefficient is one and recursion recovers every coefficient
of $C$ integrally from those of $B$. No content is silently omitted.

For $B=(1-X)^dC$, $d\geq1$, restrict to coordinates $j$ where
$\sum_{k=0}^d(-1)^k\binom dk y_{h+1-j-k}>0$.
This gives the same positive source argument. Now $Q(B)\leq2^{d-1}H$
and $B(x)=(1-x)^dC(x)$, so

$$
P(B)\leq\frac{\xi r^{h+1}(1-x)^dH}{b^K}
+\frac{c2^{d-1}H}{a^K}.
$$

For fixed $d$ the positive-source restriction eventually holds: writing
$y_n=\xi r^n-\tau_n$ with $0\leq\tau_n\leq c$, its backward
difference is at least $\xi r^{n-d}(r-1)^d-c2^{d-1}$. Growing $d$
would require paying both this threshold and the factor $2^{d-1}$;
no such uniform conclusion is asserted.

## Existence does not give a small integer lift

For any integer contact matrix $\Delta$, a nonzero nonnegative kernel
vector exists exactly when zero lies in the convex hull of its columns.
In that case its normalized feasible polytope has a rational point
(solve on a minimal affinely independent support), which can be cleared
to integers. Otherwise choose the point of least norm in the finite
convex hull. Its scalar product with every column is strictly positive;
a sufficiently close rational vector preserves these strict inequalities.
Clearing denominators gives an exact integer separator.

For the first-difference matrix a minimal positive support has size at
most $K+1$. Its one-dimensional kernel is supplied by signed maximal
minors of an independent row restriction. Hadamard and entries in
$\{-1,0,1\}$ give $H\leq(K+1)K^{K/2}$ for $K\geq1$,
before any content refund. Its logarithmic rate is too large for the
conditional infinite estimate below.

## Primitive basis and positive-margin rounding

Work on a support $I$ with a rational vector $v\in\ker\Delta$,
$v_i>0$ and $\sum v_i=1$. Let $z_1,\ldots,z_d$ be a complete
integer basis of the restricted kernel. Set

$$
E_i=\frac12\sum_j|z_{j,i}|,\quad
B_{\rm mass}=\sum_j\|z_j\|_1,\quad
\delta=\min_i v_i,\quad
N=\left\lfloor\max_i\frac{E_i}{v_i}\right\rfloor+1.
$$

Write $v=\sum\alpha_jz_j$ over $\mathbb Q$ and round $N\alpha_j$
to nearest integers. The resulting vector $C$ remains in the kernel,
and $|C_i-Nv_i|\leq E_i<Nv_i$. Hence

$$
C_i>0,\qquad \sum C_i\leq N+\frac12B_{\rm mass}
\leq1+\frac12B_{\rm mass}(1+\delta^{-1}).
$$

Divide by the entire coefficient gcd, then form $B$. This improves the
bound and preserves source positivity. The support need not be the full
coordinate set: taking a rational positive average of finitely many exact
feasible vectors gives a positive point on their union of supports.
No claim that such a union is a maximal feasible face is needed.
The last basis direction and the narrowness of the face are both paid.

## Conditional infinite consequence and controls

Fix the ordinary source and a fixed factor. Suppose unbounded $K$ have
$h/K\leq\lambda$ and

$$
\log H\leq K\bigl(\log b-\lambda\log r-\epsilon\bigr),
\qquad\epsilon>0.
$$

The value bound is at most a fixed multiple of $e^{-\epsilon K}$.
The tail bound also tends to zero, since
$\log b-\lambda\log r<\log a$ for $\lambda\geq0$.
The original $\xi$ is fixed. Eventually $P(B)<1$, contradicting
$0<S_{h+1}(B)/b^K\in\mathbb Z$.
Changing $y_0$ with $K$ would invalidate this deduction.

At $\lambda=2$ the mass allowance is $\log(b^3/a^2)$; it is
positive for $(243,128)$, $(9,8)$ and $(2187,2048)$ and negative
for complete $(3,2)$ and $(5,2)$. This distinction is not a theorem
supplying the required rate. Positive signed cycles lack the strict
monotonicity premise. A same-source face and primitive-basis bound at
the required rate remains unknown.
