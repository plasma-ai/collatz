---
name: theory/g2_divergence/L4518_asynchronous_negative_shadow_windows/_proof
title: "Rational windows around an already expanding output \u2014 proof"
desc: "A uniformly expanding bounded-run output admits arbitrarily long reset-free rational negative-gap windows against any divergent H2 input."
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:40:00Z
---

# Rational windows around an already expanding output — proof

***

This proves [[theory/g2_divergence/L4518_asynchronous_negative_shadow_windows/_index|L4518]] at author standing.


Put $X=x+1$, $Y=y+1$. At an odd step the shifted coordinate is
multiplied by $3/2$; at an even step it is sent to $(Y+1)/2$.
Define the output's shifted future sum

$$
g_s=\sum_{\substack{k\ge0\\ y_{s+k}\text{ even}}}
\frac1{2(P_y(s+k+1)/P_y(s))}.
$$

The next even step occurs after at most $R$ odd steps, so its term
is at least $e=(2/3)^R$. Uniform relative expansion bounds the whole
sum above by $M=1/(2A(\rho-1))$. In particular $M\ge e$.
Directly separating the first step gives

$$
g_{s+1}=3g_s/2\quad\text{on an odd step},\qquad
g_{s+1}=(g_s-1)/2\quad\text{on an even step}.
$$

It also gives the constant $(y_s+1+g_s)/P_y(s)=K_y(\infty)$.
This constant is finite by the same geometric bound.

These hypotheses already force the chosen output to diverge: $P_y(s)$
tends to infinity and $y_s+1+g_s=K_y(\infty)P_y(s)$, with bounded $g_s$.
They also force H2 directly. All depths are at most $R$, so a maximizer
of $3d_{s+h}-2h$ occurs with $h\le3R/2$. Its time $s+h$ is pd,
by the maximizing inequality applied to every later time. Such times
are cofinal as $s$ increases and have depths at most $R$.

Fix an output cut $s$ and a desired finite length $N$. A sufficiently
long finite partial sum gives a rational $\widetilde g$ with

$$
0\le g_s-\widetilde g\le\frac e{4(3/2)^N}.
$$

The geometric estimate supplies a finite truncation. Choose an input pd
cut later than every previous chosen cut, with

$$
x_t+1\ge\frac{4(y_s+1+M)3^N}{e}.
$$

Divergence and cofinality of the specified pd cuts permit this. Start
with $a_0=(y_s+1+\widetilde g)/(x_t+1)$ and pole gap
$\delta_0=-\widetilde g$, and force the affine identities over the
next $N$ actual synchronous branches. Write $\epsilon_i,\tau_i$
for input and output parity. Then

$$
a_{i+1}=3^{\tau_i-\epsilon_i}a_i,\qquad
\delta_{i+1}=\frac{3^{\tau_i}\delta_i+(1-\tau_i)
-a_{i+1}(1-\epsilon_i)}2.
$$

Thus $a_i\le a_0 3^i$. For $E_i=\delta_i+g_{s+i}$,

$$
E_{i+1}=(3^{\tau_i}/2)E_i-a_{i+1}(1-\epsilon_i)/2.
$$

The initial error contributes at most $e/4$ for all $i\le N$.
The accumulated input contribution has magnitude at most

$$
\frac{a_0}{2}\sum_{k=1}^i3^k(3/2)^{i-k}
<a_0 3^i\le e/4.
$$

It follows that $\delta_i\in[-M-e/2,-e/2]$. In particular the
ratio of largest to smallest gap magnitude is at most $2M/e+1$,
uniformly over all windows. Every coefficient is rational. The
identities relate the same pre-existing ordinary input and output;
no new real orbit or finite lift is substituted.

Finally $K_x(t)=(x_t+1)/P_x(t)\ge x_0+1$ by the shifted update.
Therefore the starting coefficient satisfies

$$
C=\frac{y_s+1+\widetilde g}{P_y(s)K_x(t)}
\le\frac{K_y(\infty)}{K_x(t)}
\le\frac{K_y(\infty)}{x_0+1}.
$$

The construction works for any prescribed finite lengths, including
lengths selected from the actual output height. It does not supply the
ordinary output assumed at the start. Its positive shifted-tail sum
uses the positive ternary deposits: for the signed and quinary odd
branches the deposit at shift one is $-1$. Hence the same positive
shadow argument is not an exclusion theorem for those controls.
