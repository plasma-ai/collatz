---
name: theory/g2_divergence/L9404_subexponential_amplitude_criterion/_proof
title: "Ordinary divergence is equivalent to subexponential amplitude — proof"
desc: "The monotone shifted amplitude has polynomial growth on a divergent positive orbit and positive exponential rate on an eventually periodic one."
tags: []
sources: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:00:00Z
---

# Ordinary divergence is equivalent to subexponential amplitude — proof

***

At an odd clock, $x'+1=3(x+1)/2$ and $P'=3P/2$, so $F'=F$.
At an even clock, $x'+1=(x+2)/2$ and $P'=P/2$, giving

$$
F'=F\frac{x+2}{x+1}=F+\frac1P.
$$

Summing proves the identity and monotonicity. If $x$ diverges, all
its values are distinct positive integers. The harmonic-product proof
of L9383 gives $x_t/P(t)\le C_n(t+1)^{1/3}$.
Since $x_t+1\le2x_t$, this also bounds $F$ as asserted.

If $x$ does not tend to infinity, a finite set is visited infinitely
often, so one ordinary integer repeats and the orbit is eventually
periodic. Composing its period gives
$(2^h-3^b)z=C>0$, since the period has an odd clock.
Therefore $3^b<2^h$, $q(t)=(b/h)t+O(1)$, and the bounded periodic
numerator $x_t+1$ yields the asserted positive exponential rate.
These two alternatives prove the criterion. For a divergent source,
$\log F_x(t)/t\to0$, so subtracting it proves the relative version.

Positive integrality is essential to the distinct-values estimate and
the eventual-periodic alternative. For the native $3x-1$ cycle
$5,7,10$, the same positive-three shifted amplitude is instead
multiplied by $8/9$ per period. The positive-cycle conclusion cannot
be imported to that map. No output supplier is deduced for $5x+1$
from its analogous conditional harmonic estimate.
