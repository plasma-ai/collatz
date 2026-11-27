---
name: theory/g2_divergence/L9383_sublinear_odd_count_loss/_proof
title: "Sublinear odd-count loss — proof"
desc: "A harmonic product bound for the divergent input and the strict odd-density deficit of every positive cycle."
tags: []
sources: []
created: 2026-10-28T03:30:00Z
updated: 2026-10-28T03:30:00Z
---

# Sublinear odd-count loss — proof

***

Write $P_x(t)=3^{q_x(t)}/2^t$ and $\gamma=\log 2/\log 3$.
Every value of a divergent deterministic integer orbit is distinct:
repetition would make its future periodic. Its exact multiplicative formula
is

$$
\frac{x_t}{P_x(t)}
=n\prod_{0\le s<t,\ x_s\text{ odd}}
  \left(1+\frac1{3x_s}\right).
$$

The sum of reciprocals of at most $t$ distinct positive integers is at most
the harmonic number $H_t$. Hence

$$
\frac{x_t}{P_x(t)}\le n\exp(H_t/3)
\le C_n(t+1)^{1/3}.
$$

Since $x_t\ge1$, taking logarithms yields

$$
q_x(t)\ge\gamma t-O_n(\log(t+1)).                 \tag{1}
$$

If a positive integer orbit $y$ does not tend to infinity, some finite set
is visited infinitely often. One integer then repeats and the orbit is
eventually periodic. Let its cycle have length $h$ and $a$ odd steps.
There is at least one odd step, since a positive all-even cycle is
impossible. Composing the branches around the cycle gives

$$
(2^h-3^a)y=C,\qquad C>0.
$$

Thus its odd density $\rho_y=a/h$ is strictly smaller than $\gamma$,
and $q_y(t)=\rho_y t+O(1)$. Equation (1) implies

$$
\limsup_{t\to\infty}\frac{q_y(t)-q_x(t)}t
\le\rho_y-\gamma<0,
$$

contradicting the hypothesis. This proves the single-output statement.

For a fixed finite set $S$, if every member were eventually periodic,
the maximum of their finitely many cycle densities would still be less
than $\gamma$. The same estimate contradicts the finite-set hypothesis.
Finiteness is essential to this argument; it gives no uniform gap for an
infinite collection of cycles.

## Integrality and controls

The harmonic bound uses distinct **positive integers**, not merely
distinct real values. The periodicity alternative also uses ordinary
integer states. The strict cycle inequality uses the positive additive
carry. For the $3x-1$ map the cycle $5,7,10$ instead has $3^2>2^3$,
so this positive-carry proof cannot be reused unchanged.

For the positive $5x+1$ shortcut map the same conditional proof works with
$\gamma=\log 2/\log 5$ and product exponent $1/5$. Its native cycle
through 13 has $5^3<2^7$ and satisfies the required cycle inequality.
This is consistent with the conditional statement: no proper-output
supplier or quinary nondivergence theorem follows from it.
