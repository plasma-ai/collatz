---
name: theory/g2_divergence/L11819_synchronous_half_affine_nonjoining/_proof
title: "Cofinal synchronous half-affine tracking excludes joining \u2014 proof"
desc: "A divergent ordinary input and one fixed output cannot share a future if their same-clock values satisfy a nonzero half-affine offset cofinally."
tags: []
sources: []
created: 2026-10-29T15:10:00Z
updated: 2026-10-29T15:10:00Z
---

# Cofinal synchronous half-affine tracking excludes joining — proof

***

Let $x_t=T^t(n)\to\infty$, $y_t=T^t(m)$, and suppose
$y_t=(x_t-c)/2$ at an unbounded set of clocks, where $c\ne0$ is fixed.

If the orbits joined, there would be a fixed integer $d$ with
$y_t=x_{t+d}$ for all sufficiently large $t$. For $d\ge0$, one of the
finitely many literal words $w$ of length $d$ occurs at infinitely many
of the given clocks. Its affine map satisfies
$$F_w(x_t)=\frac{x_t-c}{2}.$$
The arguments $x_t$ are unbounded, so this is an affine identity. If $A$
is the odd count, its slope requires $3^A/2^d=1/2$. Unique prime
factorization forces $A=0,d=1$. That word is the even branch $x/2$,
whose constant term is zero, contradicting $c\ne0$. The case $d=0$
already has unequal slopes.

For $d<0$ set $h=-d$. At the given clocks $x_t=T^h(y_t)=2y_t+c$.
The values $y_t$ are unbounded too. A word of length $h$ occurring
infinitely often would have slope $3^A/2^h=2$, impossible for $h\ge1$.
Therefore no join exists at any fixed clock alignment.

The source is one ordinary positive integer. Its divergence supplies
unbounded actual values; a join supplies the fixed lag. This result does
not prohibit sparse affine recoding whose relative clock drift is
unbounded. It also says nothing against finite convergent fixtures which
eventually leave the cofinal relation.
