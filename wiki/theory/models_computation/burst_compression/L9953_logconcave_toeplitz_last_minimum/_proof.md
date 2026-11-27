---
name: theory/models_computation/burst_compression/L9953_logconcave_toeplitz_last_minimum/_proof
title: "Exact last minimum of the Toeplitz family"
desc: "A primitive relation between the first two coordinates forces the expensive independent direction."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# Exact last minimum of the Toeplitz family

***

Let $a=K^3(K-1)$. Subtracting $K$ times the first equation of $A_Kx=0$
from the second gives

$$(a+1)x_0+ax_1=0.$$

Since $\gcd(a,a+1)=1$, every integer solution has
$x_0=at$ and $x_1=-(a+1)t$ for an integer $t$.
The subspace $t=0$ has dimension two. Three rationally independent
integer solutions therefore include one with infinity norm at least
$a+1$. That bound is attained by

$$
(0,0,1,-K,0),\qquad (0,0,0,1,-K),\qquad (a,-a-1,K,0,0).
$$

Direct substitution verifies all three kernel equations and their
independence. The maximum of their norms is $a+1$ for $K\ge2$.
Thus $\lambda_3=a+1$.

In increasing Toeplitz index order the coefficients are
$(1,K,K^2,K^3,K^3,K^3-1)$. Their consecutive ratios are
$K,K,K,1,1-K^{-3}$, which are positive and nonincreasing. This proves
log-concavity. Since $H_A=K^3$, the ratio of the last minimum to $H_A$
is $K-1+K^{-3}$ and is unbounded.

The binary-ramp kernel has much more specific arithmetic. This example
neither obeys its two-prime monomial formula nor its binary exponent
increments, so it does not refute the structured supplier.
