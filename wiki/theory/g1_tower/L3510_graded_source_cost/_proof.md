---
name: theory/g1_tower/L3510_graded_source_cost/_proof
title: "Paid source images at a regular dyadic slope: proof"
desc: Row-content removal and graded coefficient columns give inexpensive nonzero images when coefficient height and dyadic valuation share a subcritical rational slope.
tags: []
sources: []
created: 2026-10-27T12:05:55Z
updated: 2026-10-27T12:05:55Z
---

# Paid source images at a regular dyadic slope: proof

***

Replace $h$ by a nonnegative nondecreasing bound if necessary. Put
$N=\lfloor cL\rfloor$, $\alpha=2^\lambda$, and restrict the source
coefficients to

$$A_k(x)=u_k(2^a x^s),\qquad\deg u_k\le\lfloor L/s\rfloor.$$

Impose $[\sum A_kf^k]_n=0$ for $L<n\le N$. There are
$D(\lfloor L/s\rfloor+1)$ variables and at most $N-L$ equations.
For $k\le D$, every matrix entry $2^{aj}[f^k]_{n-sj}$ has absolute
value at most $2^{\lambda n+Dh(N)}(N+1)^{D-1}$ and dyadic valuation
at least $\lambda n-Dh(N)$. Divide row $n$ by
$2^{\max(0,\lfloor\lambda n-Dh(N)\rfloor)}$. The resulting entries
are integers of height $2^{O_D(h(N)+\log N)}$. The gap between
variables and equations is a positive constant times $L$.

The box pigeonhole bound is elementary: an $m\times n$ integer
matrix of entry height $C$ has a nonzero kernel vector of height at
most an integer $H$ with $H^{n-m}>(3nC)^m$. Count the images of
$\{0,\ldots,H\}^n$ and subtract two equal ones. Here it gives
coefficients of $u_k$ bounded by $2^{o(L)}$.

Put $B=[\sum A_kf^k]_{\le L}$ and $P=\sum A_kz^k-B$. Its
coefficient profiles, uniformly over the finitely many $z$-degrees, are

$$|P_{ik}|\le\alpha^i2^{o(L)},\qquad
v_2(P_{ik})\ge\lambda i-E_L,\quad E_L=o(L). \tag{1}$$

The ratio $2\alpha/p<1$ bounds the full weighted norm by
$p^L2^{o(L)}$, including the numerator $B$.

Let $m$ be the largest common power of $px-2$ in the components of
$P$. For a nonzero $A_k=u_k(2^ax^s)$, the substitution has nonzero
derivative at $2/p$. Thus a multiplicity $m$ there forces
$(p^sy-2^{a+s})^m\mid u_k(y)$ over the integers, by primitivity
and Gauss's lemma. Its leading coefficient gives
$p^{sm}\le H(u_k)=2^{o(L)}$, so $m=o(L)$. The quotient
$Q=P/(px-2)^m$ is integral, has unchanged formal contact, and has
nonzero specialization by maximality.

For one division $P_i=pQ_{i-1}-2Q_i$, solve downwards from the top:

$$Q_i=\sum_{t\ge1}\frac{2^{t-1}}{p^t}P_{i+t}.$$

If $|P_i|\le H\alpha^i$, then
$|Q_i|\le H\alpha^i\alpha/(p-2\alpha)$. Each of the $m=o(L)$
divisions costs only a fixed factor, hence a total $2^{o(L)}$.
Because $p$ is odd and $\lambda\ge0$, every summand has valuation
at least $\lambda i-E_L$. Thus the valuation bound in (1) survives
all divisions without deterioration. The full norm of $Q$ is still
at most $p^L2^{o(L)}$.

For $n>N$, convolution now gives

$$v_2([Q(x,f(x))]_n)\ge\lambda n-E_L-Dh(n).$$

At $x=2/p$, the tail therefore has order at least

$$\inf_{n>N}\big((1+\lambda)n-E_L-Dh(n)\big)
\ge(1+\lambda)(N+1)-o(L).$$

For the last inequality, $\sup_{n\ge N}h(n)/n\to0$; this explicitly
controls the entire infinite tail. The cleared image multiplier is odd,
and full content only improves $2^T/W$ by its odd part. The strict
inequality $(1+\lambda)c>\log_2p$ proves the growing paid margin.

For the complete Thue-Morse shallow-burst word
$\prod_{n\ge0}1^{4(n+1)}0(10)^{2(n+1)+\tau(n)}$, the coefficient
support has $G-S/3=O(\sqrt S)$, including the intermediate shallow
blocks, and every gap is one. Thus $\lambda=1/3$, $s=3$ applies;
$D=2,c=3/2,p=3$ meets both strict inequalities. The strict Thue-Morse
run sequence has $\lambda=0$ and logarithmic coefficient height
$O(\sqrt N)$. These are separate applications, with separate banks.
The theorem makes no assertion that either pattern occurs inside arbitrary
H1 words. At an actual integer realizer every good image still has that
bank as a root, for either offset sign and for multiplier five.
