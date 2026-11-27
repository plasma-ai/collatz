---
name: theory/models_computation/burst_compression/L4499_corner_paid_frame/_proof
title: "A paid corner frame: proof"
desc: "Gaussian cancellation and a cardinal correction keep the degree and every coefficient cost quadratic."
tags: []
sources: []
created: 2026-10-28T18:40:00Z
updated: 2026-10-28T18:40:00Z
---

# A paid corner frame: proof

***

Write $\left[{a\atop b}\right]_Y$ for the Gaussian binomial. For the
zero window, define $v_j$ on columns $j,\ldots,j+n$ by

$$(v_j)_{j+m}=(-1)^mY^{j(n-m)}\left[{n\atop m}\right]_Y
\quad(0\le m\le n).$$

The Gaussian product identity gives $A_0v_j=0$. The corner word changes
only entry $(1,2n)$, replacing $Y^{2n^2-n}$ by $Y^{2n^2-n-1}$.
Thus $v_0,\ldots,v_{n-1}$ remain relations. Define

$$b_{n+m}=(-1)^mY^{m+n(n-1-m)}\left[{n-1\atop m}\right]_Y
\quad(0\le m<n),$$

with all other entries zero, and put

$$d_0=\prod_{a=1}^{n-1}(1-Y^a),\quad
 d'=\prod_{a=2}^{n-1}(1-Y^a),\quad
 t=\frac{3n(n-1)}2,\quad e=\frac{n^2+n}2-1.$$

Empty products equal one. Substitution gives
$Ab=Y^td_0e_1$: the row-$i$ Gaussian product contains
$\prod_{a=1}^{n-1}(1-Y^{a+1-i})$, which vanishes for $2\le i\le n$.
Also $Av_n=(-1)^nY^{2n^2-n-1}(1-Y)e_1$. Since
$e+t=2n^2-n-1$ and $(1-Y)d'=d_0$, the correction

$$w=d'v_n-(-1)^nY^eb$$

is an integral relation. The family is $v_0,\ldots,v_{n-1},w$.
The first $n$ rows have zero last coordinate; $w_{2n}=(-1)^nd'$.
Their successive first nonzero columns and $d'(8/9)\ne0$ prove full
specialization rank. More strongly, the pivot columns are $0,\ldots,n-1$,
and on free columns $n,\ldots,2n$ the constant matrix is diagonal with
entries $(-1)^n$. Each $v_j$ has its only free constant at $j+n$;
the correction to $w$ has positive order and $d'(0)=1$.

The coordinate degree in $v_j$ is $(j+m)(n-m)\le n^2$;
$\deg b\le n(n-1)$ and $\deg d'=n(n-1)/2-1$. Both summands of $w$
therefore have degree at most $L_n=(3n^2-n)/2-1$. Gaussian coefficients
are nonnegative with sum $\binom nm\le2^n$, and
$\|d'\|_1\le2^{n-2}$. The first summand has coefficient height at most
$2^{2n-2}$, the second at most $2^{n-1}$. These bounds also cover the
unchanged vectors. No scalar content or correction cost has been dropped.

Every $9^{L_n}R(8/9)$ is an integer relation and has height at most
$(L_n+1)9^{L_n}(2^{2n-2}+2^{n-1})<2^{8n^2}$. For example,
$L_n\le3n^2/2$, $L_n+1\le2^{2n}$,
$2^{2n-2}+2^{n-1}\le2^{2n-1}$, and $4n\le2n^2$ prove the strict
bound for $n\ge2$ using $9<16$.

This is an algebraic window theorem. For $n\ge19$, the constant window
$[17(n-1),19(n-1)]$ lies in the zero part of the corner window, so its
cofinal orbit consequence was already within L4475's period-one case.
The frame does not prove a new fixed positive ordinary source class is
impossible. Its Gaussian identities also survive signed reflection and
multiplier-five specialization; only the complete original consumer can
supply a source exclusion. Author-recorded proof, with finite exact checks
and no independent review or formal verification.
