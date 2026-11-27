---
name: theory/g0_cycles/L2302_real_small_selector/_refutation
desc: "Proper rational cycles need not admit a nonzero real-small zero-sum value."
tags: []
sources: []
created: 2026-10-27T07:40:00Z
updated: 2026-10-27T08:08:53Z
---

# theory/g0_cycles/L2302_real_small_selector/_refutation

## Roadmap

Compute the full zero-sum value lattice, then reconstruct two literal
positive rational cycles. Their lattices have no nonzero point in $(-1,1)$.
The obstruction concerns real size, not two-prime norm selection.

## Exact value lattice

Write $x_i=n_i/d$ with common reduced denominator and put
$G=\gcd_i(n_i-n_0)>0$. The homomorphism

$$
\{c\in\mathbb Z^K:\sum_i c_i=0\}\longrightarrow\mathbb Q,
\qquad c\longmapsto\sum_i c_i x_i
$$

has image $(G/d)\mathbb Z$, by writing $c_0=-\sum_{i>0}c_i$ and using
Bézout. Thus nonzero real-small selection holds exactly when $G<d$.

When $d$ is prime to six, let $Q=\operatorname{strip}_{2,3}(G)$, where
the strip operation removes every factor two and three. For nonzero
$z$ write $N(z)=|z||z|_2|z|_3$. The minimum of $N$ on the same lattice
is $Q/d$. Every nonzero lattice point has norm at least $Q/d$, and the
Bézout value $G/d$ attains it. Therefore $Q<d$ is a different condition.

## Literal counterexamples

The word $(1,1,3)$ gives

$$
\frac{19}{5}\ \longmapsto\ \frac{31}{5}\ \longmapsto\
\frac{49}{5}\ \longmapsto\ \frac{19}{5}.
$$

Each arrow is exactly $(3x+1)/2^a$ with the displayed exponent, and
each state is an odd rational with denominator five. The states are
distinct and above one. Here $G=\gcd(12,30)=6>d=5$, so no nonzero
real-small combination exists on any support. Yet $Q=1<5$, and the
first pair difference $12/5$ has norm $1/5$.

Similarly $(1,1,1,1,4)$ gives the distinct literal states
$(211,323,491,743,1121)/13$. Here $G=14$, $d=13$, $Q=7$. Its real
minimum is $14/13$, while its norm minimum is $7/13$.

## Scope and repair

Pigeonhole arguments yielding a real-small value or an exact zero remain
valid. They cannot discard the zero alternative, even for a proper rational
cycle. The congruence-conditioned norm window in
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/selector_analysis/real_and_norm_windows|real and norm windows]]
repairs the formulation, but returns the open condition $Q<d$.

No integer orbit is refuted. For an actual integer source every nonzero
integer-coefficient value is an integer and has norm at least one. This
also preserves the positive $3x-1$ cycles through five and seventeen and
the $5x+1$ cycles through thirteen and seventeen. The counterexamples use
the literal $3x+1$ rows; no assertion about arbitrary signed row families
is needed.
