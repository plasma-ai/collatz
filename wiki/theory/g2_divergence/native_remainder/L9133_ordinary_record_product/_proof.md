---
name: theory/g2_divergence/native_remainder/L9133_ordinary_record_product/_proof
title: Proof of the ordinary record-product bound
desc: Distinct odd shifted values give a telescoping product; positivity and integer recurrence give the divergence equivalence.
tags: []
sources: []
created: 2026-10-28T04:18:10Z
updated: 2026-10-28T04:18:10Z
---

# Proof of the ordinary record-product bound

In shifted coordinates the map is

$$
S(z)=\begin{cases}3z/2&z\text{ even},\\(z+1)/2&z\text{ odd}.
\end{cases}
$$

All states are integers at least two. Call the two branches letters 1 and 0,
respectively. Direct multiplication gives

$$
z_t=\mu(t)z_0 P(t),\qquad
P(t)=\prod_{j<t:\ z_j\text{ odd}}\left(1+\frac1{z_j}\right).
$$

Under the record hypotheses, every factor uses a different odd integer
in $[L,M)$. For an odd integer $v\ge3$,

$$
\left(\frac{v+1}{v}\right)^2\le\frac{v+1}{v-1}.
$$

Insert the omitted odd integers from the interval into the product; their
factors exceed one. The resulting right-hand product telescopes from the
smallest eligible odd integer $p$ to the largest $q$:

$$
P(t)^2\le\frac{q+1}{p-1}\le\frac{M}{L-1}.
$$

If the interval contains no odd integer, the same bound follows from
$P(t)=1$ and $M>L-1$. Substitution in the product identity proves

$$
\mu(t)^2\ge\frac{M(L-1)}{z_0^2}.
$$

A divergent ordinary orbit has no repeated state and has arbitrarily high
records. Since $L\ge2$, its products are unbounded. Conversely, $P(t)\ge1$
implies $z_t\ge\mu(t)z_0$. Unbounded products therefore give an unbounded
orbit. An unbounded deterministic orbit of positive integers cannot repeat:
a repeated state would make its future periodic. Each finite set is thus
visited only finitely often, which is divergence to infinity.

There are infinitely many zeros. Otherwise a tail would consist only of
ones, decreasing the nonnegative integer $v_2(z)$ at every step. From any
record go to the next zero position. All intervening multipliers are $3/2$,
so the product at that zero is at least its record value. This proves the
last assertion.

## Scope and controls

Ordinary spacing is essential to the telescoping bound. Merely replacing
the states by rationals of an odd denominator does not preserve it: the
numerator factors then have that denominator as their increment.

Positive forcing is essential to the reverse implication. For $3x-1$, the
shift $z=x-1$ has the cycle $4,6,9$ and homogeneous multiplier $9/8$ per
cycle. Its states are bounded despite unbounded products. For $5x+1$ the
integral shift $z=3x+1$ has positive forcing, and the same record argument
with odd multiplier five remains a conditional growth fact. It is not an
exclusion of divergent $5x+1$ orbits.
