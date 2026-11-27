---
name: theory/g2_divergence/L11553_finite_rational_state_depth/_proof
title: Complete depth comparison from finite actual rational states
desc: A repeated state inside an odd run forces a shifted reset; taking the entire future supremum transfers complete depth.
tags: []
sources: []
created: 2026-10-29T13:31:21Z
updated: 2026-10-29T13:31:21Z
---

# Complete depth comparison from finite actual rational states

***

Write $T(z)=z/2$ for even $z$ and $T(z)=(3z+1)/2$ for odd $z$,
$d(z)=v_2(z+1)$, and

$$
D(z)=\sup_{h\ge0}\{3d(T^h z)-2h\}.
$$

Let $x_t,y_t$ be two fixed positive ordinary orbits, with a fixed relative
clock. Choose a positive rational $a_0$ and use the **actual** states

$$
e_t=O_y(t)-O_x(t),\qquad a_t=a_0 3^{e_t},\qquad b_t=y_t-a_tx_t.
$$

Suppose all states on a tail belong to one finite set $F$ of cardinality
$N$. Set $\alpha=v_2(a_0)$; it is also $v_2(a_t)$ at every clock.
The statement is [[theory/g2_divergence/L11553_finite_rational_state_depth/_index|L11553]].
The half-source special case and the same repeated-state argument are
already in [[theory/g2_divergence/L4873_half_source_valuation_locking/_index|L4873]];
the argument here permits any positive rational initial slope and records
the resulting dyadic valuation offset explicitly.

## The repeated state

Consider an odd run of $y$ of length $L\ge N$, starting at a tail clock
$u$. Among the first $N+1$ states two repeat, at offsets $r<s\le N$.
During this run $e$ increases by one exactly when $x$ is even. Equality
of the slopes at the repeated states therefore forces every intervening
$x$ step to be odd. On these common odd steps $a$ is constant and

$$
\beta=b+1-a\quad\longmapsto\quad 3\beta/2.
$$

A repeated rational value under a positive number of these steps is zero.
Thus $y_{u+r}+1=a_{u+r}(x_{u+r}+1)$. Exact integer valuations give

$$
d(x_{u+r})=L-r-\alpha,\qquad
D(x_u)\ge 3L-5r-3\alpha.
$$

For $L<N$, use $D(x_u)\ge0$ instead. In either case

$$
3d(y_u)\le D(x_u)+5N+3\max(\alpha,0).
$$

Apply this at every $u=t+h$. Since
$D(x_{t+h})-2h\le D(x_t)$, taking the supremum over **all** $h\ge0$
proves

$$
D(y_t)\le D(x_t)+5N+3\max(\alpha,0).
$$

The inverse states $(1/a,-b/a)$ also form a set of at most $N$ elements,
with dyadic slope valuation $-\alpha$. Interchanging the orbits proves

$$
D(x_t)\le D(y_t)+5N+3\max(-\alpha,0).
$$

Consequently cofinally bounded complete depth transfers in both directions.
The positive slopes have positive minimum and finite maximum, and the
intercepts are bounded. Hence $x_t\to\infty$ if and only if
$y_t\to\infty$. Every clock belongs to the same two originals.

## Reset algebra and its exact limit

The even-run counterpart is identical: while $x$ is even the count defect
is nondecreasing. A repeated state inside the run forces common even
steps between its occurrences, and $b\mapsto b/2$ forces $b=0$.
For odd runs the repeated value instead forces $b=a-1$.
Persistence lasts as long as both native parities agree; a nonzero
dyadic slope valuation can shift the ends of the runs.

At two even resets, let the intervening branch maps be
$(3^{O_x}x+C_x)/2^\ell$ and $(3^{O_y}y+C_y)/2^\ell$.
The actual slope recursion and substitution give

$$
C_y=a_{\rm end}C_x.
$$

If both words have an odd letter, $v_3(C_x)=v_3(C_y)=0$, because the
last odd letter contributes the only summand not divisible by three.
Their binary valuations are the positions of their first odd letters.
Thus the reset slope is three-free with the corresponding dyadic order.
These identities do **not** force its part prime to six to be one:
[[theory/g2_divergence/L11554_paid_two_reset_atlas/_index|L11554 supplies a guarded reset circuit with prime-to-six part five]].
Every finite schedule in that circuit has an ordinary positive realization.
Whether one infinite positive ordinary nonjoining realization with both
run types unbounded exists is not settled by the reset algebra.

## Scope and controls

A finite observed state set does not establish finiteness of the whole
future state set. Bounded count defect alone does not bound the intercept
and does not invoke this theorem. The
[[research/g2_original_source_carry/reset_retention/valuation|valuation extension]]
states a distinct consumer that allows infinitely many real carries.

The signed map has a different shifted fixed point, so the use of $x+1$
and the reset $b=a-1$ is specific to the ternary plus map. No all-time
state supplier for a quinary divergent orbit is supplied. Conditional
comparison does not exclude either control's native cycles.
