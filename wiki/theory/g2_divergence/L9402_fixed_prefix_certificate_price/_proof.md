---
name: theory/g2_divergence/L9402_fixed_prefix_certificate_price/_proof
title: "Fixed-prefix lifts cannot buy arbitrarily many useful depth certificates — proof"
desc: "On a fixed ordinary prefix ray, the original-floor and terminal-height costs bound every nonmerged lift that can pay a common-window certificate."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# Fixed-prefix lifts cannot buy arbitrarily many useful depth certificates — proof

***

A change of $2^t z$ in either original preserves its first $t$
parities. Composing those fixed branches gives the displayed affine
states. If $K=0$ the states are identical for all $z$. Otherwise
exclude any individual merged lift and put $L=v_2(|x_z-y_z|)$.
Then

$$
2^L\le|x_z-y_z|\le K(z+1).
$$

The definition of $\eta$ gives $y_z\ge\eta x_z$ and $\eta\le1$.
The two orbits use the same positive affine branches for $L$ clocks.
A branch $f(w)=\alpha w+\beta$, $\alpha>0,\beta\ge0$, preserves
$y\ge\eta x$, because
$f(y)-\eta f(x)=\alpha(y-\eta x)+(1-\eta)\beta\ge0$.
At the terminal clock, the new source floor therefore gives

$$
T^s(y_z)\ge\eta T^s(x_z)\ge\eta n_z\ge\eta2^t z.
$$

Using $s<L$ and the terminal-height inequality,

$$
(\eta2^t z)^3\le 2^V K^2(z+1)^2.
$$

For $z\ge1$, $(z+1)^2\le4z^2$, giving the claimed bound.
The case $z=0$ is one additional lift. The argument also includes
$a=c,b\ne d$, where the difference is already constant.

The nonnegative branch deposits and the original floor are substantive
hypotheses. Preserving the old original's floor after lifting would
invalidate the argument. This theorem does not supply any dynamics
between different prefix rays or exclude unbounded coefficient families.
