---
name: theory/g1_tower/L3502_exact_prefix_ball_order/_proof
title: Exact polynomial order from one word prefix — proof
desc: |
  A finite-difference formula gives optimal uniform dyadic precision from one prefix, with a sharp primitive degree bound.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# Exact polynomial order from one word prefix — proof

For $n\ge M+1$, the literal coefficient $f_n$ is divisible by
$2^{E_M}$. Since $p$ is odd, every omitted term $f_n(2/p)^n$ has
valuation at least $M+1+E_M$. The series converges in $\mathbb Z_2$,
and

$$
a\equiv-e\sum_{n=0}^M f_n(2/p)^n\pmod{2^\sigma},
\qquad \sigma=M+E_M+1
$$

depends only on that original prefix. Also $E_M$ is recovered exactly
from $1+\sum_{n\le M}f_n=2^{E_M}$.

Put $P(t)=z(a+2^\sigma t)$. Its degree is $D$, so its $D+1$ values
at $0,\ldots,D$ are not all zero. Their gcd equals the gcd of the
Newton differences $\Delta^jP(0)$: the two lists are related by
integer triangular matrices with diagonal one. The Newton identity

$$
P(t)=\sum_{j=0}^D\Delta^jP(0)\binom tj
$$

proves the claimed divisibility for every integer $t$. The binomial
polynomials are integer-valued on integers, including negative ones;
continuity and density of integers in $\mathbb Z_2$ give the same fact
on $\mathbb Z_2$. A displayed sample attains the minimum, proving
optimality over the entire ball.

For primitive $z$, integer translation preserves primitive content.
Writing $z(a+X)=\sum b_jX^j$, at least one $b_j$ is odd. Therefore the
minimum coefficient valuation of $P(t)=\sum 2^{\sigma j}b_jt^j$ is
at most $D\sigma$. If every Newton coefficient is divisible by $2^k$,
the Newton identity shows every coefficient of $D!P$ is divisible by
$2^k$. Thus $k\le D\sigma+v_2(D!)$.

For sharpness the proposed monic polynomial gives
$P(t)=2^{D\sigma}D!\binom tD$, whose order has minimum
$D\sigma+v_2(D!)$, attained at $t=D$. The constant primitive case
has degree zero and order zero.

The bound concerns uniform order on the known ball, not the actual
order at its one unknown point. The latter can be larger or infinite.
In particular, an actual integer root cannot be used as a nonzero bank
certificate. If the ball still contains a positive integer at most a
trial bound, every uniformly certified nonzero value there obeys the
ordinary integer ceiling. Both offset signs and every odd multiplier
are covered; no infinite real sum is used.
