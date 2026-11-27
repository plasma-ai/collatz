---
name: theory/g0_cycles/nonlinear_supported_generation/L9120_single_anchor_packet_integrality/_proof
desc: "One admissible source anchor pays ordinary integrality throughout a closed literal target, including after a finite transient."
tags: []
sources: []
created: 2026-10-29T00:19:34Z
updated: 2026-10-29T00:19:34Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9120_single_anchor_packet_integrality/_proof

***

Write $s_i=v_0+\cdots+v_{i-1}$ and
$$
C_v=\sum_{i=0}^{n-1}3^{n-1-i}2^{s_i},
\qquad T_v(t)=\frac{3^nt+C_v}{2^B}.
$$
Its positive fixed point is $C_v/D'$, so $D'>0$. Rotating the word shows
that every periodic phase has denominator dividing the odd integer $D'$,
which is also prime to 3.

The anchor belongs to $(1/d)\mathbb Z[1/Q]$. Each branch, including
any finite transient, preserves $(1/d)\mathbb Z[1/(2Q)]$. At any prime
dividing a reduced periodic denominator, the valuation of that denominator
is therefore at most its valuation in $d$, since $D'$ is prime to $2Q$.
This proves denominator divisibility by $d$. Neither closure nor the
coprimality condition is inferred from a source conductor.

When $d=1$, every target state is integral. Each rotated carry is odd:
its first term is odd and all its other terms are even. Dividing that carry
by odd $D'$ gives an odd integer. Thus
$3z_i+1=2^{v_i}z_{i+1}$, with odd $z_{i+1}$, proves that the stated
exponent is its exact 2-adic valuation. Positivity was part of the literal
closed-target hypothesis.

For the consumer, all odd positive starts below 17 reach 1 by direct finite
iteration. Hence every phase of a nontrivial ordinary source is at least 17.
A convex source boundary on the target cycle is at least 17, so the
integral target is nontrivial. A full maximum below $M$ contradicts the
least-maximum choice, also after taking its primitive cycle. Convex
endpoints alone do not bound unexamined interior states.

In particular coefficients in $\mathbb Z[1/6]$ pay any positive 3x+1
target conductor. If $D'$ is known, any denominator prime to $D'$ works.
Only one anchor needs this arithmetic property; other representations may
change at equal scalar boundaries. For multiplier 5 the corresponding
automatic ring is $\mathbb Z[1/10]$, not $\mathbb Z[1/6]$.

The proof uses one ordinary source exactly at $d=1$. Native integer
cycles with offset $k$ normalize to rational unit-offset cycles, generally
with $d>1$, and do not supply that antecedent. No support bound is proved.
