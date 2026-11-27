---
name: theory/g1_tower/L3504_volume_confinement_rank/_proof
title: Volume and confinement do not force cheap rank — counterexample
desc: Explicit successive minima separate small product from individually cheap directions.
tags: []
sources: []
created: 2026-10-27T09:17:05Z
updated: 2026-10-27T09:17:05Z
---

# Volume and confinement do not force cheap rank — counterexample

Take $D=2$, $N=1$ and coordinates

$$
R(Z)=u(Z-1)+v(Z-1)^2+w.
$$

Let $\Lambda=\mathbb Z\times\mathbb Z\times2\mathbb Z$ and let $K$
be the open box $|u|<1024$, $|v|<1/4$, $|w|<1$. Its lattice points
have $v=w=0$, hence vanish at $1$ and span only a one-dimensional space.
Nevertheless $\det\Lambda=2$, $\operatorname{vol}K=2048$ and
$X=2048/(8\cdot2)=128$.

The successive minima, defined as infima for the open body, are
$1/1024,2,4$. Indeed the coordinate directions first occur at these
scales: the second is the constant polynomial $2$, which does not vanish
at $1$, and the third is $(Z-1)^2$. Their product times the volume is
$8\det\Lambda$. Even equality in the usual upper product bound is
compatible with the failure of the proposed cheap-rank conclusion.

The valid elementary inference from a bound on the product of all minima
and $\nu_{D+1}\ge1$ is a bound on $\nu_1\cdots\nu_D$, not an
individual upper bound below one for every factor. This example makes no
claim that its rectangular body arises as a literal Collatz source body.
