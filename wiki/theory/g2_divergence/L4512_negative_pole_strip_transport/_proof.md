---
name: theory/g2_divergence/L4512_negative_pole_strip_transport/_proof
title: "Negative pole-strip transport — argument"
desc: "Finite real completion excludes a positive output cycle, and a negative shifted-coordinate strip bounds output odd runs even with controlled resets."
tags: []
sources: []
created: 2026-10-26T20:22:08Z
updated: 2026-10-26T21:07:55Z
---

# Negative pole-strip transport — argument

***

Use the [statement's](_index.md) notation and
$P_x(t)=3^{A_x(t)}/2^t$, where $A_x(t)$ counts odd steps before $t$.
All input and output values belong to one ordinary integer orbit each.

## Input completion and the cycle alternative

Let $\kappa_t=x_t/P_x(t)$. At an even step it stays fixed, and at an
odd step it is multiplied by $1+1/(3x_t)$. Consequently

\[
 \kappa_t=x_0\prod_{\substack{i<t\\x_i\ {\rm odd}}}
 \left(1+\frac1{3x_i}\right).
\]

For $0\le u\le1/3$, $3u/4\le\log(1+u)\le u$.
Thus finite $\sup_t\kappa_t$ is equivalent to finiteness of the odd
reciprocal sum. L683 supplies that latter assertion for ordinary positive
divergent inputs, at its retained standing. Since $x_t\to\infty$,
finite completion also gives $P_x(t)\to\infty$ and

\[
 \frac{x_t+1}{P_x(t)}=\kappa_t+\frac1{P_x(t)}=O(1).
\]

There is a weaker bound using only ordinary integrality. A divergent
integer orbit has distinct values; otherwise it would be eventually
periodic. The sum of the reciprocals of any $t$ distinct positive integers
is at most the harmonic number $H_t$. Therefore, for $t\ge1$,

\[
 \kappa_t\le x_0\exp(H_t/3)
 \le x_0 e^{1/3}t^{1/3},\qquad
 \frac{x_t+1}{P_x(t)}\le2\kappa_t.
\]

A positive integer output that is not divergent is eventually periodic:
a bounded infinite subsequence forces a repeated integer value. Its cycle
contains an odd step. The cycle word has form $z\mapsto Pz+c$ with
$c>0$, and fixing its positive cycle value implies $P<1$. Thus some
$c_0>0$ gives $P_y(s)=O(e^{-c_0s})$ along the eventual cycle.

At the anchors the exact shifted identity is

\[
 y_{s_j}+1
 =C_j P_y(s_j)\frac{x_{t_j}+1}{P_x(t_j)}+\delta_j.
\]

If the output cycled, finite completion and
$\log^+ C_j=o(s_j)$ would send its first term to zero. Since
$\delta_j<0$, this contradicts $y_{s_j}+1\ge2$.
The polynomial bound gives the same contradiction when finite completion
is replaced by $\log(t_j+1)=o(s_j)$.
No inequality $b_j\le0$ is used. This proves output divergence.

## Odd-run control with resets

Under the change of variable $z=x+1$, an odd input step is
$z\mapsto(3/2)z$, and an even input step is
$z\mapsto z/2+1/2$. Thus every input word is

\[
 z' = Pz+e,\qquad P>0,\quad e\ge0.
\]

An all-odd output edge of length $\ell$ is homogeneous with multiplier
$Q=(3/2)^\ell$. Propagating the old affine rule through the exact
input and output words gives

\[
 a^*_{j+1}=a_jQ/P,\qquad
 \delta^*_{j+1}=Q\delta_j-a^*_{j+1}e\le Q\delta_j.
\]

A terminal one-point reset changes $a^*_{j+1}$ by $\Delta a_j$ and
its ordinary offset by $-\Delta a_j x_{t_{j+1}}$, preserving the one
actual output value. It changes the pole gap by
$g_j=-\Delta a_j(x_{t_{j+1}}+1)$, as in the statement.

Set $D_j=-\delta_j\in[\epsilon,M]$. On a complete edge contained
in an output odd run,

\[
 QD_j\le D_{j+1}+g_j\le D_{j+1}+g_j^+,
 \qquad g_j^+=\max(g_j,0).
\]

Taking logarithms, using $\log(1+u)\le u$ and $D_{j+1}\ge\epsilon$,
then summing over consecutive complete edges in a single odd run yields

\[
 \sum_j\ell_j\log(3/2)
 \le \log(M/\epsilon)+\frac1\epsilon\sum_jg_j^+
 \le \log(M/\epsilon)+G/\epsilon.
\]

At most two partial boundary edges add at most $2L$ steps. This also
excludes an infinite odd run, by applying the bound to each finite block
of its complete edges. It proves the stated eventual odd-run bound.
For a positive shortcut orbit $v_2(y_s+1)$ is the number of consecutive
odd steps starting at $s$. Hence eventual depth is bounded, and
[[theory/g2_divergence/L1012_shallow_pd_gap_depth_equivalence/_index|L1012 supplies cofinally many pd times of bounded depth]].

With no resets, the forced multiplier identity makes $C_j$ constant
and every $g_j=0$. The stated special case follows.

## What distinguishes the controls

The positive signed $3x-1$ cycle $5,7,10$ has cycle multiplier $9/8$,
so the positive-ternary cycle contraction argument does not transfer to
it. At shift $x+1$, the signed ternary odd branch and the positive
quinary odd branch both have deposit $-1$; the nonnegative-input-deposit
inequality also fails. The theorem constructs no admissible source or
reset budget for any of these maps. Its ordinary-integer inputs enter
both the cycle alternative and the completion estimates, not merely
the notation of the branch words.
