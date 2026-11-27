---
name: theory/models_computation/burst_compression/L4470_uniform_rectangular_certificate/_proof
title: "Counting, full prices, and removal of zero evaluation"
desc: "A rectangular integer kernel gives uniform quadratic coefficients, and primitive evaluation-factor division preserves the paid bound."
tags: []
sources: []
created: 2026-10-27T23:16:45Z
updated: 2026-10-27T23:16:45Z
---

# Counting, full prices, and removal of zero evaluation

***

Use the notation of the [statement](_index.md). All evaluations of the infinite
series in a valuation are in $\mathbb Q_2$. Real estimates below concern only
rational finite sums. Neither convergence nor any limiting argument identifies
the real and two-adic values.

## The integer local equations

The coefficient of $X^{M+i}$ in $QF$, divided by the nonzero coefficient
$q^{\binom{M+i}{2}+C_{M+i}}$, is

$$\sum_{k=0}^d r_kq^{e_{ik}},\qquad
e_{ik}=-ki+\frac{k(k+1)}2+C_{M+i-k}-C_{M+i}.$$

Thus precisely the $n$ equations with $1\le i\le n$ give the required
vanishing. They depend only on the $3n$ bits at indices $M-d$ through
$M+n-1$. No normalization of $r_0$ is imposed, and no square minor is assumed
nonzero.

Put $l_i=\min_k e_{ik}$ and $u_i=\max_k e_{ik}$. Multiplication of row $i$
by $2^{-3l_i}3^{2u_i}$ gives the positive integer matrix

$$\mathcal A_{ik}=2^{3(e_{ik}-l_i)}3^{2(u_i-e_{ik})}.$$

Every entry is at most $9^{u_i-l_i}$, since $8<9$. Because the sum of any
$k$ intervening bits lies between zero and $k$,

$$l_i\ge-\frac{i(i+1)}2,\qquad
u_i\le\frac{d(d+1)}2-di.$$

For the upper bound, the convex quadratic $-ki+k(k+1)/2$ has its maximum
on $0\le k\le d$ at an endpoint, and the value at $d=2n$ is positive.
Consequently

$$u_i-l_i\le R_i=\frac{d(d+1)}2-di+\frac{i(i+1)}2,
\qquad \sum_{i=1}^n R_i=S_n=\frac{7n^3+3n^2+2n}{6}.$$

## Counting supplies one short vector

Write $N=2n+1$ and $s_i=\sum_k\mathcal A_{ik}$. For
$T=\lfloor(\prod_i s_i)^{1/(n+1)}\rfloor$, the $(T+1)^N$ vectors in
$\{0,\ldots,T\}^N$ have at most

$$\prod_i(Ts_i+1)\le(T+1)^n\prod_i s_i<(T+1)^N$$

images under $\mathcal A$. The strict inequality follows from
$T+1>(\prod_i s_i)^{1/(n+1)}$. Two vectors have the same image. Their
nonzero difference is an integral kernel vector with norm at most $T$.
Using $s_i\le N9^{R_i}$ gives

$$0<\|r\|_\infty\le B_n,
\qquad B_n^{n+1}=(2n+1)^n3^{2S_n}.$$

This argument controls one nonzero vector, without any row-rank hypothesis.
It gives no bound on a spanning family. Dividing the coordinate gcd, if
desired, only decreases the norm.

## The complete denominator and height

For a source coefficient evaluated at $z$, put

$$E_j=j(j-1)+2C_j+5j.$$

A summand of $P(z)$ with denominator index $k$ and source index $j\le M-k$
has denominator dividing $3^{k(2M+5)+E_j}$. For fixed $k$, the largest such
exponent is

$$k(2M+5)+E_{M-k}=M^2+4M+k^2+k+2C_{M-k}.$$

Its increment when $k$ increases is $2k+2-2\epsilon_{M-k-1}\ge0$.
Therefore the common exponent

$$E_* = M^2+4M+d^2+d+2C_{M-d}\le68n^2+46n=E$$

clears every denominator of $P(z)$. It clears those of $Q(z)$ as well:
$E_*-d(2M+5)=(M-d)^2+4(M-d)+2C_{M-d}\ge0$. Thus $A=3^EP(z)$ and
$B=3^EQ(z)$ are integers. This is a sufficient full denominator; no primitive
core, coefficient denominator, or original prefix cost has been omitted.

For the real partial sums
$S_j=\sum_{a=0}^j q^{\binom a2+C_a}z^a$, positivity and $0<q,z<1$ give
$1\le S_j\le(1-z)^{-1}=243/115$. With $t=q^Mz<z$,

$$P(z)=\sum_{k=0}^d r_kt^kS_{M-k},\qquad Q(z)=\sum_{k=0}^d r_kt^k.$$

Hence, for $R=\|r\|_\infty$,

$$|P(z)|\le R(243/115)^2<5R,\qquad |Q(z)|\le R(243/115)<5R,$$

and $\max(|A|,|B|)\le5R3^E$.

## The complete two-adic precision

Every term of remainder degree $\ell\ge M+n+1$ has valuation at least

$$3\left(kM+\frac{(\ell-k)(\ell-k-1)}2\right)+7\ell.$$

The omitted terms $3C_{\ell-k}$ and $v_2(r_k)$ are nonnegative. Each displayed
expression increases with $\ell$ in this range. At $\ell=M+n+1$, its
minimum over $k$ occurs at $k=n$ or $n+1$, both allowed. This gives

$$v_2(BF(z)-A)\ge V=\frac{3M(M+2n+1)}2+7(M+n+1)
=120n^2+75n+7.$$

The terms tend to zero two-adically, so the same lower bound holds for the
whole remainder. Infinite valuation is allowed: this does not establish
nonvanishing at a proposed source value.

Write $\lambda=\log_2 3$. Polynomial division in the formula for $S_n$ gives

$$\log_2 B_n=\frac n{n+1}\log_2(2n+1)
 +\frac\lambda3\left(7n^2-4n+6-\frac6{n+1}\right).$$

It follows that

$$\begin{aligned}
V-\log_2(5B_n3^E)
={}&(120-211\lambda/3)n^2+(75-134\lambda/3)n\\
 &+7-2\lambda+\frac{2\lambda}{n+1}
 -\frac n{n+1}\log_2(2n+1)-\log_2 5
 >8n^2+2n.
\end{aligned}$$

For the strict inequality use the exact integer comparison $3^{41}<2^{65}$.
It gives quadratic coefficient greater than $1045/123>8$, and linear
coefficient greater than $515/123$. The negative logarithmic term has magnitude
at most $2n$, while $7-2\lambda-\log_2 5>0$. All constants are uniform in
the bits.

## Remove zero evaluation without increasing the coefficient budget

The short nonzero coefficient vector need not initially give a nonzero
evaluated pair. Set

$$t=q^Mz=\frac ab,\qquad a=2^{3M+7},\quad b=3^{2M+5},
\qquad R(T)=\sum_k r_kT^k.$$

Here $\gcd(a,b)=1$ and $b>a+1$. Suppose $P(z)=Q(z)=0$. Since $R(a/b)=0$,
the primitive factor $bT-a$ divides $R$ in $\mathbb Z[T]$ by Gauss's lemma.
Write $R=(bT-a)S$, with integral coefficients $s_k$, and put
$g(X)=bq^MX-a$. Both rational polynomials $P,Q$ are divisible by $g$;
write $P=gP_1$, $Q=gQ_1$. As $g(0)\ne0$,

$$\operatorname{ord}_0(Q_1F-P_1)
=\operatorname{ord}_0(QF-P)\ge M+n+1.$$

Moreover $\deg P_1\le M-1$ and $Q_1(X)=S(q^MX)$. It follows that
$P_1=[Q_1F]_{\le M}$ and that the padded coefficient vector $s$ solves
the same $n$ local equations.

The coefficient recurrence from the top is
$bs_k=r_{k+1}+as_{k+1}$, with missing coefficients zero. Taking maximum
absolute values gives

$$\|s\|_\infty\le\frac{\|r\|_\infty}{b-a}.$$

Thus the new nonzero integral vector has smaller degree and no greater norm.
Repeating must terminate with an evaluated pair not both zero. The original
denominator, height, and precision bounds apply afresh to every repaired
vector. No evaluated error is divided by a factor whose value is zero.

At termination, $Q(z)$ is nonzero. Otherwise $B=0$ and the nonzero integer
$A$ would have $v_2(A)\ge V>\log_2|A|$, which is impossible. This proves
the asserted existence within $B_n$.

For any nonzero evaluated pair, let $g=\gcd(A,B)>0$. After division, height
is divided by $g$ and the guaranteed precision is reduced by $v_2(g)$.
Thus precision minus log-height changes by
$\log_2g-v_2(g)\ge0$. Every evaluated prime factor is retained in this
comparison, including those away from two and three.

## What remains for an ordinary source

If $F(z)=w\in\mathbb Z$ at the two-adic place and
$8n^2+2n>\log_2(|w|+1)$, every vector inside the displayed bound satisfies
$Bw-A=0$: otherwise a nonzero ordinary integer has absolute value less
than $2^V$ and valuation at least $V$. A nonzero evaluated pair can still
lie on this source line. The theorem does not supply a short pair outside
it. The [rank theorem](../L4471_rectangular_evaluation_rank/_index.md) proves
that the *full* rational kernel escapes every line; the quantitative selection
is the separate open [spanning supplier](../L4473_binary_ramp_short_spanning_supplier/_index.md).

The same local algebra works with $q=8/p^2$, $z=128/p^5$ for $p=5$, but
the displayed counting estimate then has leading margin
$120-(211/3)\log_2 5<0$. The sign-reflected map changes the proposed integer
value to $1-b_0$, without altering these valuations. Native positive control
cycles have bounded periodic run lengths and do not satisfy the unbounded
binary-ramp schedule. These controls do not yield a general orbit exclusion.
