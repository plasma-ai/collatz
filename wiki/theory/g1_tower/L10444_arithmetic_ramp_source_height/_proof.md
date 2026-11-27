---
name: theory/g1_tower/L10444_arithmetic_ramp_source_height/_proof
title: Proof of the arithmetic-ramp source bound
desc: Exact Gaussian cancellation produces a nonzero integer whose dyadic valuation forces a quadratic original-bank height.
created: 2026-10-28T15:31:21Z
updated: 2026-10-28T15:31:21Z
---

# Proof of the arithmetic-ramp source bound

All logarithms are base two. First suppose a fixed full stretch has
length $G$, odd count $o$, and raw carry $A>0$. At depths $d_i=d+ri$,
the reset equation is

$$
2^{d+G+r+ri}m_{i+1}=3^{d+o+ri}m_i+A.                \tag{1}
$$

Set $q=(2/3)^r$, $x=2^{d+G+r}/3^{d+o+r}$ and

$$
F_q(X)=\sum_{i\geq0}q^{\binom i2}X^i.
$$

Unrolling (1), an infinite ordinary integer path would require in
$\mathbb Q_2$

$$
M=-\frac{A}{3^{d+o}}F_q(x).                         \tag{2}
$$

The endpoint term tends to zero because its binary clock tends to infinity
and each endpoint bank is an integer. This is the exact use of ordinary
integrality, not a condition available for arbitrary rational banks.

## The Gaussian calculation

More generally take $q=(2/3)^r$, $x=2^u/3^v$ with $r\geq1$ and
$u,v\geq0$ fixed. For $m\geq n\geq1$ define

$$
Q(X)=\sum_{j=0}^n(-1)^j q^{mj}{n\brack j}_q X^j,
\qquad P(X)=[Q(X)F_q(X)]_{\deg\leq m}.
$$

The Gaussian coefficients follow the recurrence
${n\brack j}_q={n-1\brack j}_q+q^{n-j}{n-1\brack j-1}_q$,
with boundary values one. They are integer polynomials in $q$ of degree
$j(n-j)$, constant term one, and nonnegative coefficients. Induction in
the same recurrence proves the finite product identity
$\sum_j(-1)^jq^{\binom j2}{n\brack j}_q Z^j
=\prod_{i=0}^{n-1}(1-q^iZ)$.
It gives, for $k>m$,

$$
\operatorname{coeff}_{X^k}(QF_q)=q^{\binom k2}
 \prod_{s=m+1}^{m+n}(1-q^{s-k}).                    \tag{3}
$$

This vanishes for $m<k\leq m+n$. At $k=m+n+1$, after evaluation
at $x$, its dyadic valuation is

$$
V=r\left[\binom{m+1}{2}+mn\right]+u(m+n+1).        \tag{4}
$$

Every subsequent term has strictly greater valuation, with increment
$r(k-n)+u>0$. Hence (4) is the exact valuation of $Q(x)F_q(x)-P(x)$,
which is nonzero. Also $Q(x)$ is a 2-adic unit.

The largest $q$-degree in $Q$ is at most $mn$. A summand of the
degree-$k$ coefficient of $P$ has maximum $q$-degree

$$
mj+j(n-j)+\binom{k-j}{2},\qquad 0\leq j\leq\min(k,n).
$$

For $k\leq m$ this is maximized at $j=\min(k,n)$; maximizing over
$k$ gives $mn+\binom{m-n}{2}$. Thus with

$$
E=r\left[mn+\binom{m-n}{2}\right]+vm,               \tag{5}
$$

both $3^EP(x)$ and $3^EQ(x)$ are integers.

The product formula gives ${n\brack j}_q\leq(1-q)^{-j}$ for real
$0<q<1$. Consequently the absolute sum of terms of $Q(x)$ is at most
$\sum_{j=0}^n(q^m x/(1-q))^j$, eventually at most two. That of
$P(x)$ is bounded by this sum times the convergent positive real series
$\sum_i q^{\binom i2}x^i$. These are bounds on rational polynomial
evaluations. No real infinite sum is equated with a 2-adic infinite sum.

If $F_q(x)=b/c$ were rational, the nonzero integer
$L=3^E(bQ(x)-cP(x))$ would have valuation $V+v_2(c)$ and magnitude
at most $C_{b,c,q,x}3^E$. Take $m=8t$, $n=5t$. The quadratic parts
of $V$ and $E$ are $72rt^2$ and $(89/2)rt^2$. Their precision-height
margin is positive since $2^{144}>3^{89}$ (already $\log_2 3<8/5$
suffices). This contradicts $2^{v_2(L)}\leq|L|$ as $t$ grows.
Thus $F_q(x)$ is irrational in $\mathbb Q_2$, proving the general
infinite-path exclusion from (2). Every factor of the raw $A$ remains
in (2).

## The finite original-bank bound

For a unit stretch, $A=1$, $G=1$, $o=0$. A finite $k$-edge prefix
has clock and source congruence

$$
K_k=r\binom k2+(d+r+1)k,\qquad
v_2(3^dM+F_q(x))\geq K_k,
\quad x=\frac{2^{d+r+1}}{3^{d+r}}.                  \tag{6}
$$

The congruence follows by splitting the convergent source series at $k$;
the unrolled endpoint and the remaining series both have valuation at
least $K_k$. No continuation of the actual finite word is assumed.
If $k\geq m+n+1$, then $K_k>V$. Equations (3)--(6) therefore make

$$
L=3^E(3^dM Q(x)+P(x))
$$

a nonzero integer of exact valuation $V$.
Here $q\leq2/3$ and $x\leq8/9$. For $m=8t$, $n=5t$, $t\geq1$,
the elementary geometric estimates above give $|Q(x)|<2$ and
$|P(x)|<18$. Since $3^dM\geq3$,

$$
2^V\leq|L|<8\,3^{E+d}M.                            \tag{7}
$$

Using $\log_2 3<8/5$ in the exact expressions (4)--(5) gives

$$
V-(\log_2 3)(E+d)
>\frac{4r}{5}t^2+\left(\frac{33r}{5}+13\right)t
 +\frac{d(t-3)}5+r+1.
$$

For $t\geq3$, $r,d\geq1$, this is at least
$(4/5)t^2+(98/5)t+2$. Taking logarithms in (7) proves the claim.

This mechanism does not give the general actual-word source charge.
For multiplier five the corresponding leading comparison would require
$2^{144}>5^{89}$, which is false. Changing the sign of the offset
preserves the restricted irrationality obstruction, but bounded-depth
negative-three cycles do not meet its increasing arithmetic-depth
hypothesis. The full positive-toll H1 consumer is a separate argument.
