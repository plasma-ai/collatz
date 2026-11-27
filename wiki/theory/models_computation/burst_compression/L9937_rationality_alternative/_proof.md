---
name: theory/models_computation/burst_compression/L9937_rationality_alternative/_proof
title: "A rationality alternative for short ternary-gap forms \u2014 proof"
desc: "Failure of the cofinal supplier forces one three-integral rational pencil across consecutive orders."
tags: []
sources: []
created: 2026-10-28T05:03:04Z
updated: 2026-10-28T05:03:04Z
---

# A rationality alternative for short ternary-gap forms — proof

***

Write $\mathcal B_n$ for the coefficient bound to distinguish it from
the integer $B(r)$. Set

$$\beta_n=E_n-2n(16n+5)=36n^2+36n,\quad
s_n=32n^2+10n,\quad H_n=5\mathcal B_n3^{s_n}.$$

Every $B(r)$ is divisible by $3^{\beta_n}$. A pair failing TG has
$v_3(A)\ge v_3(B)$ and hence the same divisibility for $A$. A nonzero
such pair has $B\ne0$. Division by $3^{\beta_n}$ gives an integer pair
$(u,v)$ with $v\ne0$, $v_3(u/v)\ge0$,

$$|u|,|v|\le H_n,\qquad v_2(vF(z)-u)\ge V_n.$$

No factor at two has been removed. Two same-order pairs have determinant
divisible by $2^{V_n}$ and absolute value at most $2H_n^2$.
Consecutive-order pairs have determinant divisible by $2^{V_n}$ and
absolute value at most $2H_nH_{n+1}$. These determinants vanish in the
ranges justified next.

Let $\lambda=\log_2 3<65/41$, the latter inequality following from
$3^{41}<2^{65}$. Polynomial division in the exact expression for
$\mathcal B_n$ gives

$$\log_2\mathcal B_n
=\frac{n}{n+1}\log_2(2n+1)
+\lambda\left(\frac73n^2-\frac43n+2-\frac2{n+1}\right)
\le\frac73\lambda n^2+2n.$$

Using $\log_2 50<6$, the same-order difference satisfies

$$V_n-\log_2(2H_n^2)>11n^2+39n+1>0.$$

The adjacent-order difference satisfies

$$V_n-\log_2(2H_nH_{n+1})
>\frac{1370n^2-8557n}{123}-72>0\quad(n\ge8).$$

The last quadratic is positive at eight and increasing thereafter.
This proves the same-order pencil assertion, and gives equality of
consecutive rational ratios whenever both pairs fail TG at orders at least eight.

If the cofinal supplier fails, L4470 supplies nonzero pairs failing TG
at every sufficiently large order. Their ratios are therefore a fixed
$\omega\in\mathbb Q$ with $v_3(\omega)\ge0$. Since

$$v_2(F(z)-\omega)\ge V_n-v_2(v_n)
\ge V_n-\log_2 H_n\longrightarrow\infty,$$

the two-adic value equals $\omega$. The positive quadratic leading
coefficient in the last limit follows from the displayed bound on
$\log_2\mathcal B_n$.

Conversely, if $F(z)=u/v$ is a fixed three-integral rational, L4470's
unbounded margin forces $vA-uB=0$ for every vector within $\mathcal B_n$
once $n$ is sufficiently large. Such a pair cannot satisfy TG. Equivalently,
the cofinal-rational exclusion in L9933 gives this implication directly.
The determinant comparisons across orders require the same infinite word.
