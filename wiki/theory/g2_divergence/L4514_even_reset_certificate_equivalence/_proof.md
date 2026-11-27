---
name: theory/g2_divergence/L4514_even_reset_certificate_equivalence/_proof
title: "Even-edge resets certify an already bounded-run output \u2014 proof"
desc: "Under finite real completion, free even-edge resets give a negative-strip certificate exactly for divergent outputs with eventually bounded odd runs."
tags: []
sources: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:40:00Z
---

# Even-edge resets certify an already bounded-run output — proof

***

This proves [[theory/g2_divergence/L4514_even_reset_certificate_equivalence/_index|L4514]] at author standing.


Write $T(x)=x/2$ for even $x$ and $(3x+1)/2$ for odd $x$, and let
$P_x(t)$ denote the product of its linear branch slopes from time zero.
The forward implication is precisely the finite-completion version of
[[theory/g2_divergence/L4512_negative_pole_strip_transport/_index|L4512]].
Here we prove the converse without assuming any relation between the
ordinary sources of $x$ and $y$.

Suppose all sufficiently late odd runs of $y$ have length at most $R$.
At the first chosen output time, and after every output even step,
choose an input time strictly later than the preceding anchor with
$x_t\ge y_s$. Divergence of $x$ permits this. Set

$$
a=\frac{y_s+2}{x_t+1},\qquad b=a-2,\qquad
\delta=b+1-a=-1.
$$

These rational coefficients satisfy $y_s=ax_t+b$ and $a\le2$.
During an output odd run, advance the input by one step and force the
affine branch identity without resetting. If that input step is odd,
$a'=a$ and $\delta'=3\delta/2$; if it is even, $a'=3a$ and
$\delta'=3(\delta-a)/2$. Thus $a\le A=2\cdot3^R$ and
$\delta\le-1$. Since $|\delta|\ge1$, each odd step increases its
magnitude by at most the factor $(3/2)(1+A)$. Consequently

$$
-M\le\delta\le-1,\qquad M=[(3/2)(1+A)]^R
$$

at every anchor (take $M=1$ if $R=0$). Each edge has one output step.
No reset is on an odd output edge, so the sum of positive reset pole
defects within any complete odd-run edge block is zero. The input
anchors are strictly increasing, hence cofinal.

Forced transport preserves $C=aP_x/P_y$. At a reset its value is

$$
C=\frac{y_s+2}{P_y(s)}\frac{P_x(t)}{x_t+1}.
$$

The second factor is less than $1/x_0$, since $x_t\ge x_0P_x(t)$.
Finite completion and divergence of $y$ imply $P_y(s)\to\infty$,
so the first factor is bounded. The original normalized coefficients
are therefore bounded throughout, as required by L4512.

This certificate starts with the already chosen ordinary output. It
does not construct that output, make its source smaller, or cover H2
orbits whose odd runs are unbounded. The finite-completion premises are
explicit; no new verification of a theorem supplying them is asserted.

The positive ternary implication is not a proof for either control.
At the shifted coordinate $x+1$, the signed and quinary odd branches
have deposit $-1$, and the signed positive cycle $5,7,10$ has multiplier
$9/8$. In particular the positive-cycle argument in the consumed
transport theorem does not carry over to that cycle.
