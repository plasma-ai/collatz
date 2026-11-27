---
name: theory/g2_divergence/L4505_positive_limit_filter_representation/_proof
title: "Bounded-coefficient representation with a positive limiting slope \u2014 argument"
desc: "Exact argument and scope of L4505."
tags: []
sources: []
created: 2026-10-26T14:56:58Z
updated: 2026-10-26T14:56:58Z
---

# Bounded-coefficient representation with a positive limiting slope — argument

***

Choose $N$ nearest $\rho q^D/115$. Put $n=D-1$, $K_0=N$, and for
$0\le i<n$ choose the unique $a_i\in[-121,121]$ such that
$K_i-a_iq^{n-i}$ is divisible by $p$. Set
$K_{i+1}=(K_i-a_iq^{n-i})/p$ and $a_n=K_n$.
For $\psi(X)=\sum_{i=0}^n a_iX^i$ this telescopes to
$\psi(r)=N/q^n$. Thus $\gamma=(X-1)\psi$ has
$\gamma(1)=0$ and $\gamma(r)=115N/q^D$, with the stated approximation.

For the coefficient bound, put $L_i=K_i/q^{n-i}$.
Then $|L_0|<2$ and
$L_{i+1}=(q/p)(L_i-a_i)$. Since $(128/243)(135+121)<135$,
induction bounds all $L_i$ by 135 and in particular $|a_n|\le135$.
All other $a_i$ are at most 121 in absolute value, so the coefficients
of $(X-1)\psi$ are at most 270.

The paired and output bounded remainders are the convergent carry sums
$b_t\in[-287/115,-251/115]$ and $b'_t\in[-844/115,-211/115]$.
For a zero-sum polynomial the paired remainder contributes at most
$36h/115$, where $h\le135(D+1)$ is its positive coefficient mass.
The leading-component error contributes at most
$115C_xr^t/(2q^D)$, and $|b'_t|\le844/115$. Adding these proves the
displayed estimate. Integrality is exact because $\gamma$ has integer
coefficients and both endpoint sequences are ordinary integers.

This construction escapes a zero-limit stabilization argument but cannot
by itself supply descent. It defines $\rho$ using $C_y$ and the error
using $y_t$: using it to prove that $y$ exists would be circular.
The missing input is a rule from the original integer orbit selecting
one literal smaller divergent H2 output. Finite windows with different
integer lifts do not supply it.

For the paired input, $L$ zero digits imply
$128^L\mid115x_0+251$, so $L\le\log_{128}(115x_0+251)$.
This ordinary-integer restriction prevents freely inserting an arbitrarily
long killing word at a fixed source. It does not select the output.
For the signed period-three cycle, every zero-sum filter has output
values summing to zero over the cycle, so it cannot be everywhere positive.
The evidence also checks that selected polynomials at degrees 8,16,45
do not give a contraction in $(0,1)$ at the quinary multiplier $3125/128$.
