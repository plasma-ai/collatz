---
name: theory/g2_divergence/pole_excursions/L4606_sharp_three_gap_ratio/_proof
title: "A sharp three-state obstruction to single-reset gap control \u2014 argument"
desc: "Exact proof, controls and limitations of L4606."
tags: []
sources: []
created: 2026-10-26T21:36:42Z
updated: 2026-10-26T21:36:42Z
---

# A sharp three-state obstruction to single-reset gap control — argument

***

Write $G=17N+49$. The original pole slope is $17/32$, but a reset
representation may start with any real $c>0$ and offset $y-cN$.
Its slope at time $t$ is $c3^{O_y(t)-O_x(t)}$, so its pole gap is

$$
\delta_t=y_t+1-c3^{O_y(t)-O_x(t)}(x_t+1).
$$

Direct iteration of `111100` about its center $-65/17$ gives, at
$t=6k+1$ for $0\le k\le r$,

$$
\delta_{6k+1}
=G(1/64-c/34)(729/64)^k+(16c/17)9^k.               \tag{1}
$$

For example, at time one $y_1+1=G/64$ and the slope is $c/3$;
this verifies the initial value. The six-step input affine map is
$(81x+65)/64$, and the six odd output steps multiply $y+1$ by
$729/64$. The count discrepancy grows by two per block. Substitution
then proves (1) by induction.

Set $A=G(1/64-c/34)$, $B=16c/17>0$. At the three chosen times the
gaps are

$$
z_0=A+B,\quad z_1=AU+BV,\quad z_2=AU^2+BV^2,
\qquad z_2=(U+V)z_1-UVz_0.                        \tag{2}
$$

If all are nonzero, let $m$ and $M$ be their minimum and maximum absolute
values. Then $UVm\le UV|z_0|\le(U+V+1)M$. If $z_0$, $z_1$ or $z_2$
vanishes, respectively, the ratio of the other two absolute values is
$U+V$, $UV$ or $UV/(U+V)$, each at least $UV/(U+V+1)$.
Two gaps cannot vanish, because $B>0$ and $U>V>1$.
Finally $U+V+1\le3U$, giving the lower bound $V/3$.

For sharpness choose $A/B=-V(V+1)/(U(U+1))$. Then $z_2=-z_1$ and
$|z_1|/|z_0|=UV/(U+V+1)>1$. Solving for $c$ gives the displayed
positive slope: $A/B\in(-1,0)$ and $G\ge576$ make its denominator
strictly positive. Enlarging the set of inspected states can only increase
the maximum-to-minimum-nonzero ratio, so every containing window inherits
the lower bound.

The exact arithmetic checker compares (1) with actual ordinary histories
for six parameters, including $r=430$, and verifies the optimizer and all
three zero-gap cases. These tests supplement the proof for every positive
real $c$; no bounded slope search is substituted for its universal quantifier.

The prefix is realized by
[[theory/g2_divergence/pole_excursions/L4605_closed_excursion_depth_obstruction/_index|L4605's originally paid ordinary closed excursions]],
which makes this a counterexample to uniform single-reset gap control at
those entrances. That existence result is context for applying the conditional
statement; (1)–(2) prove this proposition directly from its stated prefix.
It does not exclude a different cut, independently shifted clocks, or another
original companion. The identities use the ternary rational center and the
odd fixed point $-1$; the same fixed prefix formula fails for $3x-1$ and
$5x+1$, as their changed affine carries show.
