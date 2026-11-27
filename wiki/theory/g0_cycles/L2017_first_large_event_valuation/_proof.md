---
name: theory/g0_cycles/L2017_first_large_event_valuation/_proof
desc: "Before the first large positive reversal output, the twisted walk repeatedly enters the same seed-generated normal magnitude orbits."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2017_first_large_event_valuation/_proof

***

Write $c=B-1$. For the literal phases define
$U_i=2^{-\min(h_i,0)}(x_i-2^{h_i}x_{i+t})$ and
$W_i=\operatorname{sign}(h_i)U_i$.
The half-conductor recurrence gives

$$2^{\alpha_i}W_{i+1}=\varepsilon_i(3W_i-c),$$

where $\varepsilon_i=-1$ at a height reversal and then
$\alpha_i>H$. All $W_i$ are odd ordinary integers. The normalized
values $w_i=W_i/c$ have the same reduced odd denominator $d$, prime
to three. The two directed affine recurrences around the loop show
that the denominator divides $M=2^a+3^t$; ordinary $W$ also gives
$d\mid c$. Put $h=c/d$. Then $V_i=W_i/h$ are odd integers with

$$2^{\alpha_i}V_{i+1}=\varepsilon_i(3V_i-d).$$

There is a positive crossing seed $0<3V<d$ on the closed walk.
One way to see this is to use the un-oriented antiperiodic difference:
it changes sign over a half period. A positive-to-negative crossing
has height sign positive and occurs when its positive value is less
than $c/3$; division by $h$ gives the asserted seed. A negative height
sign instead adds $c$ and cannot make a positive value negative.

At a small seed, the magnitude $d-3V$ is less than $d\le B-1<2^H$.
Thus its valuation cannot exceed $H$, so no reversal is allowed
there. The next state is negative, with magnitude
$\operatorname{oddpart}(d-3V)$. Normal negative states follow
$Y\mapsto\operatorname{oddpart}(3Y+d)$.

By L1084 there is a positive reversal output with $3V\ge d$:
its normalization by the power of three dividing $c$ cancels from
both sides of that inequality. Follow the closed walk from the crossing
seed to the first such output. Before it, every reversal from a negative
state produces another small positive seed. Its next step is again
normal and negative. Consequently all negative states before the first
large output lie in $S(d)$. At that output the exponent is
$\nu_2(3Y+d)>H$ and its odd output $s$ has $3s\ge d$.
Therefore $H<\Lambda(d)$, even if $S(d)$ is infinite.

For the finite clause, the evidence visits every odd seed for each
admissible $d$, follows its normal magnitude orbit until it joins a
previously visited vertex, and checks closure of the complete resulting
set. An exhausted cap raises an error. It evaluates every outgoing
valuation and the large-output condition using exact integers. There
are $33332$ denominators in the declared range; the maximum eligible
valuation is $16$, first at $26777$. The reduced range through $20000$
has $6666$ denominators and maximum $13$ at $4933$.

The bound $Y\le d^2$ is not a valid substitute: at $d=3949$ the
closed set has $2808$ vertices and reaches $6372904817>3949^2$.
This disproves that unit-constant bound only, not every quadratic bound
and not a uniform joint valuation bound.

The ordinary source hypothesis enters through L1084's strict decrease
of a positive integer phase. Positive rational lifts need not satisfy
that decrease. Other forcing signs and multiplier five also change the
seed map or the gain estimate; the finite denominator certificates do
not exclude their known cycles.
