---
name: theory/g2_divergence/L4531_polynomial_transport_cancellation/_proof
title: "Two prime valuations of centered polynomial coefficients"
desc: "The dyadic output-clock bound and ternary output-odd-count bound force cancellation of incompatible Taylor degrees."
tags: []
sources: []
created: 2026-10-27T11:45:00Z
updated: 2026-10-27T11:45:00Z
---

# Two prime valuations of centered polynomial coefficients

***

Write

\[
F_t(x_t+Z)=y_t+\sum_{j\ge1}a_{j,t}Z^j,
\qquad y_t=F_t(x_t).
\]

Since $x_t$ is an ordinary integer and the polynomial coefficients
have denominator dividing $M$, each $M a_{j,t}$ is an integer.
Translation of a polynomial uses integer binomial coefficients; no
extra factorial denominator occurs here.

Let $H_t=\sum_{i<t}h_i$ and $Q_t=\sum_{i<t}o_i$.
The output-word slope is $3^{o_t}/2^{h_t}$. Comparing the
coefficients of $Z^j$ in the exact branch identity gives

\[
a_{j,t+1}(3^{e_t}/2)^j
 =a_{j,t}3^{o_t}/2^{h_t},
\qquad
a_{j,t}=a_{j,0}2^{jt-H_t}3^{Q_t-jS_t}.
\tag{1}
\]

In particular a nonzero coefficient remains nonzero. If
$a_{j,0}$ and $a_{l,0}$ are nonzero with $j<l$, the
integrality of the centered coefficients gives separately

\[
H_t\le jt+v_2(Ma_{j,0}),\qquad
Q_t\ge lS_t-v_3(Ma_{l,0}).
\]

Every literal word has at most as many odd steps as steps, so
$Q_t\le H_t$. Combining the two inequalities proves

\[
lS_t-jt\le v_2(Ma_{j,0})+v_3(Ma_{l,0}).
\tag{2}
\]

No bound on $H_t$, the advances $h_t$, the degree's coefficient
sizes, or the output heights was used.

## Divergent positive inputs and quadratics

For the positive ternary shortcut map the exact logarithmic identity is

\[
\log x_t=\log n+S_t\log3-t\log2
 +\sum_{i<t,\ e_i=1}\log\left(1+\frac1{3x_i}\right).
\]

If $x_i\to\infty$, the summands tend to zero, so their sum
is $o(t)$. Since $\log x_t\ge0$,

\[
\liminf_{t\to\infty} S_t/t\ge\log2/\log3>1/2.
\]

Thus $2S_t-t\to\infty$. For a quadratic the coefficient
$a_{2,0}$ is nonzero. Equation (2) with $(j,l)=(1,2)$
therefore forces $a_{1,0}=0$, and (1) forces $a_{1,t}=0$
at every time. The claimed centered-square form follows.

## Cubics on an entire D23 future

On this future a depth-$d$ return has $d$ odd steps and length
$d+1$, for $d\in\{2,3\}$. The return endpoints grow by
at least $9/8$ each time, so the whole positive input diverges.
There must also be infinitely many depth-three returns. Otherwise
an eventual depth-two endpoint $x$ would satisfy

\[
x_k+5=(9/8)^k(x+5)
\]

at every subsequent return. Integrality would require
$2^{3k}\mid x+5$ for every $k$, impossible for positive $x$.

At return boundaries, each depth-two return contributes zero to
$3S_t-2t$, and each depth-three return contributes one. A fixed
initial prefix changes only the additive constant. Hence
$3S_t-2t$ is unbounded. Equation (2) excludes simultaneous
nonzero centered coefficients in degrees two and three. The quadratic
argument excludes degrees one and two, and $3S_t-t$ is also
unbounded, excluding degrees one and three. Thus at most one positive
degree survives for a polynomial of degree at most three.

## What this does and does not construct

The centered square $a_t(X-x_t)^2$ vanishes at the tracked
integer. Its coefficient equation supplies no value for $y_t$.
For fixed input and output branch words, the constant-coefficient
identity is exactly the output recurrence for $y_t$. Prescribing
that output is still a mathematical obligation; the normal form is
not a proof that all nonlinear suppliers are impossible.

Allowing denominators to grow removes the valuation bounds. Requiring
only $F_t(x_t)=y_t$ removes the coefficient identities. Both are
outside the theorem. The ordinary integer input is used in obtaining
integer centered coefficients, not replaced by a real or two-adic
orbit.

For the signed map, the coefficient identities have the same slopes,
and give the same necessary inequality. They assert no exclusion of
the cycle $5,7,10$. Indeed on that cycle set $y_t=1$, choose
$h_t=2e_t$, and use the signed fixed point one for the output word.
Then $a_t=2^{2(t-S_t)}$ and
$F_t(X)=1+a_t(X-x_t)^2$ give explicit integral centered-square
identities. For $5x+1$ the logarithmic density floor becomes
$\log2/\log5<1/2$; it does not supply the quadratic
cancellation argument above. Neither control is excluded by a
conditional source-selection assertion.
