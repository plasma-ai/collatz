---
name: theory/models_computation/pair_trace/L7766_finite_paid_corrector_consumer/_proof
desc: "Finite correctors with subcritical logarithmic source cost exclude an infinite coefficient survivor without a horizon-uniform coefficient cap."
tags: []
sources: []
created: 2026-10-27T17:02:00Z
updated: 2026-10-27T17:02:00Z
---

# theory/models_computation/pair_trace/L7766_finite_paid_corrector_consumer/_proof

***

The exact shifted recurrence gives $x_u+1\le(m+1)(3/2)^u$.
Consequently, for $D_m=1+\operatorname{bit\_length}(m+1)$,

$$
L(x_u)\le1+\log_2(x_u+1)\le D_m(u+1).
$$

At a live aligned endpoint $v=4j\le H$, summing the block
inequalities from zero retains both potential endpoints:

$$
s_v+G_H(x_v)-G_H(m)\le(1-\gamma_H)\log(v+1).
$$

The global lower bound at the actual $x_v$ gives
$s_v\le\log(v+1)+P_m(H)$. At a live time $u<H$, use its preceding
aligned endpoint; at most three remaining edges each increase $s$ by
at most $\log(3/2)$. Thus

$$
\mathbf1_{\sigma>u}s_u
\le\log(u+1)+P_m(H)+3\log(3/2).
$$

The right side is nonnegative, so this holds after killing as well.
Nonnegativity of $P_m(H)$ follows from the global lower bound at $m$
and $D_m\ge L(m)$. Summing over $u=0,\ldots,H-1$ gives the upper area.

For an infinite survivor the distinct-state estimate used in L7756 is
$\#\{u<H:x_u\le X\}\le8X^{39/40}$. Order the $H$ positive
states increasingly as $x_{(1)},\ldots,x_{(H)}$. With $\beta=40/39$,
$x_{(j)}\ge(j/8)^\beta$. Since
$s_u=\log(x_u+1)-\log\Gamma_u$ and
$\Gamma_u\le\Gamma_\infty<\infty$, this gives

$$
\sum_{u<H}s_u\ge\beta\log(H!)-H\log\Gamma_\infty-\beta H\log8.
$$

Comparing and dividing by $H$ proves the necessary source cost.
Finally $\log(H!)/(H\log H)\to1$: integration gives
$\log(H!)\ge H\log H-H+1$, while the upper bound $H\log H$
is immediate. A liminf strictly below $1/39$ contradicts infinite
survival, even along a subsequence with different certificates.

On an all-odd prefix of length $v=4j$, the endpoint estimate requires
$P_m(H)\ge v\log(3/2)-\log(v+1)$ when $v\le H<\sigma$.
Translated all-odd sources therefore forbid a universal small cost,
while leaving the fixed-source statement untouched.
