---
name: theory/g2_divergence/L4926_original_price_first_integer_anchor/_proof
title: "Proof of L4926"
desc: "After the guarded deep return the rational comparison clears to a positive integer with a strict original J9 price and an explicit nonresetting debit."
tags: []
sources: []
created: 2026-10-28T20:50:00Z
updated: 2026-10-28T20:50:00Z
---

# Proof of L4926

***

## Clearing the rational comparison

Use the same positive original pair as
[[theory/g2_divergence/L4925_deep_graph_original_budget/_index|L4925]].
The deep graph evaluated at the $I$ pole $-4$ has native coordinate

$$
\Gamma_d(-4)-1=-17/3^q,\qquad q=d-2\ge5.
$$

For a reduced rational with odd denominator, parity is the numerator's
parity. An odd native step from $p/3^a$, $a\ge1$, is

$$
\frac{3p+3^a}{2\cdot3^a}
 =\frac{p+3^{a-1}}{2\cdot3^{a-1}}.
$$

When $p$ is prime to three, the reduced numerator after this step remains
prime to three. Thus exactly one denominator factor of three is removed.
The first step makes the native value positive. Between odd steps a
positive nonzero numerator can be halved only finitely often. The first
integer $M_d$ therefore exists and is positive, after exactly $q$ odd
steps and some finite total clock $K_d$.

In $z=x+1$, odd steps multiply by $3/2$. After the first step the native
value is positive, so each even step decreases $z$. Hence

$$
M_d+1\le \frac{3^q-17}{2^q}<(3/2)^q. \tag{1}
$$

After $j$ odd steps the reduced positive numerator is less than
$3^q/2^j$. The even run before the next odd step is shorter than
$q\log_2 3-j$. Summing for $1\le j<q$ and including the $q$ odd steps,

$$
K_d<q+\frac{11}{10}q(q-1)<2q^2,
$$

using $\log_2 3<8/5$. The finite clearing guard follows without a
conjectural linear bound for $K_d$.

## Original J9 payment

Write $N=n+1$ and $X_b=F_{UR_3}(N)$. The exact affine expression is

$$
X_b+4=sN+c_0,\quad
s=\frac{14348907}{8388608},\quad
c_0=\frac{20827755}{2097152}.
$$

The preceding $R_3$ supplies $v_3(X_b+4)=2$, and the following
$I^rR_d$, $d\ge7$, supplies $v_2(X_b+4)=3r+2$. Thus

$$
X_b+4\ge36\cdot8^r.
$$

Since $15s+c_0<36$, it follows that $N>15\cdot8^r$.
Independently the original binary guard gives $N\ge2207740$.
Original present domination gives $d\le2r+17$ as in L4925.
If $r\le3$, equation (1) yields
$M_d+1<(3/2)^{21}<2207740/4\le N/4$.
For $r\ge4$, use the exact inequality

$$
(3/2)^{15}(9/32)^4<15/4
$$

and the decreasing factor $(9/32)^r$ to obtain the same strict bound.
Since the original has depth two,

$$
J_9(M_d)\le(M_d+1)^9<N^9/2^{18}=J_9(n)/4. \tag{2}
$$

This prices a comparison integer from the same original finite bank.
It does not identify the comparison integer with the actual source.

## Actual clearing and its retained debit

At the deep exit write

$$
Y=a(X+4)+c,\quad a=\frac{34}{3^d},\quad
c=1-\frac{17}{3^q}.
$$

A literal $I^\ell$ prefix gives $v_2(X+4)\ge3\ell$.
Thus $v_2(Y-c)\ge3\ell+1$.
If $3\ell+1\ge K_d$, the actual source and the rational comparison
have the same first $K_d$ parity bits. Let $w_d$ be this clearing word
and $Q=3^q/2^{K_d}$. Then

$$
F_{w_d}(Y)=M_d+1+\Delta,\qquad
\Delta=Q a(X+4)=\frac{34(X+4)}{9\cdot2^{K_d}}. \tag{3}
$$

Actual integrality in (3) makes $\Delta$ a positive integer multiple of
17. The guard also implies
$\Delta\ge17\cdot2^{3\ell+1-K_d}$.
Write $F_{w_d}(z)=Q(z+A)$, $A\ge0$. As $F_{w_d}(c)=M_d+1$,

$$
\alpha=\frac A Y
 =\frac{(M_d+1)/Q-c}{Y}
 \le\frac{M_d+1}{\Delta}
 \le\frac9{34}\frac{2^{K_d}(M_d+1)}{X+4}. \tag{4}
$$

The first inequality uses $c>0$ and $QY=\Delta+Qc$.
For the actual gain $Q_{\rm old}$ from the original source to $Y$,

$$
\frac{F_{w_d}(Y)}{Q_{\rm old}Q}
 =\frac{Y}{Q_{\rm old}}(1+\alpha). \tag{5}
$$

The preceding deposits in $Y/Q_{\rm old}$ have not been reset.

## The remaining quantitative question

Let $H_d=2^{K_d}(M_d+1)$. A bound $H_d\le C\kappa^d$ with
$\kappa<9/2$ would combine with L4925's original-pd size bound to give
decay for this first clearing debit. It would still require a renewal
schedule and independent full-depth control.

The exact finite census $5\le q\le2048$ has its largest
$H_{q+2}/(9/2)^{q+2}$ at $q=121$, $K=272$, $M=15$, and

$$
H_{123}=2^{276}>256(9/2)^{123}.
$$

This defeats that particular constant, not all constants or all
exponential savings. No universal estimate is inferred from the census.

The original price, denominator clearing, and guard calculations use
positive ordinary integers and literal ternary arithmetic. They supply
no divergence or H2 premise for the comparison anchor, the original
source, or a native signed or quinary control cycle.
