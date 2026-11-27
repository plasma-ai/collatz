---
name: theory/g0_cycles/L8619_bounded_clock_periodicity/_proof
desc: "A bounded synchronous odd-count discrepancy with a contracting periodic source forces eventual ordinary periodicity at the same count slope."
tags: []
sources: []
created: 2026-10-28T07:00:00Z
updated: 2026-10-28T07:00:00Z
---

# theory/g0_cycles/L8619_bounded_clock_periodicity/_proof

***

Write $\epsilon_t=1$ at odd target states and $0$ at even states. The actual
recurrence is

$$Y_{t+1}=\frac{3^{\epsilon_t}}2Y_t+\frac{\epsilon_t}2.$$

For any interval of length $d$, source periodicity and the clock oscillation
give

$$N_Y(s,s+d)\le K\lfloor d/A\rfloor+K+B.$$

Its target homogeneous multiplier is therefore at most
$H\mu^{\lfloor d/A\rfloor}$. Unrolling the recurrence, and using the bound
$1/2$ on every forcing term, yields

$$Y_t\le H\mu^{\lfloor t/A\rfloor}Y_0+
\frac H2\sum_{d=0}^{t-1}\mu^{\lfloor d/A\rfloor}
\le H\mu^{\lfloor t/A\rfloor}Y_0+\frac{HA}{2(1-\mu)}.$$

Thus the positive integer orbit takes only finitely many values and is
eventually periodic. Let its primitive T-period have $A'$ steps and $K'$
odd steps. It has an odd step because positive repeated halving cannot be
periodic. On a common multiple of the source and target periods, repeated
clock increments remain bounded only when $AK'=A'K$. If
$g=\gcd(K,A)$, coprimality of $K/g,A/g$ gives
$(K',A')=m(K/g,A/g)$ for an integer $m>0$. This is the claimed ratio.
When $A/K<2$, it differs from the trivial cycle's ratio $2$.

The same argument on a fixed denominator lattice yields rational periodicity
only. For positive $3x-1$ cycles through $5,17$, the relevant conductors are
$-1,-139$, so $\mu>1$ and the hypothesis fails. The negative $3x+1$
controls fail the positive-source and contraction hypotheses. For positive
$5x+1$ the analogous estimate uses $5^{K+B}$ and $5^K/2^A$; the controls
through $13,17$ have counts $(3,7)$ and are preserved. No strict-rank claim
for those different words follows from this estimate.
