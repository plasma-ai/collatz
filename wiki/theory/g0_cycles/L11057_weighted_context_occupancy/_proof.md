---
name: theory/g0_cycles/L11057_weighted_context_occupancy/_proof
desc: "Exact positive closure and harmonic packing within context classes give a necessary conductor restriction."
tags: []
sources: []
created: 2026-10-28T23:40:00Z
updated: 2026-10-28T23:40:00Z
---

# theory/g0_cycles/L11057_weighted_context_occupancy/_proof

## Positive affine occupancy

Root the cyclic sequence at its minimum $s=S_0$. Set

$$
g_k=\prod_{j<k}\lambda_j,\qquad
e_k=\sum_{j<k}\frac{\mu_j}{s g_{j+1}}.
$$

Unrolling gives $S_k=sg_k(1+e_k)$. The sums $e_k$ are increasing,
and closure gives $e_J=\Lambda^{-1}-1$. Thus

$$
0\le e_k\le\Lambda^{-1}-1,
\qquad
\frac{1-\Lambda}{\Lambda}
=\sum_{k=0}^{J-1}\frac{\mu_k(1+e_{k+1})}{S_{k+1}}.
$$

Since $1\le1+e_{k+1}\le\Lambda^{-1}$ and cyclically
$\sum 1/S_{k+1}=O/s$, it follows that

$$
\frac{s(1-\Lambda)}{\mu_{\max}}
\le O\le
\frac{s(1-\Lambda)}{\Lambda\mu_{\min}}.               \tag{1}
$$

No integrality enters (1).

## Common-context spacing on an ordinary source

For the literal block maps write

$$
A(S)=\frac{pS+q}{r},\quad B(S)=\frac{PS+Q}{R},
\quad p=3^{27},\ r=2^{43},\ q=265188496472939,
\quad P=3p,\ R=2r,\ Q=660012150190657.
$$

Here $\mu_{\min}=q/r$, $\mu_{\max}=Q/R$. If there are $m$ B
blocks, the half totals are $t=27J+m$, $a=43J+m$ and
$\Lambda=3^t/2^a$. Positive closure implies $\Lambda<1$.

The elementary common-congruence argument in
[[theory/g0_cycles/L11056_local_context_minimum/_proof|L11056's proof]]
uses

$$
(p-r)Q-(P-R)q=-G\cdot26852353,\qquad G=2^{17}3^{31}.
$$

It gives $G\mid S_i-S_j$ for all ordinary boundary values. If two
boundaries share $f$ future and $b$ past symbols, transport through their
common paths strengthens this to

$$
G2^F3^B\mid S_i-S_j,\qquad F\ge43f,\quad B\ge27b.   \tag{2}
$$

Both transported endpoints belong to the same ordinary source. Distinct
boundary positions have distinct S: equality at the same reflection sign
repeats a physical phase, and equality at opposite signs repeats one after
the half shift. Either contradicts physical primitivity.

Fix nonnegative $f,b$ with $f+b=L$. There are at most $2^L$ common-context
classes. Since $2^{43}>3^{27}$, distinct values within one class have
absolute difference at least $d=G3^{27L}$ by (2). Order the values in
one nonempty class as $x_0<\cdots<x_{v-1}$. Then $x_j\ge s+jd$ and

$$
\sum_{j=0}^{v-1}\frac{s}{x_j}
\le 1+\frac{s}{d}\sum_{j=1}^{v-1}\frac1j
\le 1+\frac{s}{d}H_{J-1}.
$$

Summing the classes proves

$$
O\le2^L\left(1+\frac{sH_{J-1}}{G3^{27L}}\right).     \tag{3}
$$

Choose the least integer $L\ge0$ with $G3^{27L}\ge sH_{J-1}$.
Equation (3) gives $O\le2^{L+1}$. If $sH_{J-1}/G\le1$, then $L=0$.
Otherwise, writing $\eta=\log2/\log(3^{27})$, minimality gives
$2^{L+1}\le4(sH_{J-1}/G)^\eta$. Together with (1), this yields

$$
s(1-\Lambda)
\le4\mu_{\max}\max\left(1,
\left(\frac{sH_{J-1}}G\right)^\eta\right).            \tag{4}
$$

## Controls and limitation

The positive-affine part applies to the native accelerated $5x+1$ cycle
$13,33,83$, with exponents $(1,1,5)$ and product slope $125/128<1$.
It provides no multiplier separation. The negative forcing of $3x-1$
does not meet the positive-offset hypotheses of (1). The fixed alphabet's
congruence and physical construction are additional specific inputs.

Ordinary S is essential to (2) as an integer-spacing assertion. Rational
full-U controls satisfy its numerator divisibility but have no unit lower
bound on the resulting rational difference. Equation (4) does not exclude
all ordinary orders at unbounded period and does not produce a half target.
