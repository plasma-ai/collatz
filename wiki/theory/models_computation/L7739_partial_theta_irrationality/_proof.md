---
name: theory/models_computation/L7739_partial_theta_irrationality/_proof
title: "A two-adic partial-theta irrationality criterion: proof"
desc: "Author-recorded derivation with exact integer guards and scope limitations."
tags: []
sources: []
created: "2026-10-28T07:00:00Z"
updated: 2026-10-28T07:27:03Z
---

# A two-adic partial-theta irrationality criterion: proof

***

This proves [[theory/models_computation/L7739_partial_theta_irrationality/_index|the stated claim]] at author standing.


Let $F(z)=\sum_{n\ge0}q^{n(n-1)/2}z^n$ in $\mathbb Q_2$.
The series also converges in the real numbers, but those two values are
never identified. The Gaussian binomial polynomials satisfy

\[
{N\brack j}_q={N-1\brack j}_q+q^{N-j}{N-1\brack j-1}_q.
\]

Induction gives nonnegative integer coefficients, degree $j(N-j)$,
and coefficient sum $\binom Nj$. Define

\[
Q_N(z)=\sum_{j=0}^N(-1)^jq^{Nj}{N\brack j}_qz^j,
\qquad P_N(z)=[Q_N(z)F(z)]_{\deg z\le N}.
\]

For $n>N$, expansion of
$\prod_{k=N+1}^{2N}(1-q^kX)$ at $X=q^{-n}$ gives

\[
\operatorname{coeff}_{z^n}(Q_NF)=q^{n(n-1)/2}
       \prod_{k=N+1}^{2N}(1-q^{k-n}).
\]

This vanishes for $N<n\le2N$. For $n\ge2N+1$ it equals

\[
(-1)^N q^{n(n-1)/2-Nn+N(3N+1)/2}
       \prod_{k=N+1}^{2N}(1-q^{n-k}).
\]

Each product factor is a $2$-adic unit. After multiplication by $z^n$,
these nonzero terms have strictly increasing valuations: the successive
difference is $\beta(n-N)+\gamma>0$. Consequently

\[
v_2(Q_N(z)F(z)-P_N(z))
 =e_N:=\beta N(3N+1)/2+\gamma(2N+1).
\]

In particular the error is nonzero. A coefficient of $z^j$ in $Q_N$
has $q$-degree $2Nj-j^2\le N^2$. A summand contributing to the
coefficient of $z^i$ in $P_N$ has degree

\[
2Nj-j^2+(i-j)(i-j-1)/2\le2Ni-i^2\le N^2,
\quad0\le j\le i\le N.
\]

The first expression increases with $j$: its successive difference is
$2N-i-j>0$ in the relevant range. Thus
$S_N=v^{N^2}s^N$ clears all denominators of both evaluated polynomials.

For the real numbers $0<q,z<1$, the coefficient-sum bound gives
$|Q_N(z)|\le2^N$. Each coefficient of $P_N$ has absolute value at
most $2^N$, hence $|P_N(z)|\le(N+1)2^N$.

If the two-adic value were $f/t\in\mathbb Q$ in lowest terms, then
$t$ would be odd, since $F(z)$ is a $2$-adic integer. The integer

\[
I_N=S_N(fQ_N(z)-tP_N(z))
\]

would be nonzero, have valuation exactly $e_N$, and satisfy

\[
|I_N|\le v^{N^2}s^N2^N\bigl(|f|+(N+1)|t|\bigr).
\]

The hypothesis $2\log_2v<3\beta$ implies that $2^{e_N}$ eventually
exceeds this upper bound: its quadratic logarithmic coefficient is
$3\beta/2$, compared with $\log_2v$. No nonzero integer divisible by
$2^{e_N}$ can have smaller real absolute value. This contradiction
proves irrationality. The fixed quantity $|f|$ is the real size of a
putative rational two-adic value, not the real series sum.
