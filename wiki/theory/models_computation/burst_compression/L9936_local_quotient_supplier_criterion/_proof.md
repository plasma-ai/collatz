---
name: theory/models_computation/burst_compression/L9936_local_quotient_supplier_criterion/_proof
title: "Local quotient area and a direction-change supplier criterion \u2014 proof"
desc: "A prefix-cut congruence lattice has a fully charged area bound; a short change of minimizing direction supplies a paid ternary gap."
tags: []
sources: []
created: 2026-10-28T04:56:11Z
updated: 2026-10-28T04:56:11Z
---

# Local quotient area and a direction-change supplier criterion — proof

***

Use the notation of the [statement](_index.md). All metrics below are
Euclidean metrics inherited from coefficient space. The kernel has dimension
$n+1$ and its evaluation map has rank two by L4471. Thus $W_0$ is rational
of dimension $n-1$, and every finite-index sublattice of $\Lambda$ projects
to a rank-two lattice. We give all index and height costs explicitly.

## Integral forms and prefix independence

For $0\le j\le6n$, expand

$$\frac{P(z)-S_jQ(z)}{q^{C_j}}
=\sum_{k=0}^d r_kt^k\sum_{i=j+1}^{M-k}
q^{\binom i2+C_i-C_j}z^i.$$

The exponents of $q$ are nonnegative. Their denominators divide the same
$3^E$ that clears the original forms, since removing $C_j$ only reduces
the three-denominator exponent. Hence $A_j$ is integral. Its coefficients
depend only on bits at indices at least $j$. The original local kernel
depends on $[6n,9n)$, and subtracting $S_jQ$ and scaling one evaluation
coordinate does not change $W_0$. Therefore $\Gamma_j$ and its metric
are independent of all bits before $j$. Also $D_j\ge12n>0$.

Every $B(r)$ is divisible by $3^\beta$. If TG fails, then
$v_3(P)\ge v_3(Q)\ge-s$. Since $v_3(S_j)=-E_j$,

$$v_3\left((P-S_jQ)/q^{C_j}\right)
\ge-s-E_j+2C_j=-s-H_j.$$

Thus $r\in\Lambda_j$. Zero evaluations cause no exception. In particular,
writing $\gamma_j=\lambda_1(\Gamma_j)$,

$$\gamma_j>\sqrt{d+1}\,B_n\tag{1}$$

forces L4470's vector of norm at most $B_n$ and nonzero evaluation to lie
outside $\Lambda_j$. That vector satisfies TG, because
$\|\pi(r)\|_2\le\sqrt{d+1}\|r\|_\infty$.
This excludes bad vectors for every early prefix. It does not erase the
prefix from the original consumer or change its denominator.

## The image index and real Jacobian

For any two vectors in $\Lambda$, the determinant of their integer
$(A,B)$ pairs is divisible by $2^V$: use
$v_2(BF(z)-A)\ge V$ at the two-adic place. The rational change to
$(A_j,B)$ has determinant $q^{-C_j}$. Consequently all determinants
of image pairs from $\Lambda_j$ are divisible by

$$2^{V-3C_j}3^{D_j+\beta}.$$

The exponents are nonnegative. Thus the full integral image lattice has
index at least this number. Additional content or nonunit primes only
increase it; no saturation or image index is waived.

L4474's coefficient cancellation and triangle estimates apply equally
to real coefficient vectors in $K_{\mathbb R}$. Hence
$r\mapsto P(z)-F_{\mathbb R}(z)Q(z)$ has Euclidean functional norm at
most $\rho$, since its absolute value is bounded by
$\rho\|r\|_\infty\le\rho\|r\|_2$. The functional $Q(z)$ has norm
at most $(1-t^2)^{-1/2}$. Their exterior product therefore bounds the
Jacobian of $(A_j,B)$ on $W_0^\perp$ by

$$3^{2E}q^{-C_j}\rho/\sqrt{1-t^2}.$$

Dividing the image covolume by this bound proves

$$\operatorname{area}(\Gamma_j)
\ge 2^V3^{-2s-E_j}\sqrt{1-t^2}/\rho.\tag{2}$$

This uses the real value only for a Jacobian bound, never as the value
of the two-adic series. To simplify (2), put $h=40n^2+4n-1$ and
$k=9n+1$. The identities

$$3h+7k=V-3,\qquad 2h+5k-2s=16n^2+33n+3$$

give the stated area formula exactly. The complete original price is
still $3^E$.

## Shape supplies the short ternary gap

A Gauss-reduced positive Gram matrix satisfies
$0<a\le c$ and $2|b|\le a$. Its shortest squared norm is $a$:
for integer coordinates $(u,v)$ with both nonzero, the norm is at least
$a(u^2+v^2-|uv|)\ge a$; the cases with one zero are immediate.
Thus

$$\chi=\frac{ac-b^2}{a^2}
=\frac{\operatorname{area}(\Gamma_{3n})^2}{\gamma_{3n}^4}.$$

At $j=3n$, $E_j\le9n^2+18n$. If $\chi\le3^{4n^2}$, (2) gives,
with $f=(1-t)\sqrt{1-t^2}$,

$$\gamma_{3n}^2\ge\frac{8f}{2n+1}3^{5n^2+15n+3}.$$

The exact expression for the counting bound yields
$B_n\le(2n+1)3^{7n^2/3}$. Also $t<2/3$ gives $8f>1$, and
$2n+1\le3^n$. The ratio of the displayed lower bound to
$(2n+1)B_n^2$ is therefore greater than
$3^{n^2/3+11n+3}>1$. This proves (1).

## A change of shortest direction is sufficient

With $u_{j+1}=q^{\binom{j+1}{2}}z^{j+1}$, the exact recurrence is

$$A_{j+1}=q^{-\epsilon_j}A_j-u_{j+1}B.$$

On $\Lambda_j$ the two terms have valuations at least
$D_j+2\epsilon_j$ and $\beta-H_{j+1}=D_{j+1}$. Thus
$\Lambda_j\subseteq\Lambda_{j+1}$ and
$\Gamma_j\subseteq\Gamma_{j+1}$.
For $b=j+h\le6n$ and $\delta=C_b-C_j$, the reverse identity evaluated
on $\Lambda_b$ gives $v_3(A_j)\ge D_b-2\delta$. The restriction of
$A_j$ modulo $3^{D_j}$ has cyclic image, so the complete index satisfies

$$I=[\Lambda_b:\Lambda_j]=[\Gamma_b:\Gamma_j]
\le3^{H_b-H_j+2\delta}\le3^{2jh+h^2+6h}.\tag{3}$$

The projected index agrees with the original index because their common
evaluation kernel is contained in every lattice.

Let $n\ge4$, $j=3n$, $h=\lfloor n/4\rfloor$. Suppose shortest vectors
$x\in\Gamma_j$ and $y\in\Gamma_{j+h}$ can be chosen nonparallel.
Both lie in $\Gamma_{j+h}$, and nesting gives $\|y\|\le\|x\|$. Hence

$$\operatorname{area}(\Gamma_{j+h})
\le|\det(x,y)|\le\|x\|\|y\|\le\|x\|^2,$$

so $\chi_j\le I^2$. Finally

$$\log_3 I^2\le12nh+2h^2+12h
\le\frac{25}{8}n^2+3n\le4n^2\qquad(n\ge4).$$

This proves the direction-change implication. Cofinal satisfaction for
one fixed word supplies vectors within $B_n$; L4470 gives their unbounded
paid margin and L9933 excludes a fixed three-integral rational value.
No cheap integral representative of either projected shortest vector is
assumed: they are used only to bound a minimum.

The same formal area identity with three replaced by five cannot furnish
a quinary exclusion, since $5^E>2^V$. Signed native cycles are not binary
ramp words. Universal direction change, universal shape control, general
no33 coverage and actual-H2 coverage are not conclusions of this theorem.
