---
name: research/g2_divergence/positive_density_constant/entropy_route/s03_real_distribution_bound
desc: |
  A closed-form subsolution G of the renewal equation for the real offset series:
  F >= G, hence P(Y > x) <= 361/(150x + 325) and E sqrt(Y) < 13/5, by a
  maximum principle that assumes no continuity.
tags: []
sources: []
created: 2026-12-02T22:38:09Z
updated: 2026-12-02T22:38:09Z
---

# research/g2_divergence/positive_density_constant/entropy_route/s03_real_distribution_bound

[[research/g2_divergence/positive_density_constant/entropy_route/_index|..]]

***

**Section 3: A closed-form real distribution bound.** This is one section of
[[research/g2_divergence/positive_density_constant/entropy_route/_index|the entropy route to an explicit density constant]]. The
index page states the standing of the whole argument, author-recorded and not
independently reviewed, and says which page holds each numbered equation and
theorem.

Let $F(x)=\mathbb P(Y_\infty\le x)$ for the real series, extended as zero for
$x\le0$. The distributional identity and geometric memorylessness give

$$
F(x)=\sum_{e\ge1}2^{-e}F((2^ex-1)/3)
=\tfrac12F((2x-1)/3)+\tfrac12F(2x)=:(RF)(x).
\tag{4}
$$

**Lemma 3.1.** For all real $x$, $F(x)\ge G(x)$, where

$$
\boxed{G(x)=\begin{cases}
0,&x\le0,\\
6x/25,&0\le x\le1,\\
(150x-36)/(150x+325),&x\ge1.
\end{cases}}
$$

Consequently, for $x\ge0$,

$$
\mathbb P(Y_\infty>x)\le\frac{361}{150x+325},\qquad
\mathbb E\sqrt{Y_\infty}\le\frac{361\pi}{50\sqrt{78}}<\frac{13}5.
\tag{5}
$$

*Proof.* The two positive branches of $G$ agree in value and derivative at one.
For $x\le1/2$, $RG-G=0$. On the other intervals direct simplification gives

$$
(RG-G)(x)=\begin{cases}
-\dfrac{(2x-1)(24x-31)}{25(12x+13)},&1/2\le x\le1,\\[5pt]
\dfrac{144x^3-504x^2+428x+65}{25(6x+13)(12x+13)},&1\le x\le2,\\[5pt]
\dfrac{361(8x-13)}{25(4x+11)(6x+13)(12x+13)},&x\ge2.
\end{cases}
$$

All expressions are nonnegative. In the middle interval, write $x=1+y$; the
numerator is

$$
133(1-y)^3+251y(1-y)^2+31y^2(1-y)+57y^3>0.
$$

Thus $G\le RG$.

Here is a maximum principle that does not assume a continuous CDF. Put
$D_0=G-F$, so $D_0\le RD_0$; its upper limit is nonpositive near zero and it
tends to zero at infinity, by (1). If $M=\sup D_0>0$, choose a compact interval
$[a,b]\subset(0,\infty)$ outside which $D_0\le M/2$. Choose an integer $K$ with
$2^Ka>b$. In $R^KD_0(x)$ the all-doubling branch has probability $2^{-K}$ and
ends above $b$ whenever $x\in[a,b]$. All other branches are at most $M$. Hence
$D_0(x)\le M(1-2^{-K-1})$ uniformly on $[a,b]$, a contradiction to the supremum.
Thus $G\le F$.

On $[0,1]$ the rational expression for $G$ is no larger than its linear
expression, so the displayed rational tail holds globally. Integrating
$\mathbb P(\sqrt{Y_\infty}>u)$ gives the moment. The elementary bounds
$\pi<22/7$ and $\sqrt{78}>44/5$ prove the last inequality. $\square$
