---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/template_bounds
title: "Height and delay bounds for actual inverse templates"
desc: "Proof of the finite self-template horizon and the required height and time displacement of delayed templates."
tags: []
sources: []
created: 2026-10-28T05:20:00Z
updated: 2026-10-31T21:28:12Z
---

# Height and delay bounds for actual inverse templates

This is the author-recorded proof of [[theory/g2_divergence/pole_excursions/L8405_template_height_bounds/_index|L8405's template bounds]].
Use the notation in the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/_index|source-descent argument]], and put
$\beta=\log_2(3/2)$.

## Integral inverse words are literal and positive

A word $V$ of length $L$ and weight $a$ acts formally by
$F_V(x)=(3^a x+C_V)/2^L$, where $C_V$ is a nonnegative integer.
For every positive integer endpoint $E$, integrality of
$(2^L E-C_V)/3^a$ implies a literal positive inverse history.

Induct on the final bit. If it is even, the preceding endpoint is $2E$.
If it is odd, the carry recurrence is
$C_V=3C_{V'}+2^{L-1}$. Divisibility modulo three therefore forces
$3\mid 2E-1$, and the preceding endpoint is $(2E-1)/3$.
It is a positive odd integer. The remaining numerator is divisible by
the remaining $3^{a-1}$. Induction verifies every guard and parity.

If two ordinary integers have the same first $L$ parities, they are
congruent modulo $2^L$. In fact, for distinct integers the common
parity-prefix length is exactly the 2-adic valuation of their difference:
every matching step divides that difference by two and possibly
multiplies it by three.

## Self-template horizon

Suppose positive $x$ follows $V$, $P_V=3^a/2^L>1$, and
$m=F_V^{-1}(x)$ is integral. Since $F_V(x)$ is an integer,

$$
m=x-\frac{2^L}{3^a}\bigl(F_V(x)-x\bigr).
$$

Integrality is equivalent to $3^a\mid F_V(x)-x$.
Also $F_V(x)>x$, because its slope exceeds one and its carry is
nonnegative. The preceding inverse argument gives $m>0$, so

$$
m=x-k2^L,\qquad k\ge1,\qquad 2^L<x.
$$

Consequently

$$
P_V\le(3/2)^L
\le(3/2)^{\lfloor\log_2(x-1)\rfloor}<x^\beta.
$$

On a divergent ordinary original,
[[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924's completion bound, applied at $z_t$ with $\kappa(z_t)=P_t\kappa$, gives $K_t\le\kappa<\infty$]],
and $z_t\to\infty$, since a divergent ordinary orbit visits each value at
most once.
At a target $x=z_t$ with $P_t\ge1$, a strict self-template requires
$P_V>P_t=(x+1)/K_t\ge(x+1)/\kappa$. Thus

$$
x^{1-\beta}<\kappa.
$$

It can occur at only finitely many cuts. Since $3^5<2^8$ gives
$\beta<3/5$, the rational necessary bound is $x^2<\kappa^5$.
This excludes cofinal self-template acquisition; it does not rule out
an earlier event forced by a global hypothesis or an arbitrary inverse.

For example, on the convergent source $31$, the cuts
$(t,z_t)=(36,3644),(41,3077),(42,4616)$ satisfy

$$
P_t\ge(3/2)^{\lfloor\log_2(z_t-1)\rfloor}.
$$

They admit no strict self-template, although $27$ remains a strict
merging ancestor through its $110$ entrance at finite prefix-price ratio
$8/9$. The evidence replays each exact cut. This example does not assert
a finite infinite completion for a convergent source.

Early strict self-events do occur before the original multiplier first
falls below one. For $n=4637979$ at $t=144$,
$z_t=5445575$, $P_t=3^{91}/2^{144}<3/2$, and the word $1$ gives
$m=3630383<n$. The evidence retains eight such literal events on three
convergent sources. They illustrate the early scope left by the theorem.

## Delayed template height and lag

Suppose $n$ diverges, $t<s<u$, $V=W[s,u)$, $L=u-s$, and
$F_V^{-1}(z_t)=m$ is integral with $P_V>P_t$.
The shift $x+1$ transforms by multiplication by $3/2$ at an odd step
and by $(x+1)/2+1/2$ at an even step. Hence

$$
m+1\le\frac{z_t+1}{P_V}<K_t\le\kappa.
$$

For all sufficiently late $t$, every $s>t$ has $z_s\ge\kappa$.
The two sources $z_s$ and $m$ follow $V$, so

$$
2^L\le z_s-m<z_s,\qquad
P_V\le(3/2)^L<z_s^\beta.
$$

Comparing with $P_V>P_t\ge(z_t+1)/\kappa$ proves

$$
z_s>\left(\frac{z_t+1}{\kappa}\right)^{1/\beta}.
$$

Put $\ell=s-t$. Every actual step satisfies
$z_{j+1}+1\le(3/2)(z_j+1)$, and therefore

$$
\beta\ell+\log_2(z_t+1)>
\frac{\log_2(z_t+1)-\log_2\kappa}{\beta}.
$$

Rearranging yields

$$
\ell>
\frac{1-\beta}{\beta^2}\log_2(z_t+1)
-\frac{\log_2\kappa}{\beta^2}.
$$

The coefficient is positive. In particular bounded lag cannot supply
cofinal strict delayed events. Using $\beta<3/5$ also gives the rational
necessary inequality

$$
2^{3\ell}(z_t+1)^2<3^{3\ell}\kappa^5.
$$

The finite local statement with $K_t$ in place of $\kappa$ holds whenever
$z_s\ge K_t$. The evidence checks it on the retained literal successes
using integer and rational arithmetic. No such local check proves the
existence of a divergent source.

## Controls and limitations

For $5x+1$ the exponent becomes $\log_2(5/2)>1$. It gives neither a
sublinear self-gain bound nor the positive lag coefficient above. The
natural shift is $x+1/3$; its completion cap would require a separate
finiteness premise.

For $3x-1$, positive injection and the positive even-step excess for
$x+1$ fail. The positive fixed point $1$ follows the expanding word $1$
without decreasing its self-inverse. On the native cycle
$5\mathbin{\stackrel{110}{\longrightarrow}}5$, gain $9/8$ does not give
$6\le6/(9/8)$. These are failures of the precise inequalities used, not
claims that word transport has no counterpart.

The bounds do not use H2 and do not supply an occurrence theorem. They
constrain the [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/actual_templates/selector_and_recurrence|delayed-template selector]], which still
allows unbounded donor displacement and preserves every original cost.
